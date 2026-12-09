#!/usr/bin/env python3
"""Runs the conformance suite against one SDK's driver.

    python3 runner/run.py --sdk python            # the driver drivers.json names
    python3 runner/run.py --sdk go --only retry   # cases whose id has "retry"
    python3 runner/run.py --sdk all               # every SDK in drivers.json
    python3 runner/run.py --sdk python --sdk-dir ../widar-python   # an SDK checked out on its own

A driver is a small program in the SDK's own language that reads one case a
line on stdin (the client to make, the call to make with it) and writes one
result a line on stdout (the value or the error the SDK gave). The runner
starts the mock server, scripts its answers for each case, sends the case,
and compares the driver's result and the requests the mock recorded with
what the case expects. Every case runs; the exit is 1 when any failed.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SDKS = ROOT.parent
# --sdk-dir: the SDK's own checkout, in place of its folder beside this one
SDK_DIR: Path | None = None


def sdk_dir(spec: dict) -> Path:
    return SDK_DIR or SDKS / spec["dir"]
KEY = "wd_test_" + "0123456789abcdef" * 4
OTHER_KEY = "wd_live_" + "fedcba9876543210" * 4


# ---- the mock -------------------------------------------------------------
class Mock:
    def __init__(self, openapi: Path):
        self.proc = subprocess.Popen(
            [sys.executable, str(ROOT / "mock" / "server.py"), "--port", "0", "--openapi", str(openapi)],
            stdout=subprocess.PIPE,
            text=True,
        )
        line = self.proc.stdout.readline().split()
        self.port = int(line[1])
        self.url = f"http://127.0.0.1:{self.port}"

    def call(self, method: str, path: str, body=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.url + path, data=data, method=method)
        with urllib.request.urlopen(req, timeout=10) as r:
            return json.loads(r.read())

    def stop(self):
        self.proc.terminate()
        self.proc.wait(5)


# ---- a driver ---------------------------------------------------------------
class Driver:
    def __init__(self, spec: dict, env: dict | None = None):
        self.spec = spec
        full = dict(os.environ)
        for k in ("WIDAR_API_KEY", "WIDAR_BASE_URL"):
            full.pop(k, None)
        # where the fixtures are, for a driver that runs in a container
        full["WIDAR_CONFORMANCE_FIXTURES"] = str(ROOT / "fixtures")
        full.update(env or {})
        self.proc = subprocess.Popen(
            spec["run"],
            shell=True,
            cwd=sdk_dir(self.spec),
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=full,
        )
        self.lines: list[str] = []
        self.cond = threading.Condition()
        threading.Thread(target=self._read, daemon=True).start()
        self.err: list[str] = []
        threading.Thread(target=self._read_err, daemon=True).start()

    def _read(self):
        for line in self.proc.stdout:
            with self.cond:
                self.lines.append(line)
                self.cond.notify_all()
        with self.cond:
            self.cond.notify_all()

    def _read_err(self):
        for line in self.proc.stderr:
            self.err.append(line)
            del self.err[:-40]

    def send(self, case: dict, timeout: float = 60.0) -> dict:
        self.proc.stdin.write(json.dumps(case) + "\n")
        self.proc.stdin.flush()
        deadline = time.time() + timeout
        with self.cond:
            while not self.lines:
                if self.proc.poll() is not None:
                    raise RuntimeError("driver exited: " + "".join(self.err[-10:]))
                left = deadline - time.time()
                if left <= 0:
                    raise RuntimeError("driver gave no answer in time")
                self.cond.wait(min(left, 0.5))
            return json.loads(self.lines.pop(0))

    def stop(self):
        try:
            self.proc.stdin.close()
            self.proc.wait(10)
        except Exception:
            self.proc.kill()


# ---- matching ---------------------------------------------------------------
def match(expected, actual, where: str, problems: list):
    """`expected` holds the case's values; a string `<...>` is a rule."""
    if isinstance(expected, str) and expected.startswith("<") and expected.endswith(">"):
        rule = expected[1:-1]
        if rule == "any":
            return
        if rule == "present":
            if actual is None or actual == "":
                problems.append(f"{where}: expected a value, got {actual!r}")
            return
        if rule == "absent":
            if actual is not None:
                problems.append(f"{where}: expected none, got {actual!r}")
            return
        if rule.startswith("prefix:"):
            if not isinstance(actual, str) or not actual.startswith(rule[7:]):
                problems.append(f"{where}: expected to start {rule[7:]!r}, got {actual!r}")
            return
        if rule.startswith("regex:"):
            if not isinstance(actual, str) or not re.fullmatch(rule[6:], actual):
                problems.append(f"{where}: expected to match {rule[6:]!r}, got {actual!r}")
            return
        if rule.startswith("contains:"):
            if not isinstance(actual, str) or rule[9:] not in actual:
                problems.append(f"{where}: expected to contain {rule[9:]!r}, got {actual!r}")
            return
        if rule.startswith("excludes:"):
            if not isinstance(actual, str) or rule[9:] in actual:
                problems.append(f"{where}: expected a text without {rule[9:]!r}, got {actual!r}")
            return
        if rule.startswith("number:"):
            lo, hi = (float(x) for x in rule[7:].split(".."))
            if not isinstance(actual, (int, float)) or not lo <= actual <= hi:
                problems.append(f"{where}: expected a number in {lo}..{hi}, got {actual!r}")
            return
    if isinstance(expected, dict):
        if not isinstance(actual, dict):
            problems.append(f"{where}: expected an object, got {actual!r}")
            return
        for k, v in expected.items():
            match(v, actual.get(k), f"{where}.{k}", problems)
        return
    if isinstance(expected, list):
        if not isinstance(actual, list) or len(actual) != len(expected):
            problems.append(f"{where}: expected {expected!r}, got {actual!r}")
            return
        for i, (e, a) in enumerate(zip(expected, actual)):
            match(e, a, f"{where}[{i}]", problems)
        return
    if isinstance(expected, float) or isinstance(actual, float):
        if not isinstance(actual, (int, float)) or isinstance(actual, bool) or expected != actual:
            problems.append(f"{where}: expected {expected!r}, got {actual!r}")
        return
    if expected != actual or type(expected) is not type(actual):
        problems.append(f"{where}: expected {expected!r}, got {actual!r}")


def substitute(value, mock: Mock, files: Path):
    if isinstance(value, str):
        return (
            value.replace("$MOCK", mock.url)
            .replace("$KEY", KEY)
            .replace("$OTHER_KEY", OTHER_KEY)
            .replace("$FILES", str(files))
            .replace("$CLOSED", "http://127.0.0.1:9")
        )
    if isinstance(value, dict):
        return {k: substitute(v, mock, files) for k, v in value.items()}
    if isinstance(value, list):
        return [substitute(v, mock, files) for v in value]
    return value


def check_case(case: dict, result: dict, requests: list, elapsed: float) -> list:
    problems: list = []
    exp = case["expect"]
    if "result" in exp:
        match(exp["result"], result, "result", problems)
    if "request_count" in exp and len(requests) != exp["request_count"]:
        problems.append(f"requests: expected {exp['request_count']}, got {len(requests)}: " + ", ".join(f"{r['method']} {r['path']}" for r in requests))
    for i, want in enumerate(exp.get("requests", [])):
        if i >= len(requests):
            problems.append(f"request[{i}]: none was sent")
            continue
        got = requests[i]
        for k in ("method", "path", "raw_path", "raw_query"):
            if k in want:
                match(want[k], got[k], f"request[{i}].{k}", problems)
        if "query" in want:
            match(want["query"], got["query"], f"request[{i}].query", problems)
            extra = set(got["query"]) - set(want["query"])
            if extra:
                problems.append(f"request[{i}].query: unexpected {sorted(extra)}")
        if "body" in want:
            match(want["body"], got["body"], f"request[{i}].body", problems)
            if isinstance(want["body"], dict) and isinstance(got["body"], dict):
                extra = set(got["body"]) - set(want["body"])
                if extra:
                    problems.append(f"request[{i}].body: unexpected {sorted(extra)}")
        for h, v in (want.get("headers") or {}).items():
            match(v, got["headers"].get(h.lower()), f"request[{i}].headers.{h}", problems)
    if exp.get("same_idempotency_key"):
        keys = {r["headers"].get("idempotency-key") for r in requests if r["method"] != "PUT" or "_storage" not in r["path"]}
        if len(keys) != 1 or None in keys:
            problems.append(f"idempotency keys differ across attempts: {keys}")
    if exp.get("distinct_idempotency_keys"):
        keys = [r["headers"].get("idempotency-key") for r in requests]
        if len(set(keys)) != len(keys) or None in keys:
            problems.append(f"each call should carry its own idempotency key: {keys}")
    if "min_elapsed" in exp and elapsed < exp["min_elapsed"]:
        problems.append(f"took {elapsed:.2f}s, expected at least {exp['min_elapsed']}s")
    if "max_elapsed" in exp and elapsed > exp["max_elapsed"]:
        problems.append(f"took {elapsed:.2f}s, expected at most {exp['max_elapsed']}s")
    return problems


def load_cases(only: str | None) -> list:
    cases = []
    for f in sorted((ROOT / "cases").glob("*.json")):
        cases.extend(json.load(open(f))["cases"])
    if only:
        cases = [c for c in cases if only in c["id"]]
    return cases


def run_sdk(name: str, spec: dict, cases: list, mock: Mock, verbose: bool) -> tuple[int, int, list]:
    files = ROOT / "fixtures"
    if spec.get("build"):
        b = subprocess.run(spec["build"], shell=True, cwd=sdk_dir(spec), capture_output=True, text=True)
        if b.returncode != 0:
            return 0, len(cases), [f"{name}: build failed:\n{b.stdout[-3000:]}\n{b.stderr[-3000:]}"]
    driver = Driver(spec)
    passed, failed, report = 0, 0, []
    try:
        for case in cases:
            case = substitute(case, mock, files)
            env = case.get("process_env")
            mock.call("POST", "/_mock/reset", {})
            if case.get("script"):
                mock.call("POST", "/_mock/script", {"responses": substitute(case["script"], mock, files)})
            sent = substitute({k: case[k] for k in ("client", "call", "helper") if k in case}, mock, files)
            sent["id"] = case["id"]
            started = time.time()
            try:
                if env:
                    one = Driver(spec, substitute(env, mock, files))
                    try:
                        result = one.send(sent)
                    finally:
                        one.stop()
                else:
                    result = driver.send(sent)
            except RuntimeError as e:
                result = {"driver_failure": str(e)}
                driver.stop()
                driver = Driver(spec)
            elapsed = time.time() - started
            requests = mock.call("GET", "/_mock/requests")["requests"]
            problems = check_case(case, result, requests, elapsed)
            if problems:
                failed += 1
                report.append(f"FAIL {name} {case['id']}\n  " + "\n  ".join(problems) + (f"\n  result: {json.dumps(result)[:600]}" if verbose else ""))
            else:
                passed += 1
    finally:
        driver.stop()
    return passed, failed, report


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sdk", required=True, help="a name in drivers.json, or all")
    ap.add_argument("--only", help="run the cases whose id contains this")
    ap.add_argument("--openapi", default=str(ROOT / "spec" / "openapi.json"))
    ap.add_argument("--sdk-dir", help="the SDK's own checkout, when it is not beside this suite")
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args()
    global SDK_DIR
    if args.sdk_dir:
        if args.sdk == "all":
            ap.error("--sdk-dir is for one SDK")
        SDK_DIR = Path(args.sdk_dir).resolve()
    drivers = json.load(open(ROOT / "drivers.json"))
    names = list(drivers) if args.sdk == "all" else [args.sdk]
    cases = load_cases(args.only)
    mock = Mock(Path(args.openapi))
    total_failed = 0
    try:
        for name in names:
            passed, failed, report = run_sdk(name, drivers[name], cases, mock, args.verbose)
            for line in report:
                print(line)
            print(f"{name}: {passed} passed, {failed} failed, {len(cases)} cases")
            total_failed += failed
    finally:
        mock.stop()
    return 1 if total_failed else 0


if __name__ == "__main__":
    sys.exit(main())
