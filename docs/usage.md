# Use the chatroom
<!-- agent-hint
covers: room address, form fields and their defaults, per-user sessions, what the room shows, limits
source: hivemind_chatroom/__main__.py, hivemind_chatroom/templates/room.html
generated: no
verify: python3 docs/check_examples.py
see: http-api.md
-->

This page tells you what the web page does and what its fields mean.

## Open the page

`http://localhost:8985/` sends you to `/chatroom/anon_user/flask/en`. The general form of the
address is `/chatroom/<username>/<site_id>/<lang>`, for example
`/chatroom/alice/livingroom/en`.

The values in the address show as grey hints in the fields. The fields are empty. A message
carries the text that you type in the fields, and not the hints. The page loads again after
each message, so type your values for each message.

## Fields

| Field | Label on the page | Value for an empty field |
| :--- | :--- | :--- |
| `username` | Username | `anon_user` |
| `lang` | Language Code | `en` |
| `site_id` | Site ID | `flask` |

The language code goes to the assistant with the message. The assistant decides which
languages it can answer. The text of the web page is in English.

## Users and sessions

All visitors are in one room, and each visitor reads all messages. The app keeps one
OpenVoiceOS session for each user name. Two visitors who type the same name share one
session.

The session holds the language and the site id of the last message of that user. The session
state that a reply carries goes back with the next message of the same user.

## What the room shows

Your line shows with your name. Each line from the assistant shows with the name `HiveMind`.
The app shows these messages from hivemind-core:

| Message | The room shows |
| :--- | :--- |
| `speak` | `@<username> - <utterance>` |
| `ovos.common_play.play` | `<artist> - <title>`, then the address of the track |
| `mycroft.audio.service.play` | The list of tracks as text |

The page shows user names and messages as plain text, so HTML tags in them have no effect.

The page reads the message log each second. A line that starts with a web address that has a
domain name shows as a link. The full line becomes the link. If such a line starts with
`http://` or `https://` and ends in `.png`, `.jpg`, `.jpeg`, `.gif` or `.bmp`, it shows as a
small image.

Some `youtube.com` addresses show in an embedded frame and not as a link. These addresses
have two or more parts in the path, for example the player address
`https://www.youtube.com/embed/<id>`. A `https://www.youtube.com/watch?v=<id>` address
stays a link.

## Limits

- The app has no login.
- The app is text only. It has no microphone and plays no audio.
- A `speak` message whose context has no `user` does not show in the room.
- The app keeps the messages in memory. A restart of the app clears the room.

---

[← Prev](configuration.md) · [Home](index.md) · [Next →](http-api.md)
