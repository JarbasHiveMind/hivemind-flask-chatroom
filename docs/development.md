# Development
<!-- agent-hint
covers: packaging, test layout, the end-to-end harness, CI workflows
source: pyproject.toml, tests/conftest.py, .github/workflows/
generated: no
verify: python3 docs/check_examples.py
see: http-api.md
-->

This page is for a person who changes the code.

## Set up

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[e2e]"
.venv/bin/pytest tests/ --ignore=tests/e2e
.venv/bin/pytest tests/e2e/
```

## Packaging

`pyproject.toml` holds the dependencies, the console script `hivemind-flask-chatroom` and the
package data (the page template and the logo). The version comes from
`hivemind_chatroom/version.py`. The release workflows change that file. Do not edit it by hand.

The `e2e` extra holds the test dependencies. The `test` extra is a second name for it.

## Tests

| File | What it tests |
| :--- | :--- |
| `tests/test_smoke.py` | The message log, the sessions, the routes and the source of the page script, with a mock in place of the HiveMind client |
| `tests/e2e/test_chatroom_e2e.py` | Messages in both directions through a real hivemind-core |
| `tests/e2e/test_identity.py` | Which identity file the app reads |
| `tests/e2e/test_acl.py` | The admission rules of hivemind-core, without the chatroom |
| `tests/e2e/test_bridge1_conformance.py` | The bridge and session rules of hivemind-core, without the chatroom |

The end-to-end tests start hivemind-core in the test process with
[hivescope](https://github.com/JarbasHiveMind/hivescope). `test_chatroom_e2e.py` and
`test_identity.py` connect to it on a loopback WebSocket. `test_acl.py` and
`test_bridge1_conformance.py` connect in the process, without a socket.

For `test_chatroom_e2e.py`, `tests/conftest.py` connects a real `HiveMessageBusClient` and
gives it to `MessageHandler.connect(bus=...)`. These tests call `MessageHandler.say` in place
of `POST /send_message`, and read `MessageHandler.messages` in place of `GET /messages`.

## CI

Most workflows call the shared
[gh-automations](https://github.com/OpenVoiceOS/gh-automations) workflows.

| Workflow file | What it does |
| :--- | :--- |
| `build_tests.yml` | Builds, installs and runs the tests outside `tests/e2e` |
| `e2e_tests.yml` | Runs `tests/e2e/` |
| `coverage.yml` | Measures the coverage of all tests |
| `lint.yml` | Runs `ruff check` |
| `license_tests.yml` | Examines the licenses of the dependencies |
| `pip_audit.yml` | Examines the dependencies for known vulnerabilities |
| `repo-health.yml` | Looks for the necessary repository files |
| `release-preview.yml` | Shows the next version on a pull request |
| `conventional-label.yml` | Labels a pull request from its title |
| `release_workflow.yml` | Publishes a prerelease after a merge to `dev` that changes more than documentation |
| `publish_stable.yml` | Publishes a stable release from `master` |

---

[← Prev](http-api.md) · [Home](index.md)
