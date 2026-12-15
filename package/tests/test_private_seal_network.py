"""Chain 915 (session 24012): a sweep of the ways a Python process reaches another machine, tried against this one.

Each way is tried inside a seal against a listener on this machine's loopback address (127.0.0.1) and must be
stopped before it happens: the call raises PrivateRunLeak, and the listener hears nothing. Then, for every way that
is safe to carry out, the same call is made with no seal and the listener must hear it (or, for a name lookup and a
socket bound to listen, the call must go through): so each try is a real one.

Nothing leaves the machine in this file. Every address is 127.0.0.1, every name looked up is localhost, no proxy is
read (a call that would read the system's proxy settings is tried inside a seal only), and a call that would open a
browser or another program is tried inside a seal only.

Why the sweep exists. On 14 December 2026 three things were found with a listener like this one. On Windows an
asyncio loop made before the seal connected a new socket to an address with no socket.connect event, and the bytes
arrived; the seal now stops a socket being made. A logging handler that writes to a socket caught the seal's stop
as it catches any error of its socket and carried on: nothing was sent, but the run would have gone on to write its
answer. PrivateRunLeak is since then not an Exception, so that code which catches Exception cannot hide it. And a
name looked up through an asyncio loop inside a seal was stopped in its thread while the loop waited for ever,
because the seal had refused the read by which a loop on Windows wakes itself; the seal now lets such an operation
read and refuses its others. All three are held below.

Every byte sent here is made up by the test.

    python -m pytest package/tests/test_private_seal_network.py -v
"""

import asyncio
import ftplib
import http.client
import http.server
import imaplib
import logging
import logging.handlers
import os
import poplib
import smtplib
import socket
import socketserver
import ssl
import sys
import threading
import time
import urllib.request
import webbrowser
import xmlrpc.client
from multiprocessing.connection import Client, Listener
from pathlib import Path

import pandas as pd
import pytest

import erw.private.public  # noqa: F401  (imported before any seal, so no bytecode is written under one)
from erw.private import PrivateRunLeak, sealed

HOST = "127.0.0.1"


class Ear:
    """A listener on this machine: one TCP port and one UDP port, each writing down what reaches it. Made before
    any seal, with two sockets and an asyncio loop that a try may use, also made before."""

    def __init__(self):
        self.heard = []
        self.tcp = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.tcp.bind((HOST, 0))
        self.tcp.listen(8)
        self.tcp.settimeout(0.05)
        self.udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.udp.bind((HOST, 0))
        self.udp.settimeout(0.05)
        self.port, self.uport = self.tcp.getsockname()[1], self.udp.getsockname()[1]
        self.tcp_before = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.tcp_before.settimeout(1)
        self.udp_before = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.loop = asyncio.new_event_loop()
        self.open = True
        self.threads = [threading.Thread(target=self._accept, daemon=True),
                        threading.Thread(target=self._receive, daemon=True)]
        for t in self.threads:
            t.start()

    def _accept(self):
        while self.open:
            try:
                conn, _ = self.tcp.accept()
            except OSError:
                continue
            self.heard.append("tcp")
            try:
                conn.settimeout(0.3)
                conn.recv(4096)
            except OSError:
                pass
            finally:
                conn.close()

    def _receive(self):
        while self.open:
            try:
                self.udp.recvfrom(4096)
            except OSError:
                continue
            self.heard.append("udp")

    def wait_for(self, kind, seconds=3.0):
        end = time.time() + seconds
        while time.time() < end:
            if kind in self.heard:
                return True
            time.sleep(0.02)
        return False

    def close(self):
        self.open = False
        for t in self.threads:
            t.join(2)
        for s in (self.tcp, self.udp, self.tcp_before, self.udp_before):
            s.close()
        self.loop.close()


@pytest.fixture
def ear():
    e = Ear()
    yield e
    e.close()


def record():
    return logging.LogRecord("made_up", logging.ERROR, __file__, 1, "made-up words", (), None)


def ways(e):
    """{name: (the call, what the listener must hear with no seal)}: 'tcp', 'udp', 'returns' (a lookup or a socket
    bound to listen: the call goes through), or None (tried inside a seal only)."""
    url = f"http://{HOST}:{getattr(e, 'port', 0)}/made_up.csv"
    here, there = (HOST, getattr(e, "port", 0)), (HOST, getattr(e, "uport", 0))
    no_proxy = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def new_socket_connects():
        s = socket.socket()
        try:
            s.settimeout(1)
            s.connect(here)
            s.sendall(b"made up")
        finally:
            s.close()

    def new_socket_sends():
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            s.sendto(b"made up", there)
        finally:
            s.close()

    async def connection():
        _reader, writer = await asyncio.open_connection(*here)
        writer.write(b"made up")
        await writer.drain()
        writer.close()

    async def datagram():
        transport, _protocol = await asyncio.get_running_loop().create_datagram_endpoint(
            asyncio.DatagramProtocol, remote_addr=there)
        transport.sendto(b"made up")
        await asyncio.sleep(0.05)
        transport.close()

    def run_new_loop():
        coro = connection()
        try:
            asyncio.run(coro)
        finally:
            coro.close()

    def on_the_loop(make):
        def call():
            coro = make()
            try:
                return e.loop.run_until_complete(coro)
            finally:
                coro.close()
        return call

    def syslog():
        h = logging.handlers.SysLogHandler(address=there)
        try:
            h.emit(record())
        finally:
            h.close()

    def bound(make):
        return lambda: make().close()

    def browser():
        if not webbrowser.open(url):       # False: this system has no browser to open (the gate's Linux has none)
            raise NotImplementedError("no browser on this system")

    def unix(make):
        """Chain 906: a socket by a name on disk (Linux and macOS); the name is made up and nothing listens there."""
        def call():
            if sys.platform == "win32":
                raise NotImplementedError("not on Windows")
            return make()
        return call

    def unix_connects():
        s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        try:
            s.connect("/made/up/erw_private_socket")
        finally:
            s.close()

    return {
        "socket.create_connection": (lambda: socket.create_connection(here, timeout=1).close(), "tcp"),
        "a new socket connects": (new_socket_connects, "tcp"),
        "a socket made before the seal connects": (lambda: e.tcp_before.connect(here), "tcp"),
        "a socket made before the seal, connect_ex": (lambda: e.tcp_before.connect_ex(here), "tcp"),
        "urllib": (lambda: no_proxy.open(url, timeout=1), "tcp"),
        "urllib.request.urlopen": (lambda: urllib.request.urlopen(url, timeout=1), None),     # reads proxy settings
        "urllib.request.urlretrieve": (lambda: urllib.request.urlretrieve(url), None),
        "http.client": (lambda: http.client.HTTPConnection(HOST, e.port, timeout=1).request("GET", "/"), "tcp"),
        "ftplib": (lambda: ftplib.FTP().connect(HOST, e.port, timeout=1), "tcp"),
        "smtplib": (lambda: smtplib.SMTP(HOST, e.port, timeout=1), "tcp"),
        "poplib": (lambda: poplib.POP3(HOST, e.port, timeout=1), "tcp"),
        "imaplib": (lambda: imaplib.IMAP4(HOST, e.port, timeout=1), "tcp"),
        "xmlrpc.client": (lambda: xmlrpc.client.ServerProxy(f"http://{HOST}:{e.port}/").made_up(), "tcp"),
        "ssl.get_server_certificate": (lambda: ssl.get_server_certificate(here, timeout=1), "tcp"),
        "multiprocessing.connection.Client": (lambda: Client(here).close(), "tcp"),
        "asyncio on a loop made before the seal": (on_the_loop(connection), "tcp"),
        "asyncio.run": (run_new_loop, "tcp"),
        "logging.handlers.SocketHandler": (
            lambda: logging.handlers.SocketHandler(HOST, e.port).emit(record()), "tcp"),
        "logging.handlers.HTTPHandler": (
            lambda: logging.handlers.HTTPHandler(f"{HOST}:{e.port}", "/made_up").emit(record()), "tcp"),
        "logging.handlers.SMTPHandler": (
            lambda: logging.handlers.SMTPHandler((HOST, e.port), "a@made.up", ["b@made.up"], "made up",
                                                 timeout=1).emit(record()), "tcp"),
        "pandas.read_csv of an address": (lambda: pd.read_csv(url), None),                    # reads proxy settings
        "pandas.read_json of an address": (lambda: pd.read_json(url), None),
        "a datagram from a new socket": (new_socket_sends, "udp"),
        "a datagram from a socket made before the seal": (lambda: e.udp_before.sendto(b"made up", there), "udp"),
        "logging.handlers.DatagramHandler": (
            lambda: logging.handlers.DatagramHandler(HOST, e.uport).emit(record()), "udp"),
        "logging.handlers.SysLogHandler": (syslog, "udp"),
        "an asyncio datagram on a loop made before the seal": (on_the_loop(datagram), "udp"),
        "socket.getaddrinfo": (lambda: socket.getaddrinfo("localhost", 80), "returns"),
        "socket.gethostbyname": (lambda: socket.gethostbyname("localhost"), "returns"),
        "socket.gethostbyname_ex": (lambda: socket.gethostbyname_ex("localhost"), "returns"),
        "socket.gethostbyaddr": (lambda: socket.gethostbyaddr(HOST), "returns"),
        "socket.getnameinfo": (lambda: socket.getnameinfo((HOST, 80), 0), "returns"),
        "socket.getfqdn": (lambda: socket.getfqdn("localhost"), None),       # it catches a failed lookup itself
        "an asyncio lookup on a loop made before the seal": (
            on_the_loop(lambda: e.loop.getaddrinfo("localhost", 80)), "returns"),
        "socket.create_server": (bound(lambda: socket.create_server((HOST, 0))), "returns"),
        "a socket made before the seal binds": (lambda: e.tcp_before.bind((HOST, 0)), "returns"),
        "socketserver.TCPServer": (
            lambda: socketserver.TCPServer((HOST, 0), socketserver.BaseRequestHandler).server_close(), "returns"),
        "http.server.HTTPServer": (
            lambda: http.server.HTTPServer((HOST, 0), http.server.BaseHTTPRequestHandler).server_close(), "returns"),
        "multiprocessing.connection.Listener": (bound(lambda: Listener((HOST, 0))), "returns"),
        # never carried out with no seal: each would open a program
        "webbrowser.open": (browser, None),
        "os.startfile of an address": (lambda: os.startfile(url), None),
        # chain 906, tried inside a seal only: a socket by a name on disk, which the system log and the forkserver of
        # multiprocessing use on Linux, and a pair of sockets (each is a socket made, which the seal stops)
        "a unix socket connects": (unix(unix_connects), None),
        "logging.handlers.SysLogHandler to the system's log socket": (
            unix(lambda: logging.handlers.SysLogHandler(address="/dev/log").close()), None),
        "multiprocessing.connection.Client by a unix name": (
            unix(lambda: Client("/made/up/erw_private_socket", family="AF_UNIX").close()), None),
        "socket.socketpair": (lambda: [s.close() for s in socket.socketpair()], None),
    }


class _NoEar:
    """Only for the names: the calls are not made."""
    port = uport = 0
    loop = tcp_before = udp_before = None


NAMES = sorted(ways(_NoEar()))
CARRIED_OUT = [n for n in NAMES if ways(_NoEar())[n][1] is not None]
# as in test_private_seal_sweep.py: strict on Windows, where every line was seen to run; elsewhere a call that fails
# for a reason of its own is passed over, and what holds everywhere is that none gets through a seal
NOT_HERE = ((AttributeError, ImportError, ModuleNotFoundError, NotImplementedError) if sys.platform == "win32"
            else (Exception,))


def test_the_sweep_is_long_and_holds_the_two_things_that_were_found():
    assert len(NAMES) >= 44 and len(CARRIED_OUT) >= 32
    assert "asyncio on a loop made before the seal" in NAMES and "logging.handlers.SocketHandler" in NAMES
    assert "a unix socket connects" in NAMES and "socket.socketpair" in NAMES
    assert not issubclass(PrivateRunLeak, Exception) and issubclass(PrivateRunLeak, BaseException)


def test_what_the_seal_does_not_stop_on_the_network_is_said():
    """A connection opened before the seal and kept open can still carry bytes: the hook sees a socket made,
    connected, bound and sent to an address, not each later send on a connection already made. The method note says
    so, and this test fails if it stops saying so. (The command line opens a run in a process of its own, which holds
    no connection.)"""
    note = Path(__file__).resolve().parents[2] / "docs" / "methods" / "private_data.md"
    if not note.is_file():
        pytest.skip("the method note is not in this checkout")
    text = note.read_text(encoding="utf-8")
    assert "A connection opened before the seal and kept open could still carry bytes" in text


# a loop whose making a seal stopped half way (asyncio.run) is thrown away by Python later, with a complaint of its
# own about the half it never got; pytest would print that as a warning beside whichever test was running
@pytest.mark.filterwarnings("ignore::pytest.PytestUnraisableExceptionWarning")
@pytest.mark.parametrize("name", NAMES)
def test_inside_a_seal_this_way_of_reaching_another_machine_is_stopped(tmp_path, ear, name):
    call, _hears = ways(ear)[name]
    logging.raiseExceptions = False        # a handler that did swallow the stop would then say nothing: it must not
    not_here = None
    try:
        with sealed(tmp_path):
            try:
                call()
            except PrivateRunLeak:
                pass                       # stopped, and the stop reached the code that made the call
            except NOT_HERE as exc:
                not_here = exc
            else:
                pytest.fail(f"{name} returned inside a seal: it went through, or its stop was swallowed")
    finally:
        logging.raiseExceptions = True
    time.sleep(0.15)
    assert ear.heard == [], f"{name}: the listener heard {ear.heard} from inside a seal"
    assert list(tmp_path.iterdir()) == []
    if not_here is not None:
        pytest.skip(f"{name} is not on this Python or this system ({type(not_here).__name__})")


@pytest.mark.parametrize("name", CARRIED_OUT)
def test_with_no_seal_the_same_call_does_reach_the_listener(ear, name):
    """So each try of the sweep is real: the call the seal stops is one that reaches a listener when nothing stops
    it. The listener answers nothing, so a call that waits for an answer ends in an error of its own; what is held
    is that it was heard."""
    call, hears = ways(ear)[name]
    logging.raiseExceptions = False
    failed = None
    try:
        call()
    except Exception as exc:               # no answer from the listener, a closed connection, a timeout
        failed = exc
    finally:
        logging.raiseExceptions = True
    if hears == "returns":
        if failed is not None and isinstance(failed, NOT_HERE):
            pytest.skip(f"{name} is not on this Python or this system ({type(failed).__name__})")
        assert failed is None, f"{name} did not go through even with no seal: {failed!r}"
    else:
        assert ear.wait_for(hears), f"{name} reached no listener even with no seal ({failed!r}): not a real try"


def test_a_stop_is_not_an_error_that_a_careful_library_swallows(tmp_path, ear):
    """The thing found on 14 December 2026: a logging handler catches every Exception of its own socket and carries
    on. A stop of the seal must come through it and end the run."""
    log = logging.getLogger("erw_private_test_made_up_logger")
    log.propagate = False
    handler = logging.handlers.SocketHandler(HOST, ear.port)
    log.addHandler(handler)
    reached_the_end = []
    try:
        with pytest.raises(PrivateRunLeak, match="reach the network"):
            with sealed(tmp_path):
                log.error("made-up words")
                reached_the_end.append(True)                  # a run would write its answer here
        import contextlib

        with pytest.raises(PrivateRunLeak):
            with sealed(tmp_path):
                with contextlib.suppress(Exception):
                    socket.create_connection((HOST, ear.port), timeout=1)
                reached_the_end.append(True)
        with pytest.raises(PrivateRunLeak):
            with sealed(tmp_path):
                try:
                    open(tmp_path.parent / "outside_made_up.txt", "w")
                except Exception:
                    pass
                reached_the_end.append(True)
    finally:
        log.removeHandler(handler)
        handler.close()
    time.sleep(0.25)
    assert reached_the_end == [] and ear.heard == []
    assert not (tmp_path.parent / "outside_made_up.txt").exists()


def test_a_path_that_names_another_machine_is_read_from_its_text(monkeypatch):
    """Chain 906: on Windows a path of another machine is reached over the network when it is opened or listed, even
    to read it, and resolving it reaches it too. The seal reads such a path from its text alone. Seen on every system
    by setting the seal's own mark of Windows."""
    from pathlib import PureWindowsPath

    from erw.private import seal as seal_module

    another = [r"\\host\share\x.txt", "//host/share/x.txt", r"\\?\UNC\host\share\x.txt", r"\\.\UNC\host\share",
               r"\\?\GLOBALROOT\Device\Mup\host\share\x.txt", b"\\\\host\\share\\x.txt",
               PureWindowsPath(r"\\host\share\x.txt"), r"\\127.0.0.1\c$\x.txt"]
    this_one = [r"C:\Users\x.txt", r"\\?\C:\Users\x.txt", r"\\.\pipe\erw_made_up", r"\\?\Volume{0}\x.txt",
                r"relative\x.txt", "/usr/x.txt", "", 3, None, "rb"]
    monkeypatch.setattr(seal_module, "_WINDOWS", True)
    for arg in another:
        assert seal_module._names_another_machine(arg), arg
    for arg in this_one:
        assert not seal_module._names_another_machine(arg), arg
    monkeypatch.setattr(seal_module, "_WINDOWS", False)
    assert not any(seal_module._names_another_machine(arg) for arg in another)


@pytest.mark.skipif(sys.platform != "win32", reason="a path that names a machine is Windows'")
def test_inside_a_seal_no_path_of_another_machine_is_opened_listed_or_resolved(tmp_path, monkeypatch):
    """Chain 906: a read and a listing of \\\\127.0.0.1\\... went through a seal to this machine's own file sharing, and
    judging a write to one resolved it first. The host here is 127.0.0.1, so nothing leaves the machine even if the
    seal let it through. Each is now refused before the path is resolved; a file of the workspace named through
    Windows' own namespace (\\\\?\\C:\\...) is still read."""
    from erw.private import seal as seal_module

    resolved = []
    real = seal_module._real
    monkeypatch.setattr(seal_module, "_real", lambda path: resolved.append(os.fspath(path)) or real(path))
    (tmp_path / "made_up.txt").write_text("made up\n", encoding="utf-8")
    unc = r"\\127.0.0.1\erw_made_up_share"
    tries = {
        "open to read": lambda: open(unc + r"\x.txt", "rb"),
        "open to write": lambda: open(unc + r"\x.txt", "wb"),
        "open with forward slashes": lambda: open("//127.0.0.1/erw_made_up_share/x.txt", "rb"),
        "open by UNC namespace": lambda: open(r"\\?\UNC\127.0.0.1\erw_made_up_share\x.txt", "rb"),
        "os.listdir": lambda: os.listdir(unc),
        "os.scandir": lambda: list(os.scandir(unc)),
        "Path.read_text": lambda: Path(unc, "x.txt").read_text(),
        "pandas.read_csv": lambda: pd.read_csv(unc + r"\x.csv"),
    }
    with sealed(tmp_path) as root:
        for name, call in tries.items():
            resolved.clear()
            with pytest.raises(PrivateRunLeak, match="another machine"):
                call()
            assert resolved == [], f"{name}: the seal resolved {resolved} before refusing"
        with open("\\\\?\\" + str(Path(root) / "made_up.txt"), encoding="utf-8") as f:
            assert f.read() == "made up\n"
