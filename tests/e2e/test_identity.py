"""The chatroom connects with the identity of its own application name.

hivemind-core pins the key of a client on first contact and refuses that
client with another key.
"""
from queue import Queue

import pytest
from hivemind_bus_client.identity import NodeIdentity
from hivescope.topology import TopologyBuilder
from json_database import JsonStorage

from hivemind_chatroom import MessageHandler

KEY = "test-access-key"
PASSWORD = "pinned-horse-battery-staple-92"


class Server:
    """A real hivemind-core on a loopback port."""

    def __init__(self):
        self._builder = TopologyBuilder()
        master = self._builder.add_master("M0", use_loopback=True)
        master.register_satellite(KEY, password=PASSWORD,
                                  allowed_types=["recognizer_loop:utterance"])
        self._builder.start_all()
        self.port = int(master.network_protocol.url.rstrip("/").rsplit(":", 1)[1])
        self._received = Queue()
        master.agent_protocol.bus.on("recognizer_loop:utterance", self._received.put)

    def assert_accepts_the_chatroom(self):
        """The server refuses a wrong key after connect() returned, so send."""
        MessageHandler.say("hello", "alice", "en", "flask")
        assert self._received.get(timeout=30).data["utterances"] == ["hello"]

    def stop(self):
        self._builder.stop_all()


@pytest.fixture
def config_home(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    return tmp_path / "hivemind"


@pytest.fixture
def server(config_home):
    server = Server()
    yield server
    if MessageHandler.hivemind is not None:
        MessageHandler.hivemind.close()
    MessageHandler.hivemind = None
    MessageHandler.messages = []
    MessageHandler.sessions.clear()
    server.stop()


def _provision(identity_file, server):
    """What `hivemind-client set-identity` stores."""
    identity = NodeIdentity(identity_file=JsonStorage(str(identity_file)))
    identity.access_key = KEY
    identity.password = PASSWORD
    identity.default_master = "ws://127.0.0.1"
    identity.default_port = server.port
    identity.save()


def test_the_chatroom_reads_and_keeps_its_own_identity(server, config_home):
    own = config_home / "hivemind-flask-chatroom"
    own.mkdir(parents=True)
    _provision(own / "_identity.json", server)

    MessageHandler.connect()
    server.assert_accepts_the_chatroom()

    assert (own / "unnamed-node_noise.key").exists()
    assert not (config_home / "_identity.json").exists()


def test_an_installation_with_only_the_shared_file_keeps_it(server, config_home):
    config_home.mkdir(exist_ok=True)
    _provision(config_home / "_identity.json", server)

    MessageHandler.connect()
    server.assert_accepts_the_chatroom()

    assert (config_home / "unnamed-node_noise.key").exists()
    assert not (config_home / "hivemind-flask-chatroom").exists()
