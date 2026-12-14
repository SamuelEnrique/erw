"""Shared by the tests of erw.private (chain 915): the fixtures' folder, a workspace filled from them, and the
test's own watch on sockets and on writes, which shares nothing with the package's seal.

Every file under package/tests/fixtures/private is a FIXTURE: invented numbers, named as fixtures, not data. No
figure of theirs is quoted anywhere as a real figure (test_private_run.py holds the documents to that).
"""

import os
import socket
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIX = Path(__file__).resolve().parent / "fixtures" / "private"
PUBLIC_TABLES = ("eia_retail_electricity_prices", "ercot_peak_premium_monthly")


def filled(tmp_path, state="TX", label="home"):
    """A workspace under the test's temporary folder with the fixture bills, meter and terms typed and the two
    fixture public tables placed from their files (no connection)."""
    from erw.private import Workspace, add, pull

    ws = Workspace.create(tmp_path / "ws")
    add(ws, FIX / "fixture_bills.csv", label=label, kind="bills", state=state)
    add(ws, FIX / "fixture_meter.csv", label=label, kind="meter", tz="America/Chicago", state=state)
    add(ws, FIX / "fixture_terms.csv", label=label, kind="terms")
    for t in PUBLIC_TABLES:
        pull(ws, t, from_file=FIX / f"fixture_public_{t}.csv")
    return ws


def every_text(folder) -> str:
    """Every file under a folder, read as text, joined: to search a workspace for a string that must not be in it."""
    out = []
    for p in sorted(Path(folder).rglob("*")):
        if p.is_file():
            out.append(p.name + "\n" + p.read_text(encoding="utf-8", errors="replace"))
    return "\n".join(out)


class Leak(AssertionError):
    pass


class Watch:
    """The test's own watch, apart from the package's seal: while it is on, a socket or a name lookup fails the test
    at once, and every file opened for writing and every folder made is written down. One audit hook serves every
    Watch of the process (a hook cannot be taken out again)."""

    _hooked = False
    _current = None

    def __init__(self, monkeypatch):
        self.sockets, self.writes, self.reads = [], [], []
        self.on = False
        watch = self

        class Refused(socket.socket):
            def __init__(self, *a, **k):
                watch.sockets.append(("socket", a))
                raise Leak("a socket was opened")

        def refuse(name):
            def f(*a, **k):
                watch.sockets.append((name, a))
                raise Leak(f"{name} was called")
            return f

        monkeypatch.setattr(socket, "socket", Refused)
        for name in ("create_connection", "getaddrinfo", "gethostbyname", "socketpair", "fromfd"):
            if hasattr(socket, name):
                monkeypatch.setattr(socket, name, refuse(name))
        if not Watch._hooked:
            sys.addaudithook(Watch._hook)
            Watch._hooked = True

    @staticmethod
    def _hook(event, args):
        w = Watch._current
        if w is None or not w.on:
            return
        if event == "open":
            path, mode, flags = (tuple(args) + (None, None, None))[:3]
            if isinstance(path, int):
                return
            writing = any(c in mode for c in "wax+") if isinstance(mode, str) else bool(
                isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_TRUNC))
            (w.writes if writing else w.reads).append(os.fsdecode(path) if isinstance(path, bytes) else str(path))
        elif event in ("os.mkdir", "os.rename", "os.remove", "shutil.copyfile", "shutil.move"):
            w.writes += [str(a) for a in args[:2] if isinstance(a, (str, bytes, os.PathLike))]
        elif event in ("socket.connect", "socket.getaddrinfo", "socket.sendto", "socket.bind", "subprocess.Popen",
                       "os.system"):
            w.sockets.append((event, args))

    def __enter__(self):
        Watch._current, self.on = self, True
        return self

    def __exit__(self, *exc):
        self.on = False
        Watch._current = None
        return False

    def outside(self, root):
        root = os.path.normcase(os.path.realpath(str(root)))
        out = []
        for p in self.writes:
            real = os.path.normcase(os.path.realpath(p))
            if not (real == root or real.startswith(root + os.sep)) and p != os.devnull:
                out.append(p)
        return out

    def under(self, folder):
        folder = os.path.normcase(os.path.realpath(str(folder)))
        return [p for p in self.reads + self.writes
                if os.path.normcase(os.path.realpath(p)).startswith(folder + os.sep)
                or os.path.normcase(os.path.realpath(p)) == folder]
