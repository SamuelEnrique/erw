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
the Windows registry, to the system log or through a device's control call: each is a way out of the workspace that
is not a file.

On Python 3.12 and 3.13 the interpreter raises no audit event when a ctypes function is called (Python 3.14 does), so
there the seal gives every class of ctypes function a call that refuses while it is open (found on 14 December 2026
by the gate's run on Python 3.12 on Linux, after the laptop's runs on 3.14 had passed: see _CALLS_RAISE_AN_EVENT).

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
    # how multiprocessing starts a process on Linux and macOS by its spawn and forkserver methods, and its resource
    # tracker, without subprocess. Raised since Python 3.14; on 3.12 and 3.13 the call raises no event and is in
    # PAST_THE_HOOK (found on 14 December 2026 in CPython's Modules/_posixsubprocess.c, after the gate's ctypes find)
    "_posixsubprocess.fork_exec",
    # Python 3.14: another Python process of the machine made to run a script (found on 14 December 2026 comparing
    # the audit events of CPython 3.12 and 3.14: on this machine a child process wrote a file when asked this way)
    "sys.remote_exec",
})
# a call into a library past the interpreter: what it does there the hook cannot see, so it is not made at all.
# ctypes.call_function is raised on every call of a ctypes function since Python 3.14 only: see _CALLS_RAISE_AN_EVENT
FOREIGN_EVENTS = frozenset({"ctypes.dlopen", "ctypes.dlsym", "ctypes.dlsym/handle", "ctypes.call_function"})
# a write that is not a file's: the registry of Windows, the system log, and a device's control call (fcntl.ioctl:
# on Linux one can change a file's flags through a descriptor open only to read, or type into the terminal the run
# was started from, which the shell then runs; a private run makes none)
ELSEWHERE_EVENTS = frozenset({
    "winreg.CreateKey", "winreg.DeleteKey", "winreg.DeleteValue", "winreg.SetValue", "winreg.SaveKey",
    "winreg.LoadKey", "syslog.syslog", "syslog.openlog", "fcntl.ioctl",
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
#   _posixsubprocess.fork_exec starts a program (Linux and macOS): multiprocessing's spawn and forkserver methods and
#     its resource tracker call it without subprocess, and on Python 3.12 and 3.13 it raises no event.
#   _posixshmem.shm_open and shm_unlink (Linux and macOS) make and remove a block of shared memory by its name, as
#     multiprocessing.shared_memory does. On Linux the block is a file under /dev/shm that any program of the machine
#     with the right can read, and it stays after the run ends until it is removed or the machine restarts: a write
#     outside the workspace that no event of the hook names (found on 14 December 2026 sweeping the gate's find's
#     relatives; the method note had said that memory shared by name makes no file, which on Linux is not so).
PAST_THE_HOOK = (
    ("_overlapped", ("ConnectPipe", "WSAConnect", "BindLocal")),
    ("dbm", ("open",)), ("dbm.gnu", ("open",)), ("dbm.ndbm", ("open",)), ("_gdbm", ("open",)), ("_dbm", ("open",)),
    ("os", ("mkfifo", "mknod")), ("posix", ("mkfifo", "mknod")),
    ("readline", ("write_history_file", "append_history_file")),
    ("_posixsubprocess", ("fork_exec",)),
    ("_posixshmem", ("shm_open", "shm_unlink")),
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
# Of the events above, those whose arguments also carry a folder held open (dir_fd, on Linux and macOS) that a relative
# path is relative to: {event: {position of a path: position of its dir_fd}}; -1 or None is the current folder. Found
# on 14 December 2026 reading CPython's Modules/posixmodule.c: the seal judged every relative path from the current
# folder, so with the current folder in the workspace a name given with a folder held open outside went through.
DIR_FD = {"os.mkdir": {0: 2}, "os.rmdir": {0: 1}, "os.remove": {0: 1}, "os.rename": {0: 2, 1: 3},
          "os.link": {0: 2, 1: 3}, "os.symlink": {1: 2}, "os.chmod": {0: 2}, "os.chown": {0: 3}, "os.utime": {0: 3},
          "shutil.rmtree": {0: 1}}
# os.open's own event (open, with no mode) does not carry its dir_fd: on a system that has one, a relative path given
# to os.open for writing is refused inside a seal, since the hook cannot know what it is relative to. The built-in
# open has no dir_fd, and its relative paths are judged from the current folder as before.
_HAS_DIR_FD = os.open in os.supports_dir_fd
# The events that change a file's mode, owner, times, size or attributes and may name it by a descriptor (os.chmod of
# a descriptor is fchmod). A file held open only to read can be changed this way, so here a descriptor is judged by
# where its file is, and refused where this system cannot say (found on 14 December 2026 with the dir_fd above).
BY_DESCRIPTOR = frozenset({"os.chmod", "os.chown", "os.utime", "os.truncate", "os.setxattr", "os.removexattr"})
# Windows: a path that names another machine (\\host\share\..., //host/share/..., \\?\UNC\host\..., or one reached
# through the device namespace's GLOBALROOT) is reached over the network when it is opened or listed, even only to
# read it, and its name goes to that machine. Inside a seal such a path in any of these events, or in open,
# _winapi.CreateFile and PATH_EVENTS, is refused before anything is done with it, before it is resolved. Found on 14
# December 2026: a read and a listing of \\127.0.0.1\... went through a seal to this machine's own file sharing, and
# judging a write to one resolved it, over the network, before refusing it. Not seen: a stat of one (os.stat,
# os.path.exists) raises no event; and a folder of another machine already mounted (a mapped drive, a network mount
# on Linux or macOS) is a folder of this machine to every call.
READS_A_PATH = frozenset({"os.listdir", "os.scandir", "os.chdir", "os.add_dll_directory", "os.listxattr",
                          "os.getxattr", "glob.glob", "glob.glob/2", "pathlib.Path.glob", "pathlib.Path.rglob",
                          "io.open_code"})
_WINDOWS = sys.platform == "win32"
_GENERIC_WRITE = 0x40000000 | 0x10000000   # GENERIC_WRITE, GENERIC_ALL: _winapi.CreateFile's desired access
_WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_TRUNC

# A call of a ctypes function. Python 3.14 raises ctypes.call_function on every such call (in _ctypes_callproc).
# Python 3.12 and 3.13 raise it only from _ctypes.call_function, a function kept for debugging, and not when a
# function is called: there a function found before a seal was called inside it, on Linux and on Windows alike (found
# on 14 December 2026 by the gate's run on Python 3.12; CPython's Modules/_ctypes/callproc.c, branches 3.12 to 3.14).
# Where calls raise no event, while a seal is open every class of ctypes function in the process (each a subclass of
# _ctypes.CFuncPtr; that base itself makes none) gets a __call__ that refuses, and the names ctypes._CFuncPtr and
# _ctypes.CFuncPtr name a subclass whose call refuses while a seal is open, so that a class made inside the seal by
# ctypes (CFUNCTYPE, WINFUNCTYPE, PYFUNCTYPE, a library's own class) or written there on either name refuses too.
# Not stopped: a class written inside a seal on a reference to _ctypes.CFuncPtr taken before it, applied to an address
# taken before it; code written to get around the seal, as a C extension is. On every Python, loading ctypes for the
# first time inside a seal is refused (its import event): a private run calls none.
_CALLS_RAISE_AN_EVENT = sys.version_info >= (3, 14)
_ABSENT = object()   # what a class held as its own __call__ when it held none
_ctypes_held = {"real": None, "call": None, "shut": None}

_state = {"root": None, "installed": False}
_busy = threading.local()   # set while this thread resolves a path: those calls raise audit events of their own


def _real(path) -> str:
    return os.path.normcase(os.path.realpath(os.fspath(path)))


def _under(text: str, root: str) -> bool:
    real = _real(text)
    return real == root or real.startswith(root + os.sep)


def _descriptor_path(fd: int) -> Optional[str]:
    """Where the file or folder a descriptor holds open is, or None where this system cannot say: Linux reads
    /proc/self/fd, macOS asks fcntl for F_GETPATH, and elsewhere (Windows) there is no answer."""
    if sys.platform.startswith("linux"):
        try:
            target = os.readlink(f"/proc/self/fd/{fd}")
        except OSError:
            return None
        # a pipe or a socket reads as "pipe:[...]" or "socket:[...]"; a file removed since as "... (deleted)"
        return target if target.startswith("/") and not target.endswith(" (deleted)") else None
    if sys.platform == "darwin":
        try:
            import fcntl
            raw = fcntl.fcntl(fd, fcntl.F_GETPATH, bytes(1024))
        except (ImportError, AttributeError, OSError):
            return None
        text = os.fsdecode(raw.split(b"\0", 1)[0])
        return text or None
    return None


def _inside(path, root: str, dir_fd=None, *, by_descriptor: bool = False, folder_unseen: bool = False) -> bool:
    """Whether a path the hook was handed lies in the workspace.

    A descriptor (a number) opened again as a file (open(fd)) is a file already open, which the hook saw when it was
    opened. A descriptor whose file's mode, owner, times, size or attributes are changed (by_descriptor) is judged by
    where its file is, and refused where this system cannot say. A relative path given with a folder held open
    (dir_fd) is judged in that folder, and refused where this system cannot say where it is; folder_unseen: the event
    does not carry the dir_fd its call may have had (os.open), so on a system with dir_fd a relative path is refused."""
    if isinstance(path, bool):
        return False
    if isinstance(path, int):
        if not by_descriptor:
            return True
        where = _descriptor_path(path)
        return where is not None and _under(where, root)
    if isinstance(path, bytes):
        path = os.fsdecode(path)
    if not isinstance(path, (str, os.PathLike)):
        return False
    text = os.fspath(path)
    if isinstance(text, bytes):
        text = os.fsdecode(text)
    if text in (os.devnull, ":memory:", ""):
        return text != ""
    if not os.path.isabs(text):
        if isinstance(dir_fd, int) and not isinstance(dir_fd, bool) and dir_fd >= 0:
            folder = _descriptor_path(dir_fd)
            if folder is None:
                return False
            text = os.path.join(folder, text)
        elif folder_unseen and _HAS_DIR_FD:
            return False
    return _under(text, root)


def _names_another_machine(arg) -> bool:
    """Whether an argument is a path that names another machine, on Windows (READS_A_PATH), read from its text alone:
    nothing is resolved, since resolving such a path reaches it."""
    if not _WINDOWS:
        return False
    if isinstance(arg, os.PathLike):
        arg = os.fspath(arg)
    if isinstance(arg, bytes):
        arg = os.fsdecode(arg)
    if not isinstance(arg, str):
        return False
    text = arg.replace("/", "\\")
    if not text.startswith("\\\\"):
        return False
    if text[2:4] in ("?\\", ".\\"):     # Windows' own namespaces: a drive, a volume or a device of this machine,
        rest = text[4:].upper()        # unless the name goes on to another machine or to a device that can reach one
        return rest.startswith("UNC\\") or rest.startswith("GLOBALROOT\\")
    return True


def _writes(mode, flags) -> bool:
    if isinstance(mode, str):
        return any(c in mode for c in "wax+")
    return isinstance(flags, int) and bool(flags & _WRITE_FLAGS)


def _hook(event: str, args) -> None:
    root = _state["root"]
    if root is None or getattr(_busy, "on", False):
        return
    if event in NETWORK_EVENTS:
        raise PrivateRunLeak(f"a private run is open and the process tried to reach the network ({event}). "
                             "Nothing was sent: the call was stopped first.")
    if event in PROCESS_EVENTS:
        raise PrivateRunLeak(f"a private run is open and the process tried to start another program ({event}). "
                             "It was stopped first.")
    if event in FOREIGN_EVENTS:
        raise PrivateRunLeak(f"a private run is open and the process tried to call a library outside the interpreter "
                             f"({event}). It was stopped first: a private run calls none.")
    if event in ELSEWHERE_EVENTS:
        raise PrivateRunLeak(f"a private run is open and the process tried to write outside its workspace ({event}). "
                             "Nothing was written: the call was stopped first.")
    if event in DATABASE_EVENTS:
        raise PrivateRunLeak(f"a private run is open and the process tried to open a database ({event}). It was "
                             "stopped first: a database writes where its own statements say, and a private run "
                             "opens none.")
    if event == "import" and args and args[0] == "_ctypes":   # ctypes loaded for the first time inside a seal
        raise PrivateRunLeak("a private run is open and the process tried to load ctypes, to call a library outside "
                             "the interpreter. It was stopped first: a private run calls none.")
    if _WINDOWS and (event in ("open", "_winapi.CreateFile") or event in PATH_EVENTS or event in READS_A_PATH) \
            and any(_names_another_machine(a) for a in tuple(args)):
        raise PrivateRunLeak(f"a private run is open and the process named a path of another machine ({event}): on "
                             "Windows such a path is reached over the network, even to read it. Nothing was sent: the "
                             "call was stopped first.")
    folder_unseen = by_descriptor = False
    if event == "open":
        path, mode, flags = (tuple(args) + (None, None, None))[:3]
        if not _writes(mode, flags):
            return
        paths = ((path, None),)
        folder_unseen = mode is None   # os.open's event: its dir_fd, if it had one, is not among the arguments
    elif event == "_winapi.CreateFile":   # a file or a pipe opened past open(): (name, desired access, ...)
        path, access = (tuple(args) + (None, None))[:2]
        if not (isinstance(access, int) and access & _GENERIC_WRITE):
            return
        paths = ((path, None),)
    elif event in PATH_EVENTS:
        folders = DIR_FD.get(event, {})
        paths = tuple((args[i], args[folders[i]] if i in folders and folders[i] < len(args) else None)
                      for i in PATH_EVENTS[event] if i < len(args))
        by_descriptor = event in BY_DESCRIPTOR
    else:
        return
    _busy.on = True
    try:
        outside = [p for p, folder in paths
                   if not _inside(p, root, folder, by_descriptor=by_descriptor, folder_unseen=folder_unseen)]
    finally:
        _busy.on = False
    if outside:
        raise PrivateRunLeak(f"a private run is open and the process tried to write outside its workspace ({event}). "
                             "Nothing was written: the call was stopped first. The workspace is the only folder a "
                             "private run writes to.")


def _refusal(module: str, name: str):
    def refuse(*_args, **_kwargs):
        raise PrivateRunLeak(f"a private run is open and the process tried a call that raises no audit event for "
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


def _refuse_a_foreign_call():
    raise PrivateRunLeak("a private run is open and the process tried to call a library outside the interpreter "
                         "(a ctypes function called). It was stopped first: a private run calls none.")


def _foreign_call(self, *args, **kwargs):
    """The __call__ of a class of ctypes function where the interpreter raises no event for the call: a refusal while
    a seal is open, and otherwise the function's own call."""
    if _state["root"] is not None:
        _refuse_a_foreign_call()
    return _ctypes_held["call"](self, *args, **kwargs)


def _shut_foreign_calls(held: list) -> None:
    """Where a call of a ctypes function raises no audit event (_CALLS_RAISE_AN_EVENT), give every class of one a
    __call__ that refuses while a seal is open, and let ctypes._CFuncPtr and _ctypes.CFuncPtr name a class that
    refuses too. Appends (object, name, what it held) to held, _ABSENT for a class that held no __call__ of its own.
    Where ctypes is not loaded there is nothing to shut: loading it inside a seal is refused by its import event."""
    module = sys.modules.get("_ctypes")
    if _CALLS_RAISE_AN_EVENT or module is None:
        return
    real = _ctypes_held["real"] or module.CFuncPtr
    if _ctypes_held["real"] is None:
        _ctypes_held["real"], _ctypes_held["call"] = real, real.__dict__["__call__"]
    if _ctypes_held["shut"] is None:
        # its own _flags_, as ctypes asks of every class of function; a class made from it names its own
        _ctypes_held["shut"] = type(real)("SealedCFuncPtr", (real,), {
            "_flags_": getattr(module, "FUNCFLAG_CDECL", 1), "__call__": _foreign_call, "__module__": __name__,
            "__doc__": "What ctypes._CFuncPtr names while a private run is open: a call refuses while a seal is."})
    stack, seen = [real], set()
    while stack:
        for cls in stack.pop().__subclasses__():
            if cls in seen:
                continue
            seen.add(cls)
            stack.append(cls)
            held.append((cls, "__call__", cls.__dict__.get("__call__", _ABSENT)))
            setattr(cls, "__call__", _foreign_call)
    for owner in (module, sys.modules.get("ctypes")):
        attribute = "CFuncPtr" if owner is module else "_CFuncPtr"
        if owner is not None and getattr(owner, attribute, None) is real:
            held.append((owner, attribute, real))
            setattr(owner, attribute, _ctypes_held["shut"])


def _shut_past_the_hook(held: list) -> None:
    """Replace every name of PAST_THE_HOOK that this system has by a refusal, and shut ctypes' calls where they raise
    no event. Appends (module or class, name, what it held) to held as it goes, so that what was replaced is put back
    even when a later replacement fails."""
    import importlib

    _shut_foreign_calls(held)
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


def _put_back(held: list) -> None:
    for owner, name, value in reversed(held):
        if value is _ABSENT:
            delattr(owner, name)
        else:
            setattr(owner, name, value)
    held.clear()


def is_sealed() -> Optional[str]:
    """The workspace folder of the open seal, or None."""
    return _state["root"]


@contextmanager
def sealed(root):
    """Seal this process to one folder until the block ends: no network, no other program, no write outside it."""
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
    held = []
    try:
        _shut_past_the_hook(held)
        _state["root"] = real
        yield real
    finally:
        _state["root"] = None
        _put_back(held)
        sys.dont_write_bytecode = bytecode
