# HiveMind Flask Chatroom documentation
<!-- agent-hint
covers: the message path and the list of documentation pages
source: hivemind_chatroom/__main__.py
generated: no
verify: python3 docs/check_examples.py
see: configuration.md
-->

Many web visitors share one HiveMind client and chat with the assistant behind hivemind-core.
To install the app, see the [README](../README.md#install).

```mermaid
flowchart LR
    A[Browsers] -->|HTTP| B[Chatroom app<br/>one HiveMind client]
    B -->|HiveMind, encrypted| C[hivemind-core]
    C --> D[Assistant]
    D --> C
    C --> B
    B -->|the page reads /messages| A
```

| Page | What you get there |
| :--- | :--- |
| [Configuration](configuration.md) | The identity file, the command-line options, the logs and the connection faults |
| [Use the chatroom](usage.md) | The page address, the fields, the sessions and what the room shows |
| [HTTP and Python reference](http-api.md) | The routes, the message log and the use from Python |
| [Development](development.md) | The tests and the CI workflows |
