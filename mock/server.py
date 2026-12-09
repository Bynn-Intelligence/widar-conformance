#!/usr/bin/env python3
"""The conformance suite's mock of the widar API, made from spec/openapi.json.

One standard-library file. Every operation of the document answers, under
its path and method, with an echo of what it received; a case may script
the next answers instead (status, headers, body, a delay, a dropped
connection). The mock records every request it gets, so the runner can
compare what an SDK sent with what the case expects.

Control routes (never part of the widar API):

  POST /_mock/reset              forget the requests and the scripted answers
  POST /_mock/script             {"responses": [answer, ...]}, taken in order
  GET  /_mock/requests           every request since the last reset
  PUT  /_mock/storage/<key>      the uploads' storage: checks Content-MD5

A request's body is recorded as JSON when it is JSON, else as
{"$base64": <its bytes>}, so a case can check the raw bytes of a content
call (a marking sends the file itself) and the type it was sent with.

An answer: {"status": 200, "headers": {...}, "json": <value>} or "text" or
"base64" for the body, "delay": seconds before answering, "drop": true to
close the connection with no answer.

    python3 mock/server.py --port 0 --openapi spec/openapi.json

prints `listening <port>` on its first line.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import re
import secrets
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qsl, unquote, urlsplit

KEY = re.compile(r"^Bearer wd_(live|test)_[0-9a-f]{64}$")
LOCK = threading.Lock()
STATE = {"requests": [], "script": [], "stored": {}}


def load_operations(path: str):
    doc = json.load(open(path))
    ops = []
    for template, item in doc["paths"].items():
        for method, op in item.items():
            names = re.findall(r"\{(\w+)\}", template)
            pattern = "^" + re.sub(r"\\\{\w+\\\}", "([^/]+)", re.escape(template)) + "$"
            ops.append(
                {
                    "method": method.upper(),
                    "template": template,
                    "regex": re.compile(pattern),
                    "names": names,
                    "id": op.get("operationId"),
                    "public": op.get("security") == [],
                }
            )
    # A literal segment wins over a parameter (`/v1/routes/eligible` before `{route_id}`).
    ops.sort(key=lambda o: (o["template"].count("{"), -len(o["template"])))
    return ops


def error_body(status: int, code: str, message: str) -> dict:
    return {"error": {"code": code, "message": message, "doc_url": f"https://widar.com/docs/errors#{code}"}}


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    operations: list = []

    def log_message(self, *args):  # quiet
        pass

    # ---- plumbing -------------------------------------------------------
    def _body(self) -> bytes:
        length = int(self.headers.get("content-length") or 0)
        return self.rfile.read(length) if length else b""

    def _send(self, status: int, headers: dict, body: bytes):
        self.send_response(status)
        sent = {k.lower() for k in headers}
        for k, v in headers.items():
            self.send_header(k, v)
        if "x-request-id" not in sent:
            self.send_header("x-request-id", "req_" + secrets.token_hex(8))
        self.send_header("content-length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _json(self, status: int, value, headers: dict | None = None):
        h = {"content-type": "application/json"}
        h.update(headers or {})
        self._send(status, h, json.dumps(value).encode())

    def _record(self, raw: bytes):
        url = urlsplit(self.path)
        body = None
        if raw:
            try:
                body = json.loads(raw)
            except ValueError:
                body = {"$base64": base64.b64encode(raw).decode()}
        entry = {
            "method": self.command,
            "path": url.path,
            "raw_path": self.path.split("?", 1)[0],
            "query": dict(parse_qsl(url.query, keep_blank_values=True)),
            "raw_query": url.query,
            "headers": {k.lower(): v for k, v in self.headers.items()},
            "body": body,
            "at": time.time(),
        }
        with LOCK:
            STATE["requests"].append(entry)

    def _scripted(self):
        with LOCK:
            return STATE["script"].pop(0) if STATE["script"] else None

    def _answer_scripted(self, answer: dict):
        if answer.get("delay"):
            time.sleep(float(answer["delay"]))
        if answer.get("drop"):
            self.close_connection = True
            try:
                self.connection.shutdown(2)
            except OSError:
                pass
            return
        headers = dict(answer.get("headers") or {})
        if "json" in answer:
            headers.setdefault("content-type", "application/json")
            body = json.dumps(answer["json"]).encode()
        elif "base64" in answer:
            body = base64.b64decode(answer["base64"])
        else:
            body = (answer.get("text") or "").encode()
        self._send(int(answer.get("status", 200)), headers, body)

    # ---- routes ---------------------------------------------------------
    def _handle(self):
        raw = self._body()
        path = urlsplit(self.path).path
        if path.startswith("/_mock/"):
            return self._control(path, raw)
        self._record(raw)
        answer = self._scripted()
        if answer is not None:
            return self._answer_scripted(answer)
        if path.startswith("/_storage/"):
            return self._storage(path, raw)
        return self._operation(path, raw)

    def _control(self, path: str, raw: bytes):
        if path == "/_mock/reset":
            with LOCK:
                STATE["requests"].clear()
                STATE["script"].clear()
            return self._json(200, {"ok": True})
        if path == "/_mock/script":
            with LOCK:
                STATE["script"].extend(json.loads(raw or b"{}").get("responses", []))
            return self._json(200, {"ok": True})
        if path == "/_mock/requests":
            with LOCK:
                return self._json(200, {"requests": list(STATE["requests"])})
        return self._json(404, error_body(404, "not_found", "No such mock control route."))

    def _storage(self, path: str, raw: bytes):
        if self.command != "PUT":
            return self._json(405, error_body(405, "method_not_allowed", "PUT only."))
        md5 = base64.b64encode(hashlib.md5(raw).digest()).decode()
        if self.headers.get("content-md5") and self.headers.get("content-md5") != md5:
            return self._send(400, {"content-type": "application/xml"}, b"<Error><Code>BadDigest</Code></Error>")
        with LOCK:
            STATE["stored"][path] = raw
        return self._send(200, {"etag": '"' + hashlib.md5(raw).hexdigest() + '"'}, b"")

    def _operation(self, path: str, raw: bytes):
        for op in self.operations:
            if op["method"] != self.command:
                continue
            m = op["regex"].match(path)
            if not m:
                continue
            auth = self.headers.get("authorization")
            if not op["public"] and not (auth and KEY.match(auth)):
                return self._json(401, error_body(401, "authentication_required", "Send a secret key as Authorization: Bearer."))
            params = {n: unquote(v) for n, v in zip(op["names"], m.groups())}
            return self._default(op, params, raw)
        return self._json(404, error_body(404, "not_found", "No such route."))

    def _default(self, op: dict, params: dict, raw: bytes):
        url = urlsplit(self.path)
        if op["id"] == "uploads.create":
            return self._presign(raw)
        if op["id"] == "receipts.download":
            if "application/json" in (self.headers.get("accept") or "") and "*/*" not in (self.headers.get("accept") or ""):
                return self._json(200, {"url": f"http://{self.headers.get('host')}/_storage/file", "file_name": "receipt.pdf", "content_type": "application/pdf", "expires_at": "2026-12-01T10:05:00Z"})
            return self._send(200, {"content-type": "application/pdf", "content-disposition": 'attachment; filename="receipt.pdf"'}, b"%PDF-1.7\n%mock\n")
        if op["id"] == "marking_batches.download":
            return self._send(200, {"content-type": "application/zip", "content-disposition": 'attachment; filename="signed.zip"'}, b"PK\x05\x06" + b"\x00" * 18)
        body = None
        if raw:
            try:
                body = json.loads(raw)
            except ValueError:
                body = None
        return self._json(
            200,
            {
                "object": "mock_echo",
                "operation": op["id"],
                "path_params": params,
                "query": dict(parse_qsl(url.query, keep_blank_values=True)),
                "body": body,
                "numbers": {"score": 0.8312475, "big": 9007199254740993, "neg": -12.5e-7},
            },
        )

    def _presign(self, raw: bytes):
        try:
            files = json.loads(raw or b"{}").get("files") or []
        except ValueError:
            return self._json(400, error_body(400, "invalid_json", "The body is not JSON."))
        host = self.headers.get("host")
        entries = []
        for f in files:
            uid = "upl_" + secrets.token_hex(16)
            entries.append(
                {
                    "upload_id": uid,
                    "url": f"http://{host}/_storage/{uid}?X-Signature=mock",
                    "method": "PUT",
                    "headers": {"Content-Type": f.get("content_type", ""), "Content-MD5": f.get("checksum", "")},
                    "expires_at": "2026-12-01T10:05:00Z",
                }
            )
        return self._json(200, {"object": "upload_list", "uploads": entries, "expires_in": 300, "storage": {"region": "eu-west-1", "region_name": "Ireland", "kind": "regional"}})

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = _handle


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=0)
    ap.add_argument("--openapi", required=True)
    args = ap.parse_args()
    Handler.operations = load_operations(args.openapi)
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    server.daemon_threads = True
    print(f"listening {server.server_address[1]}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    sys.exit(main())
