"""The seal of a private run (chain 915, session 24003).

While a private run is open, this process may not reach the network, start another program, or write a file outside
the private workspace. Each of those raises PrivateRunLeak before it happens, and the run stops.

    from erw.private import sealed
    with sealed(workspace_folder):
        ...            # read the reader's own rows, compute, write the answer inside the workspace

How it is done: one Python audit hook (sys.addaudithook), added the first time a seal is opened. The interpreter calls
it before a socket connects, binds or sends, before a host name is looked up, before a program is started, and before
a file is opened, made, renamed or removed. The hook does nothing unless a seal is open. Python does not let a hook be
taken out again, so it stays for the life of the process, idle.

While a seal is open Python also writes no bytecode files, since those would land beside the modules, outside the
workspace.

While a seal is open a call into a library through ctypes is stopped too (a run makes none), and so is a write to
the Windows registry or to the system log: each is a way out of the workspace that is not a file.

What the seal is not: a sandbox. It stops what Python code does through the interpreter (this package, pandas, the
standard library, ctypes). Code written to get around it (a C extension that calls the operating system itself) is
not stopped. The run's own code is short and is read in docs/methods/private_data.md; a reader who wants a wall the
code cannot touch runs it with the network switched off, and the answer is the same.

Standard library only.
"""

from __future__ import annotations

import os
import sys
import threading
from contextlib import contextmanager
from typing import Optional

__all__ = ["PrivateRunLeak", "sealed", "is_sealed"]


class PrivateRunLeak(BaseException):
    """A private run tried to reach the network, start a program, or write outside its workspace. Nothing was sent
    or written: the call was stopped first.

    Not an Exception, on purpose: a library that catches Exception around its own work and carries on (a logging
    handler does, around the socket it writes to) would otherwise hide the stop, and the run would go on to write an
    answer as if nothing had been tried. Seen on 14 December 2026 with logging.handlers.SocketHandler: nothing was
    sent, and the call returned. Catch it by its name."""


# the events of the interpreter that reach, or could reach, another machine
NETWORK_EVENTS = frozenset({
    # making a socket at all: on Windows an asyncio loop that existed before the seal connects a new socket to an
    # address through the _overlapped module, which raises no socket.connect (found on 14 December 2026 with a
    # listener on this machine: the bytes arrived). A private run makes no socket, so the making is what is stopped
    "socket.__new__",
    "socket.connect", "socket.bind", "socket.sendto", "socket.sendmsg", "socket.getaddrinfo", "socket.gethostbyname",
    "socket.gethostbyaddr", "socket.getnameinfo", "socket.sethostname",
    "urllib.Request", "http.client.connect", "http.client.send", "ftplib.connect", "ftplib.sendcmd",
    "smtplib.connect", "smtplib.send", "imaplib.open", "imaplib.send", "poplib.connect", "poplib.putline",
    "nntplib.connect", "nntplib.putline", "telnetlib.Telnet.open", "telnetlib.Telnet.write", "webbrowser.open",
    "_winapi.CreateNamedPipe",   # a named pipe of Windows can be reached from another machine
    "winreg.ConnectRegistry",    # another machine's registry
})
# the events that start another program, which the hook could not follow
PROCESS_EVENTS = frozenset({
    "subprocess.Popen", "os.system", "os.exec", "os.posix_spawn", "os.spawn", "os.startfile", "os.startfile/2",
    "os.fork", "os.forkpty", "pty.spawn",
    "_winapi.CreateProcess",  # how multiprocessing starts a process on Windows, without subprocess
})
# a call into a library past the interpreter: what it does there the hook cannot see, so it is not made at all
FOREIGN_EVENTS = frozenset({"ctypes.dlopen", "ctypes.dlsym", "ctypes.dlsym/handle", "ctypes.call_function"})
# a write that is not a file's: the registry of Windows, the system log
ELSEWHERE_EVENTS = frozenset({
    "winreg.CreateKey", "winreg.DeleteKey", "winreg.DeleteValue", "winreg.SetValue", "winreg.SaveKey",
    "winreg.LoadKey", "syslog.syslog", "syslog.openlog",
})
# the events that change the disk, with the positions of the paths each one names
# a database writes where its own statements say (ATTACH DATABASE, VACUUM INTO, a backup), which the hook cannot
# read: inside a seal none is opened, wherever its file is. A private run opens none
DATABASE_EVENTS = frozenset({"sqlite3.connect", "sqlite3.connect/handle", "sqlite3.enable_load_extension",
                             "sqlite3.load_extension"})
# Calls that raise no audit event for the hook to read. While a seal is open each of these names is replaced, in its
# module, by a refusal, and put back when the seal closes. A module that is not on this system is passed over.
#   _overlapped (Windows; asyncio's proactor loop is built on it) connects a pipe by its name, which can be another
#     machine's, and connects, binds and sends on a socket by its handle. Seen on 14 December 2026 with a second
#     hook: ConnectPipe raised no event.
#   dbm and its C modules make a database file where they are told; a private run opens no database.
#   os.mkfifo and os.mknod make a node on disk; readline writes its history to a path.
PAST_THE_HOOK = (
    ("_overlapped", ("ConnectPipe", "WSAConnect", "BindLocal")),
    ("dbm", ("open",)), ("dbm.gnu", ("open",)), ("dbm.ndbm", ("open",)), ("_gdbm", ("open",)), ("_dbm", ("open",)),
    ("os", ("mkfifo", "mknod")), ("posix", ("mkfifo", "mknod")),
    ("readline", ("write_history_file", "append_history_file")),
)
# _overlapped.Overlapped is the object of one Windows operation that ends later. While a seal is open it may read
# and be asked how it ended, and nothing else: its other operations connect a socket made before the seal to an
# address (ConnectEx), send a datagram to one (WSASendTo), write, send a file or accept a caller, with no audit event.
# It is not refused whole, as it was for an hour on 14 December 2026: an asyncio loop on Windows wakes itself by such
# a read, and without it a loop run inside a seal waited for ever once a thread handed it a result.
OVERLAPPED_MAY = frozenset({"WSARecv", "WSARecvInto", "ReadFile", "ReadFileInto", "getresult", "cancel", "address",
                            "pending", "error", "event"})
# replaced only where the process has already loaded it: loading readline changes how a terminal behaves, and a seal
# does not do that to a process that had not asked for it. A private run loads none
ONLY_IF_LOADED = frozenset({"readline"})

PATH_EVENTS = {
    "os.mkdir": (0,), "os.rmdir": (0,), "os.remove": (0,), "os.rename": (0, 1), "os.link": (0, 1),
    "os.symlink": (1,), "os.truncate": (0,), "os.chmod": (0,), "os.chown": (0,), "os.utime": (0,),
    "shutil.copyfile": (1,), "shutil.copymode": (1,), "shutil.copystat": (1,), "shutil.copytree": (1,),
    "shutil.move": (0, 1), "shutil.rmtree": (0,), "shutil.make_archive": (0,), "shutil.unpack_archive": (1,),
    "tempfile.mkstemp": (0,), "tempfile.mkdtemp": (0,),
    "os.setxattr": (0,), "os.removexattr": (0,), "os.chflags": (0,), "_winapi.CreateJunction": (1,),
    # how shutil.copy2 and pathlib's Path.copy copy a file on Windows since Python 3.12, past shutil.copyfile and
    # past open(): found on 14 December 2026, when both copied a file out of a sealed workspace
    "_winapi.CopyFile2": (1,),
}
_GENERIC_WRITE = 0x40000000 | 0x10000000   # GENERIC_WRITE, GENERIC_ALL: _winapi.CreateFile's desired access
_WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_TRUNC

_state = {"root": None, "installed": False, "stops": []}
_busy = threading.local()   # set while this thread resolves a path: those calls raise audit events of their own


def _stopped(message: str) -> PrivateRunLeak:
    """Write a stop down and hand back its error to raise. A stop that never reaches the run (caught on the way,
    or raised on another thread) is found in this list when the seal closes."""
    _state["stops"].append(message)
    return PrivateRunLeak(message)


def stops() -> tuple:
    """Every call stopped while the open seal (or, with none open, the last one) was open, in order."""
    return tuple(_state["stops"])


def _real(path) -> str:
    return os.path.normcase(os.path.realpath(os.fspath(path)))


def _inside(path, root: str) -> bool:
    """Whether a path the hook was handed lies in the workspace. A file descriptor (a number) is a file already
    open, which the hook saw when it was opened."""
    if isinstance(path, int):
        return True
    if isinstance(path, bytes):
        path = os.fsdecode(path)
    if not isinstance(path, (str, os.PathLike)):
        return False
    text = os.fspath(path)
    if text in (os.devnull, ":memory:", ""):
        return text != ""
    real = _real(text)
    return real == root or real.startswith(root + os.sep)


def _writes(mode, flags) -> bool:
    if isinstance(mode, str):
        return any(c in mode for c in "wax+")
    return isinstance(flags, int) and bool(flags & _WRITE_FLAGS)


def _hook(event: str, args) -> None:
    root = _state["root"]
    if root is None or getattr(_busy, "on", False):
        return
    if event in NETWORK_EVENTS:
        raise _stopped(f"a private run is open and the process tried to reach the network ({event}). "
                             "Nothing was sent: the call was stopped first.")
    if event in PROCESS_EVENTS:
        raise _stopped(f"a private run is open and the process tried to start another program ({event}). "
                             "It was stopped first.")
    if event in FOREIGN_EVENTS:
        raise _stopped(f"a private run is open and the process tried to call a library outside the interpreter "
                             f"({event}). It was stopped first: a private run calls none.")
    if event in ELSEWHERE_EVENTS:
        raise _stopped(f"a private run is open and the process tried to write outside its workspace ({event}). "
                             "Nothing was written: the call was stopped first.")
    if event in DATABASE_EVENTS:
        raise _stopped(f"a private run is open and the process tried to open a database ({event}). It was "
                             "stopped first: a database writes where its own statements say, and a private run "
                             "opens none.")
    if event == "open":
        path, mode, flags = (tuple(args) + (None, None, None))[:3]
        if not _writes(mode, flags):
            return
        paths = (path,)
    elif event == "_winapi.CreateFile":   # a file or a pipe opened past open(): (name, desired access, ...)
        path, access = (tuple(args) + (None, None))[:2]
        if not (isinstance(access, int) and access & _GENERIC_WRITE):
            return
        paths = (path,)
    elif event in PATH_EVENTS:
        positions = PATH_EVENTS[event]
        paths = tuple(args[i] for i in positions if i < len(args))
    else:
        return
    _busy.on = True
    try:
        outside = [p for p in paths if not _inside(p, root)]
    finally:
        _busy.on = False
    if outside:
        raise _stopped(f"a private run is open and the process tried to write outside its workspace ({event}). "
                             "Nothing was written: the call was stopped first. The workspace is the only folder a "
                             "private run writes to.")


def _refusal(module: str, name: str):
    def refuse(*_args, **_kwargs):
        raise _stopped(f"a private run is open and the process tried a call that raises no audit event for "
                             f"the seal to read ({module}.{name}). It was stopped first: a private run makes none.")
    return refuse


def _reading_overlapped(real):
    """What _overlapped.Overlapped is while a seal is open: the same object, reached through a door that lets the
    names of OVERLAPPED_MAY through and refuses every other while a seal is open."""

    class Overlapped:
        __slots__ = ("_held",)

        def __init__(self, *args, **kwargs):
            object.__setattr__(self, "_held", real(*args, **kwargs))

        def __getattr__(self, name):
            if name not in OVERLAPPED_MAY and _state["root"] is not None:
                _refusal("_overlapped", f"Overlapped.{name}")()
            return getattr(self._held, name)

    return Overlapped


def _shut_past_the_hook():
    """Replace every name of PAST_THE_HOOK that this system has by a refusal. Returns [(module, name, what it
    held)], to be put back."""
    import importlib

    held = []
    for module_name, names in PAST_THE_HOOK:
        module = sys.modules.get(module_name)
        if module is None:
            if module_name in ONLY_IF_LOADED:
                continue
            try:
                module = importlib.import_module(module_name)
            except Exception:  # not on this system, or it cannot be loaded here: nothing of it can be called
                continue
        for name in names:
            if hasattr(module, name):
                held.append((module, name, getattr(module, name)))
                setattr(module, name, _refusal(module_name, name))
    overlapped = sys.modules.get("_overlapped")
    if overlapped is None and sys.platform == "win32":
        try:
            overlapped = importlib.import_module("_overlapped")
        except Exception:  # a build of Python without it: nothing of it can be called
            overlapped = None
    if overlapped is not None and hasattr(overlapped, "Overlapped"):
        held.append((overlapped, "Overlapped", overlapped.Overlapped))
        overlapped.Overlapped = _reading_overlapped(overlapped.Overlapped)
    return held


def is_sealed() -> Optional[str]:
    """The workspace folder of the open seal, or None."""
    return _state["root"]


@contextmanager
def sealed(root, strict: bool = True):
    """Seal this process to one folder until the block ends: no network, no other program, no write outside it.

    strict (as a run opens it): when the block ends with no error although a call was stopped while it was open,
    the seal raises PrivateRunLeak then. So a run that ends with an answer made no call the seal stopped: a stop
    caught on the way (by a bare except, by a library that carries on) or raised on another thread still ends the
    run in a failure. With strict=False the stops are only written down (stops())."""
    real = _real(root)
    if not os.path.isdir(real):
        raise PrivateRunLeak(f"no such folder to seal a private run to: {root}")
    if _state["root"] is not None:
        raise PrivateRunLeak("a private run is already open in this process")
    if not _state["installed"]:
        sys.addaudithook(_hook)
        _state["installed"] = True
    bytecode = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    held = _shut_past_the_hook()
    seen = _state["stops"] = []
    _state["root"] = real
    try:
        yield real
    finally:
        _state["root"] = None
        for module, name, value in reversed(held):
            setattr(module, name, value)
        sys.dont_write_bytecode = bytecode
    if strict and seen:
        raise PrivateRunLeak(
            f"a private run came to its end, and {len(seen)} call{'s' if len(seen) != 1 else ''} made while it was "
            "open had been stopped without the stop reaching the run: it was caught on the way, or it was made on "
            "another thread, or by other code of the same process. Nothing was sent or written by a stopped call. "
            f"The run is not kept. The first: {seen[0]}")
