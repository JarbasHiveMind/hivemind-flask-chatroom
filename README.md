# HiveMind Flask Chatroom
<!-- agent-hint
covers: what the chatroom is, how to install it, one quickstart, links to the documentation
source: hivemind_chatroom/__main__.py, hivemind_chatroom/templates/room.html, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

![HiveMind Flask template logo](./flask.png)

This web app is a shared text chatroom for [HiveMind](https://github.com/JarbasHiveMind).
It connects to [hivemind-core](https://github.com/JarbasHiveMind/HiveMind-core) as one client.
Each person who opens the web page can send messages to the assistant behind hivemind-core.
The visitors need no HiveMind credentials.

## Install

```bash
uv venv
source .venv/bin/activate
uv pip install --prerelease=allow hivemind-flask-chatroom
```

The flag is necessary because the features on these pages are in prereleases.

## Quickstart

You need hivemind-core with an assistant behind it. By default, hivemind-core uses
OpenVoiceOS on the same computer.

1. On the server, install and start hivemind-core.

    ```bash
    uv venv
    source .venv/bin/activate
    uv pip install --prerelease=allow hivemind-core
    hivemind-core listen
    ```

2. In a second terminal on the server, create a client for the chatroom.

    ```bash
    source .venv/bin/activate
    hivemind-core add-client --name flask-chatroom --allow recognizer_loop:utterance
    ```

    The command prints an access key and a password. Keep `--allow`, because hivemind-core
    refuses each message type that you do not grant.

3. On the chatroom computer, store the identity and test it.

    ```bash
    hivemind-client --app flask-chatroom set-identity \
      --key <access-key> --password <password> --host <server-address>
    hivemind-client --app flask-chatroom test-identity
    ```

    A successful test prints `== Identity successfully connected to HiveMind!`.

4. Start the chatroom.

    ```bash
    hivemind-flask-chatroom
    ```

5. Open `http://localhost:8985`. Type your name in **Username** and your question in the
   message field. Select **Send**.

The **Username**, **Language Code** and **Site ID** fields are empty after each message. An
empty field sends `anon_user`, `en` or `flask`.

> [!WARNING]
> The app has no login. By default, it listens on all network interfaces. Each person who can
> open the port can read the room and send messages. To keep the app on one computer, start it
> with `--host 127.0.0.1`.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Configuration](docs/configuration.md) | The identity file, the command-line options, the logs and the connection faults |
| [Use the chatroom](docs/usage.md) | The page address, the fields, the sessions and what the room shows |
| [HTTP and Python reference](docs/http-api.md) | The routes, the message log and the use from Python |
| [Development](docs/development.md) | The tests and the CI workflows |
| [HiveMind community docs: Choosing a Satellite](https://jarbashivemind.github.io/HiveMind-community-docs/satellites/) | The HiveMind satellites, for one device each, and how to choose one |

## Related project

With [HiveMind-webchat](https://github.com/JarbasHiveMind/HiveMind-webchat), the browser of
each visitor connects to hivemind-core with credentials that the visitor enters.

## License

Apache 2.0. See [LICENSE](./LICENSE).
