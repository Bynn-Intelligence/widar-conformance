#!/usr/bin/env python3
"""Checks the suite itself, with no SDK: every case and spec file reads, every
case that succeeds names an operation of the spec, and the mock answers,
records and takes a scripted answer.

    python3 runner/selftest.py
"""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import run  # noqa: E402

ROOT = run.ROOT


def request(url: str, method: str = "GET", body=None, key: str | None = run.KEY) -> tuple[int, dict]:
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    if data is not None:
        req.add_header("content-type", "application/json")
    if key:
        req.add_header("authorization", "Bearer " + key)
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status, json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"null")


def main() -> int:
    problems: list[str] = []

    for f in sorted((ROOT / "spec").glob("*.json")) + [ROOT / "drivers.json"]:
        try:
            json.load(open(f))
        except ValueError as e:
            problems.append(f"{f.relative_to(ROOT)}: not JSON ({e})")

    cases = run.load_cases(None)
    ids = [c["id"] for c in cases]
    if not cases:
        problems.append("no case found")
    for dup in sorted({i for i in ids if ids.count(i) > 1}):
        problems.append(f"case {dup}: given twice")

    doc = json.load(open(ROOT / "spec" / "openapi.json"))
    operations = {o.get("operationId") for p in doc.get("paths", {}).values() for o in p.values() if isinstance(o, dict)}
    for c in cases:
        named = (c.get("call") or {}).get("operation")
        succeeds = ((c.get("expect") or {}).get("result") or {}).get("ok")
        if named and succeeds and named not in operations:
            problems.append(f"case {c['id']}: operation {named} is not in spec/openapi.json")
    drivers = json.load(open(ROOT / "drivers.json"))
    for name, spec in drivers.items():
        if not spec.get("run"):
            problems.append(f"drivers.json {name}: no run command")

    mock = run.Mock(ROOT / "spec" / "openapi.json")
    try:
        op = next(
            (m, p, o)
            for p, item in doc["paths"].items()
            for m, o in item.items()
            if isinstance(o, dict) and m == "get" and "{" not in p
        )
        method, path, o = op[0].upper(), op[1], op[2]
        mock.call("POST", "/_mock/reset", {})
        status, body = request(mock.url + path, method)
        if status != 200 or (body or {}).get("operation") != o.get("operationId"):
            problems.append(f"mock: {method} {path} answered {status} {body!r:.200}, not its echo")
        status, _ = request(mock.url + path, method, key=None)
        public = o.get("security") == []
        if status != 401 and not public:
            problems.append(f"mock: {method} {path} with no key answered {status}, not 401")
        mock.call("POST", "/_mock/script", {"responses": [{"status": 503, "json": {"scripted": True}}]})
        status, body = request(mock.url + path, method)
        if status != 503 or body != {"scripted": True}:
            problems.append(f"mock: the scripted answer came back as {status} {body!r:.200}")
        seen = mock.call("GET", "/_mock/requests")["requests"]
        if len(seen) != 3:
            problems.append(f"mock: {len(seen)} requests recorded, not 3")
    finally:
        mock.stop()

    for p in problems:
        print("FAIL " + p)
    print(f"selftest: {len(cases)} cases, {len(operations)} operations, {len(drivers)} drivers, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
