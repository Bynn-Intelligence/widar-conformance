# widar SDK conformance suite

One suite for widar's eight SDKs: TypeScript, Python, Go, Java, .NET, PHP, Ruby and Rust. Every SDK passes every case before each of its releases, so each behaves the same way: the same requests for the same call, the same errors, the same retries.

## What is here

| Path | What it is |
|---|---|
| `spec/api.json` | widar's API as https://api.widar.com/openapi.json serves it |
| `spec/openapi.json` | The operations the SDKs are made from, one method each |
| `spec/registry.json` | Every action: its API call, CLI command, MCP tool, docs page and parameters |
| `spec/routes.json` | Every route, with who may call it |
| `cases/` | The cases, language-neutral: requests, errors and behaviour (retries, idempotency keys, timeouts, uploads) |
| `fixtures/` | The files the cases send: a small image and a small PDF |
| `mock/server.py` | A mock of the API, made from `spec/openapi.json`, with scripted answers |
| `runner/run.py` | Runs the cases against one SDK's conformance driver and the mock |
| `runner/selftest.py` | Checks the suite itself: the cases, the spec and the mock |
| `drivers.json` | How each SDK's driver is built and run |
| `surfaces.md` | Every operation on every surface: API, CLI, MCP and SDK |

## Run it against an SDK

Python 3.9 or later, and the SDK's own toolchain.

```bash
git clone https://github.com/Bynn-Intelligence/widar-conformance
git clone https://github.com/Bynn-Intelligence/widar-python
python3 widar-conformance/runner/run.py --sdk python --sdk-dir widar-python
```

`--sdk` is `typescript`, `python`, `go`, `java`, `dotnet`, `php`, `ruby` or `rust`; `--only retry` runs the cases whose id holds `retry`. A driver reads one case a line (the client to make, the call to make with it) and writes one result a line (the value, or the error with its class, status, code, message and request id). The runner scripts the mock's answers, sends the case, and compares the result and the requests the mock recorded with what the case expects.

## Support

Write to support@widar.com. Report a security issue to security@widar.com.

## Licence

Apache-2.0. See `LICENSE`.
