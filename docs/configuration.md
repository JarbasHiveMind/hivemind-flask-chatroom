# Configuration
<!-- agent-hint
covers: server grant, identity file, command-line options, logs, session settings, network and connection faults
source: hivemind_chatroom/__main__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: usage.md
-->

This page tells you how to give the chatroom a HiveMind identity and how to start it. It also
tells you what to do when the app does not connect.

## The server

hivemind-core needs three things for the chatroom:

- A client for the chatroom. Give the chatroom its own client, because hivemind-core accepts
  only one identity for each access key.
- The grant for `recognizer_loop:utterance`. This is the message type that the chatroom sends.
- An assistant. The default agent plugin of hivemind-core uses the OpenVoiceOS message bus on
  the same computer.

To add the grant to a client that exists, run this command on the server:

```bash
hivemind-core allow-msg recognizer_loop:utterance <node-id>
```

## The identity file

The app takes no credentials on the command line. It reads the HiveMind identity of the
application `flask-chatroom` from this file:

```
~/.config/hivemind/flask-chatroom/_identity.json
```

`XDG_CONFIG_HOME` moves the `~/.config` part. When this file does not exist and the shared
`~/.config/hivemind/_identity.json` exists, the app reads the shared file and logs a warning.

Write the file with `hivemind-client`, which the install of the chatroom includes:

```bash
hivemind-client --app flask-chatroom set-identity \
  --key <access-key> --password <password> --host <server-address>
```

- `--host` is a host name, or an address that starts with `ws://` or `wss://`. The command
  adds `ws://` to a host name.
- `--port` sets the port of hivemind-core. When you give no port and the file holds none, the
  command stores `5678`.
- `--siteid` has no effect on the chatroom. The app sets the site id of its connection to
  `flask`, and each message carries the site id of the web form.

The password is a secret. The access key is an identifier.

## Command-line options

| Option | Default | Effect |
| :--- | :--- | :--- |
| `--port` | `8985` | Port of the web server |
| `--host` | `0.0.0.0` | Address that the web server listens on |
| `--log-level` | `DEBUG` | Log level, for example `DEBUG`, `INFO` or `ERROR` |
| `--log-path` | none | Log directory, or `stdout` |

```bash
hivemind-flask-chatroom --host 127.0.0.1 --port 8985 --log-level INFO
```

## Logs

The app writes the log to the console and to the file `flask-chat.log`. Without `--log-path`,
the file is in `~/.local/state/hivemind/`. `XDG_STATE_HOME` moves the `~/.local/state` part.
With `--log-path stdout`, the app writes to the console only.

## Session settings

The app has no configuration keys of its own. Each message carries an OpenVoiceOS session.
The session takes the intent pipeline, the location and the unit settings from the
OpenVoiceOS configuration of the chatroom computer. hivemind-core passes them to the
assistant. To change them for the chatroom, set them in `mycroft.conf` on that computer.

## Network

The web server speaks plain HTTP and has no login. For use outside a private network, put a
reverse proxy in front of the app, and configure TLS and a login in the proxy. HiveMind
encrypts the connection between the app and hivemind-core.

## Startup and reconnect

The app connects to hivemind-core before it opens the web port. While hivemind-core does not
answer, the app waits and tries again, and the web page does not open. After a lost
connection, the client connects again by itself.

## Connection faults

| What you see | What to do |
| :--- | :--- |
| `NodeIdentity not set, please pass key and password or call 'hivemind-client set-identity'` | Run `set-identity` with `--app flask-chatroom`, a key and a password |
| `host not set, please pass host and port or call 'hivemind-client set-identity'` | Run `set-identity` with `--app flask-chatroom` and `--host` |
| The web page does not open | Make sure that hivemind-core runs. Then run `test-identity` |
| `HiveMind refused this identity: invalid api key` | Examine the access key. Make sure that `hivemind-core list-clients` on the server shows the client |
| `protocol v3 Noise handshake FAILED (wrong password or tampered negotiation)` | Run `set-identity` with `--app flask-chatroom` and the correct `--password`. Then start the app again |
| `client Noise static key contradicts the pinned key` | A different program or computer used the access key first, or the chatroom lost its key. Create another client, or reset the key as described below. Then start the app again |
| `too many failed handshakes` | hivemind-core refused the access key after repeated failures. Correct the cause of the first failure. Wait one minute, then start the app again |
| The room shows your line and no reply | Add the grant for `recognizer_loop:utterance`, and make sure that the assistant runs |

hivemind-core binds an access key to the encryption key of the first client that uses it.
If the chatroom loses that key, for example on a different computer, hivemind-core refuses
the access key. Then run `hivemind-core reset-noise-pin <node-id>` on the server.

The chatroom also keeps the key of the server. hivemind-core can lose its key, for example
after a move to a different computer without its configuration folder. The chatroom then
refuses the server. Run this command on the chatroom computer, then start the app again:

```bash
hivemind-client --app flask-chatroom forget-server
```

---

[Home](index.md) · [Next →](usage.md)
