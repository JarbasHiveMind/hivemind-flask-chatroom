# AGENTS.md: hivemind-flask-chatroom

A Flask web app that shares one HiveMind client with many browser visitors. It sends their
text to hivemind-core and shows the replies in one room.

## Map

| Path | Content |
| :--- | :--- |
| `hivemind_chatroom/__main__.py` | Flask routes, `MessageHandler`, command line |
| `hivemind_chatroom/__init__.py` | Public names of the package |
| `hivemind_chatroom/templates/room.html` | The chat page and its script |
| `hivemind_chatroom/static/` | Logo of the chat page |
| `hivemind_chatroom/version.py` | Version, written by the release workflows |
| `tests/test_smoke.py` | Tests without a server |
| `tests/e2e/`, `tests/conftest.py` | Tests with a real hivemind-core (hivescope) |
| `docs/` | Documentation, entry page `docs/index.md` |
| `docs/check_examples.py` | Compares the tables of the pages with the source |

## Commands

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[e2e]"
.venv/bin/pytest tests/ --ignore=tests/e2e   # build_tests.yml
.venv/bin/pytest tests/e2e/                  # e2e_tests.yml
ruff check .                                 # lint.yml
python3 docs/check_examples.py               # docs
```

`coverage.yml` runs all of `tests/` with coverage of `hivemind_chatroom`.

## Rules that tests and workflows enforce

- The app reads the identity of the application `flask-chatroom`, and then creates no shared
  identity file. With only the shared file, it reads that file and creates no file for the
  application (`tests/e2e/test_identity.py`).
- Each user name has its own session, with the language and site id of the message
  (`tests/test_smoke.py`).
- A reply shows as `@<username> - <utterance>` (`tests/test_smoke.py`,
  `tests/e2e/test_chatroom_e2e.py`).
- `tests/e2e/test_acl.py` and `tests/e2e/test_bridge1_conformance.py` test the server rules.
  Do not weaken their assertions to make a change pass.
- The release workflows own `hivemind_chatroom/version.py`. Do not edit it.
- A pull request title uses a conventional prefix (`fix:`, `feat:`, `docs:`), which
  `conventional-label.yml` and `release-preview.yml` read.

## Design rule

The app holds one HiveMind identity for all visitors. Do not add a form that takes HiveMind
credentials from a browser.

## Docs

A change to a route, an option, a form field or a subscribed message changes the table in
`docs/` in the same commit. `python3 docs/check_examples.py` must exit 0.
