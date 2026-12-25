# HTTP and Python reference
<!-- agent-hint
covers: HTTP routes, form fields, message log format, the message sent to hivemind-core, the Python names
source: hivemind_chatroom/__main__.py, hivemind_chatroom/__init__.py, tests/test_smoke.py
generated: no
verify: python3 docs/check_examples.py
see: usage.md
-->

This page is for programs that talk to the chatroom, and for Python code that uses it.

## Routes

| Method | Route | What it does |
| :--- | :--- | :--- |
| `GET` | `/` | Redirects to `/chatroom/anon_user/flask/en` |
| `GET` | `/chatroom/<username>/<site_id>/<lang>` | Returns the chat page |
| `POST` | `/send_message` | Sends a message, then redirects to the chat page |
| `GET` | `/messages` | Returns the message log as JSON |

No route asks for a login.

## Send a message

`POST /send_message` takes the form fields `username`, `lang`, `site_id` and `message`. Send
all four fields. An empty `username`, `lang` or `site_id` takes its default.

```bash
curl -i -X POST http://127.0.0.1:8985/send_message \
  -d username=alice -d site_id=livingroom -d lang=en -d "message=what time is it"
```

The answer is a redirect to `/chatroom/alice/livingroom/en`. The reply of the assistant does
not come in this answer. Read it from `/messages`.

## Message log

`GET /messages` returns a list. Each entry has three keys. `incoming` is `true` for a line
from hivemind-core and `false` for a line from a visitor.

```json
[
  {"incoming": false, "username": "alice", "message": "good morning"},
  {"incoming": true, "username": "HiveMind", "message": "@alice - the weather is sunny"}
]
```

## Message to hivemind-core

For each line, the app sends a `recognizer_loop:utterance` message:

```json
{
  "type": "recognizer_loop:utterance",
  "data": {"utterances": ["what time is it"], "lang": "en"},
  "context": {
    "source": "JarbasFlaskChatRoomV0.2",
    "platform": "JarbasFlaskChatRoomV0.2",
    "destination": "skills",
    "user": "alice",
    "session": {"session_id": "alice", "lang": "en", "site_id": "livingroom"}
  }
}
```

The `session` object holds more keys than this example shows. hivemind-core sets `source` and
`destination` again. For a client that is not an administrator, it also puts a prefix on the
session id, and it removes the prefix from the reply.

## Python

The package `hivemind_chatroom` exports `app`, `MessageHandler`, `main`, `platform`,
`bot_name` and `__version__`. `app` is the Flask application. This code starts the chatroom
without the command line:

```python
from hivemind_chatroom import MessageHandler, app

MessageHandler.connect()
app.run("127.0.0.1", 8985)
```

The class methods of `MessageHandler`:

| Call | What it does |
| :--- | :--- |
| `connect(bus=None, site_id="flask")` | Connects and subscribes to the replies |
| `say(utterance, username="Anon", lang="en", site_id="flask")` | Adds a line to the room and sends it |

With `bus`, give a `HiveMessageBusClient` that is connected. `connect` then uses it, does not
read the identity file and ignores `site_id`. `MessageHandler.messages` is the message log.

---

[← Prev](usage.md) · [Home](index.md) · [Next →](development.md)
