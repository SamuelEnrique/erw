"""Chain 915 (session 24003), part C: the proof that nothing leaves during a private run (erw/private/seal.py).

Two walls, each tested apart from the other:

1. The package's seal. While a private run is open, a connection, a name lookup, another program or a write outside
   the workspace raises PrivateRunLeak before it happens. The tests try each one inside a seal and see it stopped,
   see the same calls go through once the seal is closed (so the tries are real), and make a run that leaks on
   purpose fail.
2. The test's own watch (private_helpers.Watch), which shares no code with the seal: socket.socket and its
   neighbours replaced by functions that fail the test, and an audit hook of its own that writes down every file
   opened for writing. The whole path (typing three files, placing two public tables, both runs, both replication
   files) is walked under it: no socket, and no write outside the workspace.

And the step that does use the network, pull, is held apart: it never opens the private folder, it refuses a table
that is not public, and it refuses to run inside a seal. It is tested with the package's reader replaced, so these
tests open no connection either.

Every file read is a FIXTURE under package/tests/fixtures/private: invented numbers, not data.

    python -m pytest package/tests/test_private_seal.py -v
"""

import ast
import multiprocessing
import os
import runpy
import shutil
import socket
import subprocess
import sys
import urllib.request
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from private_helpers import FIX, PUBLIC_TABLES, Leak, Watch, every_text, filled  # noqa: E402

import erw  # noqa: E402
import erw.private.public  # noqa: E402, F401  (imported before any watch, so no bytecode is written under one)
import erw.private.run as run_module  # noqa: E402
from erw.private import (PrivateRunLeak, PrivateWorkspaceRefused, Workspace, add, is_sealed, pull, run_battery,  # noqa: E402
                         run_bills, sealed)

PACKAGE = Path(erw.__file__).resolve().parent / "private"
STDLIB_ONLY = {"csv", "json", "os", "sys", "datetime"}


# ------------------------------------------------------------------------------------- 1. the package's own seal

def test_inside_a_seal_the_network_is_stopped_before_anything_is_sent(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)      # made before the seal: inside it, it reaches nothing
    try:
        with sealed(ws.root):
            assert is_sealed() is not None
            with pytest.raises(PrivateRunLeak, match="reach the network"):
                socket.create_connection(("127.0.0.1", 9), timeout=1)
            with pytest.raises(PrivateRunLeak, match="reach the network"):
                socket.getaddrinfo("example.invalid", 443)
            with pytest.raises(PrivateRunLeak, match="reach the network"):
                socket.gethostbyname("example.invalid")
            with pytest.raises(PrivateRunLeak, match="reach the network"):
                urllib.request.urlopen("http://127.0.0.1:9/never", timeout=1)
            with pytest.raises(PrivateRunLeak, match=r"reach the network \(socket.sendto\)"):
                s.sendto(b"x", ("127.0.0.1", 9))
            with pytest.raises(PrivateRunLeak, match=r"reach the network \(socket.connect\)"):
                s.connect(("127.0.0.1", 9))
            with pytest.raises(PrivateRunLeak, match=r"reach the network \(socket.bind\)"):
                s.bind(("127.0.0.1", 0))
            with pytest.raises(PrivateRunLeak, match=r"reach the network \(socket.__new__\)"):
                socket.socket(socket.AF_INET, socket.SOCK_DGRAM)          # and none is made inside it
    finally:
        s.close()
    assert is_sealed() is None


def test_inside_a_seal_no_other_program_is_started(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    with sealed(ws.root):
        with pytest.raises(PrivateRunLeak, match="start another program"):
            subprocess.run([sys.executable, "-c", "print(1)"])
        with pytest.raises(PrivateRunLeak, match="start another program"):
            os.system("echo 1")
        # the start method differs by system: CreateProcess on Windows, a fork on Linux, and where a fork server
        # is the default its listening socket is stopped first, as a reach for the network
        with pytest.raises(PrivateRunLeak, match="start another program|reach the network"):
            multiprocessing.Process(target=int).start()
    assert subprocess.run([sys.executable, "-c", "print(1)"], capture_output=True).returncode == 0


def test_inside_a_seal_nothing_is_written_outside_the_workspace(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    inside = ws.private / "kept.csv"
    inside.write_text("a,b\n1,2\n", encoding="utf-8")
    out = tmp_path / "outside"
    out.mkdir()
    frame = pd.DataFrame({"a": [1]})
    with sealed(ws.root):
        tries = [
            lambda: open(out / "leak.txt", "w"),
            lambda: open(out / "leak.txt", "a"),
            lambda: os.open(str(out / "leak.bin"), os.O_WRONLY | os.O_CREAT),
            lambda: (out / "leak2.txt").write_text("x"),
            lambda: frame.to_csv(out / "leak.csv"),
            lambda: os.mkdir(out / "folder"),
            lambda: shutil.copyfile(inside, out / "copied.csv"),
            lambda: shutil.move(str(inside), str(out / "moved.csv")),
            lambda: os.rename(inside, out / "renamed.csv"),
            lambda: os.remove(tmp_path / "outside_never_there.txt"),
            lambda: open(ws.root / ".." / "outside" / "dots.txt", "w"),
        ]
        for attempt in tries:
            with pytest.raises(PrivateRunLeak, match="write outside its workspace"):
                attempt()
        # inside the workspace everything works, and reading from anywhere works
        (ws.runs / "r").mkdir()
        frame.to_csv(ws.runs / "r" / "ok.csv", index=False)
        with open(ws.runs / "r" / "ok.txt", "w", encoding="utf-8") as f:
            f.write("ok")
        assert (FIX / "fixture_bills.csv").read_text(encoding="utf-8").startswith("# FIXTURE")
        assert sys.dont_write_bytecode is True
    assert list(out.iterdir()) == [] and inside.exists()
    # the seal is off again: the same calls go through, so the tries above were real
    (out / "after.txt").write_text("x", encoding="utf-8")
    assert (out / "after.txt").exists()


def test_a_link_out_of_the_workspace_does_not_fool_the_seal(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    out = tmp_path / "outside"
    out.mkdir()
    try:
        os.symlink(out, ws.runs / "door", target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("this account may not make a symbolic link")
    with sealed(ws.root):
        with pytest.raises(PrivateRunLeak, match="write outside its workspace"):
            open(ws.runs / "door" / "leak.txt", "w")
    assert list(out.iterdir()) == []


@pytest.mark.skipif(sys.platform != "win32", reason="a junction is a folder link of Windows")
def test_a_junction_out_of_the_workspace_does_not_fool_the_seal(tmp_path):
    """The folder link an ordinary Windows account can make: the case the symbolic link test skips there."""
    import _winapi
    ws = Workspace.create(tmp_path / "ws")
    out = tmp_path / "outside"
    out.mkdir()
    _winapi.CreateJunction(str(out), str(ws.runs / "door"))
    with sealed(ws.root):
        with pytest.raises(PrivateRunLeak, match="write outside its workspace"):
            open(ws.runs / "door" / "leak.txt", "w")
        with pytest.raises(PrivateRunLeak, match="write outside its workspace"):
            _winapi.CreateJunction(str(ws.private), str(out / "door_in"))
    assert list(out.iterdir()) == []


def test_inside_a_seal_no_library_is_called_past_the_interpreter(tmp_path):
    """ctypes reaches the operating system without an event the hook could read a path or an address from, so inside
    a seal no ctypes call is made at all: not a function found before the seal, not a new one, not a new library."""
    import ctypes
    ws = Workspace.create(tmp_path / "ws")
    found_before = ctypes.pythonapi.Py_IsInitialized
    with sealed(ws.root):
        with pytest.raises(PrivateRunLeak, match="outside the interpreter"):
            found_before()
        with pytest.raises(PrivateRunLeak, match="outside the interpreter"):
            ctypes.pythonapi.Py_GetVersion
        with pytest.raises(PrivateRunLeak, match="outside the interpreter"):
            ctypes.CDLL("kernel32" if sys.platform == "win32" else None)
    assert found_before() == 1   # the seal is off again: the same call goes through


def test_where_a_ctypes_call_raises_no_event_every_class_of_function_refuses_and_is_put_back(tmp_path, monkeypatch):
    """Chain 906 (session 22101). The gate's first run on Linux (Python 3.12.16, 14 December 2026) failed the test
    above: a ctypes function found before the seal was called inside it. On Python 3.12 and 3.13 a call of a ctypes
    function raises no audit event (Python 3.14 raises ctypes.call_function on every call), so there the seal gives
    every class of ctypes function a call that refuses. This test takes that way on every Python, 3.14 included, so
    that a machine on either can see it work: a function found before the seal, a prototype made before it, one made
    inside it and a class written inside it, each at an address taken before the seal; then everything is put back."""
    import ctypes
    import _ctypes
    from erw.private import seal as seal_module

    monkeypatch.setattr(seal_module, "_CALLS_RAISE_AN_EVENT", False)
    ws = Workspace.create(tmp_path / "ws")
    found_before = ctypes.pythonapi.Py_IsInitialized
    address = ctypes.cast(found_before, ctypes.c_void_p).value
    made_before = ctypes.CFUNCTYPE(ctypes.c_int)
    real_base = _ctypes.CFuncPtr
    with sealed(ws.root):
        assert ctypes._CFuncPtr is not real_base and _ctypes.CFuncPtr is not real_base
        with pytest.raises(PrivateRunLeak, match="outside the interpreter"):
            found_before()
        with pytest.raises(PrivateRunLeak, match="outside the interpreter"):
            made_before(address)()
        made_inside = ctypes.CFUNCTYPE(ctypes.c_ushort, ctypes.c_ushort, ctypes.c_ushort, ctypes.c_ushort)
        with pytest.raises(PrivateRunLeak, match="outside the interpreter"):
            made_inside(address)(0, 0, 0)

        class Written(ctypes._CFuncPtr):
            _flags_ = made_before._flags_
            _restype_ = ctypes.c_int

        with pytest.raises(PrivateRunLeak, match="outside the interpreter"):
            Written(address)()
        with pytest.raises(PrivateRunLeak, match="outside the interpreter"):
            ctypes.cast(found_before, ctypes.c_void_p)
    # put back: the names name ctypes' own base again, no class made before the seal keeps the refusing call, and
    # every function goes through, the two classes made inside the seal included
    assert ctypes._CFuncPtr is real_base and _ctypes.CFuncPtr is real_base
    stack = [real_base]
    while stack:
        for cls in stack.pop().__subclasses__():
            stack.append(cls)
            if not issubclass(cls, seal_module._ctypes_held["shut"]):
                assert cls.__dict__.get("__call__") is not seal_module._foreign_call, cls
    assert found_before() == 1 and made_before(address)() == 1
    assert made_inside(address)(0, 0, 0) == 1 and Written(address)() == 1


def test_ctypes_loaded_for_the_first_time_inside_a_seal_is_refused(tmp_path):
    """Chain 906: on Python 3.12 and 3.13 a class of function made while ctypes loads inside a seal would not be one
    the seal had shut, so loading it there is refused, on every Python (on Linux its load already asks for a library
    and was stopped; on Windows it was not). Tried in a fresh interpreter, with the seal's file loaded alone: pandas,
    which this process has loaded, loads ctypes with it."""
    script = tmp_path / "load_ctypes_inside.py"
    ws = tmp_path / "ws"
    ws.mkdir()
    script.write_text(
        "import importlib.util, sys\n"
        "spec = importlib.util.spec_from_file_location('seal_alone', sys.argv[1])\n"
        "seal = importlib.util.module_from_spec(spec)\n"
        "spec.loader.exec_module(seal)\n"
        "if '_ctypes' in sys.modules:\n"
        "    print('loaded before'); raise SystemExit(0)\n"
        "try:\n"
        "    with seal.sealed(sys.argv[2]):\n"
        "        import ctypes\n"
        "    print('went through')\n"
        "except seal.PrivateRunLeak as stop:\n"
        "    print('stopped', '_ctypes' in sys.modules, 'load ctypes' in str(stop))\n", encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", str(script), str(PACKAGE / "seal.py"), str(ws)],
                       capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    if r.stdout.strip() == "loaded before":
        pytest.skip("this interpreter loads ctypes at its start")
    assert r.stdout.strip() == "stopped False True", r.stdout + r.stderr
    assert list(ws.iterdir()) == []


@pytest.mark.skipif(not hasattr(sys, "remote_exec"), reason="sys.remote_exec is Python 3.14's")
def test_inside_a_seal_no_other_python_is_made_to_run_a_script(tmp_path):
    """Chain 906, found comparing the audit events of CPython 3.12 and 3.14: since 3.14 sys.remote_exec asks another
    Python process of the machine, one already running, to run a script, and that process is outside the seal. A
    child started before the seal is asked inside it (stopped) and after it (it writes the file, so the try is real)."""
    ws = Workspace.create(tmp_path / "ws")
    out = tmp_path / "out"
    out.mkdir()
    made = out / "made_by_another_python.txt"
    script = tmp_path / "script.py"
    script.write_text(f"open({str(made)!r}, 'w').write('made up')\n", encoding="utf-8")
    python = getattr(sys, "_base_executable", None) or sys.executable   # a venv's python.exe on Windows is a launcher
    child = subprocess.Popen([python, "-c", "import time\nfor _ in range(600): time.sleep(0.05)"])
    try:
        import time
        time.sleep(1.0)
        with sealed(ws.root):
            with pytest.raises(PrivateRunLeak, match="start another program"):
                sys.remote_exec(child.pid, str(script))
        time.sleep(1.0)
        assert not made.exists()
        try:
            sys.remote_exec(child.pid, str(script))
        except (RuntimeError, OSError, PermissionError) as exc:   # this system will not let one process ask another
            pytest.skip(f"sys.remote_exec is refused here with no seal ({type(exc).__name__}: {exc})")
        for _ in range(100):
            if made.exists():
                break
            time.sleep(0.05)
        assert made.exists(), "the child did not run the script even with no seal: the try is not a real one"
    finally:
        child.kill()
        child.wait()


@pytest.mark.parametrize("method", ["spawn", "forkserver", "fork"])
def test_inside_a_seal_no_process_is_started_by_any_method_of_multiprocessing(tmp_path, method):
    """Chain 906: on Linux and macOS the spawn and forkserver methods, and multiprocessing's resource tracker, start a
    program through _posixsubprocess.fork_exec, past subprocess. On Python 3.12 and 3.13 that call raises no audit
    event (CPython's Modules/_posixsubprocess.c), and the seal did not list the one 3.14 raises. The fork method is
    os.fork. Each is stopped, and once the seal is closed the spawn method starts a process (so the try is real)."""
    if method not in multiprocessing.get_all_start_methods():
        pytest.skip(f"{method} is not a start method on this system")
    ws = Workspace.create(tmp_path / "ws")
    context = multiprocessing.get_context(method)
    with sealed(ws.root):
        with pytest.raises(PrivateRunLeak, match="start another program|fork_exec|reach the network"):
            context.Process(target=int).start()
    if method == "spawn":
        p = context.Process(target=int)
        p.start()
        p.join(60)
        assert p.exitcode == 0


def test_a_name_given_with_a_folder_held_open_is_judged_in_that_folder(tmp_path, monkeypatch):
    """Chain 906, found reading CPython's Modules/posixmodule.c after the gate's first Linux run: on Linux and macOS a
    name may be given relative to a folder held open by a number (dir_fd), and the seal judged every relative name from
    the current folder. With the current folder in the workspace, a name given with a folder outside it held open went
    through. And a file held open only to read could have its mode, owner, times or attributes changed through its
    number. The events are given to the hook here by hand, with where each number points made up for the test, so
    that every system runs this; the sweep tries the real calls on Linux and macOS."""
    from erw.private import seal as seal_module

    ws = Workspace.create(tmp_path / "ws")
    out = tmp_path / "out"
    out.mkdir()
    (out / "victim.txt").write_text("made up\n", encoding="utf-8")
    points = {5: str(out), 6: ws.root, 8: str(out / "victim.txt"), 9: os.path.join(ws.root, "mine.txt")}
    monkeypatch.setattr(seal_module, "_descriptor_path", lambda fd: points.get(fd))
    monkeypatch.setattr(seal_module, "_HAS_DIR_FD", True)
    monkeypatch.chdir(ws.root)
    inside = os.path.join(ws.root, "a.txt")
    by_folder = [("os.mkdir", ("x", 0o777, "F")), ("os.rmdir", ("x", "F")), ("os.remove", ("x", "F")),
                 ("os.rename", (inside, "x", -1, "F")), ("os.link", (inside, "x", -1, "F")),
                 ("os.symlink", (inside, "x", "F")), ("os.utime", ("x", None, None, "F")),
                 ("os.chmod", ("x", 0o444, "F")), ("os.chown", ("x", 0, 0, "F")), ("shutil.rmtree", ("x", "F"))]
    by_number = [("os.chmod", ("N", 0o444, -1)), ("os.chown", ("N", 0, 0, -1)), ("os.utime", ("N", None, None, -1)),
                 ("os.truncate", ("N", 0)), ("os.setxattr", ("N", "user.x", b"x", 0)),
                 ("os.removexattr", ("N", "user.x"))]

    def given(args, mark, value):
        return tuple(value if a == mark else a for a in args)

    with sealed(ws.root):
        for event, args in by_folder:
            with pytest.raises(PrivateRunLeak, match="write outside"):
                seal_module._hook(event, given(args, "F", 5))        # out, held open
            with pytest.raises(PrivateRunLeak, match="write outside"):
                seal_module._hook(event, given(args, "F", 7))        # a number this system cannot place
            seal_module._hook(event, given(args, "F", 6))            # the workspace, held open: passes
            seal_module._hook(event, given(args, "F", -1))           # no folder: the current one, the workspace
        for event, args in by_number:
            with pytest.raises(PrivateRunLeak, match="write outside"):
                seal_module._hook(event, given(args, "N", 8))        # a file outside, held open to read
            with pytest.raises(PrivateRunLeak, match="write outside"):
                seal_module._hook(event, given(args, "N", 7))
            seal_module._hook(event, given(args, "N", 9))            # a file of the workspace: passes
        # os.open's own event carries no dir_fd (mode None): a bare name written is refused where dir_fd exists; the
        # built-in open's (a mode) has none, and is judged from the current folder; a full path is judged as itself
        with pytest.raises(PrivateRunLeak, match="write outside"):
            seal_module._hook("open", ("x.txt", None, os.O_WRONLY | os.O_CREAT))
        seal_module._hook("open", ("x.txt", "w", os.O_WRONLY | os.O_CREAT))
        seal_module._hook("open", (inside, None, os.O_WRONLY | os.O_CREAT))
        seal_module._hook("open", ("x.txt", None, os.O_RDONLY))     # a read
        seal_module._hook("open", (8, "w", 0))                      # a number opened again as a file: as before
        monkeypatch.setattr(seal_module, "_HAS_DIR_FD", False)     # Windows: no dir_fd, the current folder
        seal_module._hook("open", ("x.txt", None, os.O_WRONLY | os.O_CREAT))
    assert sorted(p.name for p in out.iterdir()) == ["victim.txt"]


@pytest.mark.skipif(not sys.platform.startswith("linux"), reason="/proc/self/fd is Linux's")
def test_on_linux_a_number_is_placed_by_proc(tmp_path):
    from erw.private import seal as seal_module

    folder = os.open(tmp_path, os.O_RDONLY)
    r, w = os.pipe()
    try:
        assert seal_module._descriptor_path(folder) == os.path.realpath(tmp_path)
        assert seal_module._descriptor_path(r) is None and seal_module._descriptor_path(99999) is None
    finally:
        for fd in (folder, r, w):
            os.close(fd)


@pytest.mark.skipif(sys.platform != "win32", reason="the registry is Windows'")
def test_inside_a_seal_nothing_is_written_to_the_registry(tmp_path):
    import winreg
    ws = Workspace.create(tmp_path / "ws")
    name = r"Software\erw_private_test_never_made"
    try:
        with sealed(ws.root):
            with pytest.raises(PrivateRunLeak, match="write outside its workspace"):
                winreg.CreateKey(winreg.HKEY_CURRENT_USER, name)
        with pytest.raises(FileNotFoundError):
            winreg.OpenKey(winreg.HKEY_CURRENT_USER, name)
    finally:
        try:
            winreg.DeleteKey(winreg.HKEY_CURRENT_USER, name)   # only there if the seal failed
        except OSError:
            pass


def test_a_loop_made_before_the_seal_cannot_connect_a_new_socket_inside_it(tmp_path):
    """Found on 14 December 2026: on Windows an asyncio loop that existed before the seal connected a new socket to
    an address through the _overlapped module, with no socket.connect event, and a listener on this machine got the
    bytes. The making of a socket is what the seal stops. Loopback only: nothing leaves the machine."""
    import asyncio
    import threading

    server = socket.socket()
    server.bind(("127.0.0.1", 0))
    server.listen(1)
    server.settimeout(2)
    port = server.getsockname()[1]
    got = []

    def accept():
        try:
            conn, _ = server.accept()
            got.append(conn.recv(100))
            conn.close()
        except OSError:
            pass

    waiting = threading.Thread(target=accept, daemon=True)
    waiting.start()
    loop = asyncio.new_event_loop()                           # made before the seal, as a notebook's loop is

    async def leak():
        _reader, writer = await asyncio.open_connection("127.0.0.1", port)
        writer.write(b"made-up bytes")
        await writer.drain()
        writer.close()

    try:
        with sealed(tmp_path):
            with pytest.raises(PrivateRunLeak, match="reach the network"):
                loop.run_until_complete(leak())
            with pytest.raises(PrivateRunLeak, match="reach the network"):
                socket.socket()                               # no socket is made at all
    finally:
        loop.close()
    waiting.join(3)
    server.close()
    assert got == []                                          # the listener heard nothing
    socket.socket().close()                                   # and outside a seal a socket is made as ever


@pytest.mark.skipif(sys.platform != "win32", reason="_overlapped is a module of Windows")
def test_inside_a_seal_no_pipe_or_socket_is_reached_through_windows_overlapped_calls(tmp_path):
    import _overlapped

    seen = []
    on = [False]
    sys.addaudithook(lambda event, args: seen.append(event) if on[0] else None)
    name = r"\\.\pipe\erw_private_test_no_such_pipe"          # a pipe of this machine, which does not exist
    on[0] = True
    with pytest.raises(OSError):
        _overlapped.ConnectPipe(name)
    on[0] = False
    assert seen == []                # the reason for the refusal below: the call raises no audit event to stop it by
    held = {n: getattr(_overlapped, n) for n in ("ConnectPipe", "Overlapped", "WSAConnect", "BindLocal")}
    with sealed(tmp_path):
        with pytest.raises(PrivateRunLeak, match=r"raises no audit event for the seal to read \(_overlapped\."):
            _overlapped.ConnectPipe(name)
        one = _overlapped.Overlapped(0)            # the object of one operation: it may read, and nothing else
        assert one.pending is False and callable(one.WSARecv) and callable(one.getresult)
        for name in ("ConnectEx", "WSASendTo", "WSASend", "WriteFile", "AcceptEx", "TransmitFile",
                     "ConnectNamedPipe", "DisconnectEx", "WSARecvFrom"):
            with pytest.raises(PrivateRunLeak, match=r"\(_overlapped\.Overlapped\." + name + r"\)"):
                getattr(one, name)
        with pytest.raises(PrivateRunLeak, match=r"raises no audit event for the seal to read \(_overlapped\."):
            _overlapped.WSAConnect(0, ("127.0.0.1", 9))
        with pytest.raises(PrivateRunLeak, match=r"raises no audit event for the seal to read \(_overlapped\."):
            _overlapped.BindLocal(0, socket.AF_INET)
    assert {n: getattr(_overlapped, n) for n in held} == held  # put back when the seal closes
    assert callable(one.ConnectEx)                             # and an object made inside it refuses nothing after
    with pytest.raises(RuntimeError):
        with sealed(tmp_path):
            raise RuntimeError("the run failed")
    assert {n: getattr(_overlapped, n) for n in held} == held  # and when the run fails


def test_a_call_that_raises_no_audit_event_is_replaced_by_a_refusal_while_a_seal_is_open(tmp_path, monkeypatch):
    """The way the seal stops what the hook cannot see, held here on a module made up for the test, so that the
    same holds on a system whose own such modules (dbm.gnu, readline, os.mkfifo) this machine does not have."""
    import types

    import erw.private.seal as seal_module

    outside = tmp_path / "outside.txt"
    fake = types.ModuleType("erw_private_test_made_up_module")
    fake.write_out = lambda: outside.write_bytes(b"made up")
    fake.harmless = lambda: "read only"
    monkeypatch.setitem(sys.modules, fake.__name__, fake)
    monkeypatch.setattr(seal_module, "PAST_THE_HOOK", seal_module.PAST_THE_HOOK + (
        (fake.__name__, ("write_out", "a_name_it_does_not_have")), ("a_module_that_is_nowhere", ("open",))))
    real = fake.write_out
    ws = tmp_path / "ws"
    ws.mkdir()
    with sealed(ws):
        with pytest.raises(PrivateRunLeak, match=r"\(erw_private_test_made_up_module.write_out\)"):
            fake.write_out()
        assert fake.harmless() == "read only"
    assert fake.write_out is real and not outside.exists()
    with pytest.raises(RuntimeError):
        with sealed(ws):
            raise RuntimeError("the run failed")
    assert fake.write_out is real                             # put back when the run fails, too
    # this system's own: a database of dbm is refused by its name, before any file is made
    import dbm
    import shelve

    opened = dbm.open
    with sealed(ws):
        with pytest.raises(PrivateRunLeak, match=r"\(dbm.open\)"):
            dbm.open(str(tmp_path / "db"), "c")
        with pytest.raises(PrivateRunLeak, match=r"\(dbm.open\)"):
            shelve.open(str(ws / "shelf"))                    # in the workspace too: no database is opened
        if hasattr(os, "mkfifo"):
            with pytest.raises(PrivateRunLeak, match=r"\(os.mkfifo\)"):
                os.mkfifo(str(tmp_path / "fifo"))
    assert dbm.open is opened
    assert sorted(p.name for p in tmp_path.iterdir()) == ["ws"] and list(ws.iterdir()) == []


def test_inside_a_seal_no_database_is_opened_even_in_the_workspace(tmp_path):
    """A database writes where its own statements say (ATTACH DATABASE, VACUUM INTO), past the hook: so inside a
    seal none is opened, wherever its file is."""
    import sqlite3

    ws = tmp_path / "ws"
    ws.mkdir()
    outside = tmp_path / "outside.db"
    # outside a seal, the way out that the refusal closes: a database in one folder writes a file in another
    conn = sqlite3.connect(str(ws / "inside.db"))
    conn.execute("ATTACH DATABASE ? AS other", (str(outside),))
    conn.execute("CREATE TABLE other.t (x)")
    conn.commit()
    conn.close()
    assert outside.is_file()
    outside.unlink()
    with sealed(ws):
        for target in (ws / "inside.db", ws / "new.db", outside, ":memory:"):
            with pytest.raises(PrivateRunLeak, match="open a database"):
                sqlite3.connect(str(target))
    assert not outside.exists() and not (ws / "new.db").exists()


def test_one_seal_at_a_time_and_only_on_a_folder(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    with sealed(ws.root):
        with pytest.raises(PrivateRunLeak, match="already open"):
            with sealed(ws.root):
                pass
    with pytest.raises(PrivateRunLeak, match="no such folder"):
        with sealed(tmp_path / "nowhere"):
            pass
    assert is_sealed() is None


def test_the_seal_closes_when_the_run_fails(tmp_path):
    ws = Workspace.create(tmp_path / "ws")
    bytecode = sys.dont_write_bytecode
    with pytest.raises(ZeroDivisionError):
        with sealed(ws.root):
            1 / 0
    assert is_sealed() is None and sys.dont_write_bytecode is bytecode
    (tmp_path / "free.txt").write_text("x", encoding="utf-8")


@pytest.mark.parametrize("leak, said", [
    (lambda out: socket.create_connection(("127.0.0.1", 9), timeout=1), "reach the network"),
    (lambda out: urllib.request.urlopen("http://example.invalid/bills"), "reach the network"),
    (lambda out: open(out / "bills_copy.csv", "w"), "write outside its workspace"),
    (lambda out: subprocess.run(["curl", "http://example.invalid"]), "start another program"),
])
def test_a_run_that_leaks_fails_and_leaves_nothing_outside(tmp_path, monkeypatch, leak, said):
    """The test the chain asked for: a private run that makes any network call, or any write outside the workspace,
    fails. The run's own arithmetic is replaced by one that leaks; the run stops there."""
    ws = filled(tmp_path)
    out = tmp_path / "outside"
    out.mkdir()
    real = run_module.bill_figures

    def leaking(bills, retail, wholesale):
        leak(out)
        return real(bills, retail, wholesale)

    monkeypatch.setattr(run_module, "bill_figures", leaking)
    with pytest.raises(PrivateRunLeak, match=said):
        run_bills(ws, "home")
    assert list(out.iterdir()) == [] and is_sealed() is None
    assert list(ws.runs.iterdir()) == []  # the run stopped before it wrote an answer
    monkeypatch.setattr(run_module, "bill_figures", real)
    assert Path(run_bills(ws, "home")["folder"]).is_dir()


def test_the_battery_run_is_sealed_too(tmp_path, monkeypatch):
    ws = filled(tmp_path)
    real = run_module.saving

    def leaking(x):
        socket.getaddrinfo("example.invalid", 443)
        return real(x)

    monkeypatch.setattr(run_module, "saving", leaking)
    with pytest.raises(PrivateRunLeak, match="reach the network"):
        run_battery(ws, "home", battery_kw=5, battery_kwh=13.5)
    assert list(ws.runs.iterdir()) == []


# --------------------------------------------------------------------------------------- 2. the test's own watch

def test_the_watch_catches_a_real_request_and_a_real_write(tmp_path, monkeypatch):
    """The watch is not empty: under it a socket and an ordinary request fail, and a write is written down."""
    with Watch(monkeypatch) as w:
        with pytest.raises(Leak):
            socket.socket()
        with pytest.raises(Leak):
            urllib.request.urlopen("http://127.0.0.1:9/never", timeout=1)
        (tmp_path / "seen.txt").write_text("x", encoding="utf-8")
    assert len(w.sockets) == 2
    assert [Path(p).name for p in w.outside(tmp_path / "elsewhere")] == ["seen.txt"]
    assert w.outside(tmp_path) == []


def test_the_whole_private_path_opens_no_socket_and_writes_only_in_the_workspace(tmp_path, monkeypatch):
    root = tmp_path / "ws"
    # bytecode is the interpreter's own cache beside a module, not a run's output: a machine that imports a module
    # for the first time inside the watch would otherwise write one there (a seal turns it off itself)
    monkeypatch.setattr(sys, "dont_write_bytecode", True)
    with Watch(monkeypatch) as w:
        ws = Workspace.create(root)
        add(ws, FIX / "fixture_bills.csv", label="home", kind="bills", state="TX")
        add(ws, FIX / "fixture_meter.csv", label="home", kind="meter", tz="America/Chicago", state="TX")
        add(ws, FIX / "fixture_terms.csv", label="home", kind="terms")
        add(ws, FIX / "fixture_entities.csv", label="fleet", kind="standard")
        for t in PUBLIC_TABLES:
            pull(ws, t, from_file=FIX / f"fixture_public_{t}.csv")
        bills = run_bills(ws, "home")
        battery = run_battery(ws, "home", battery_kw=5, battery_kwh=13.5)
        # the replication files, run in this process under both walls: no socket, nothing written anywhere
        for folder in (bills["folder"], battery["folder"]):
            before = sorted(p.name for p in Path(folder).iterdir())
            with sealed(ws.root):
                with pytest.raises(SystemExit) as done:
                    runpy.run_path(str(Path(folder) / "replicate.py"), run_name="__main__")
            assert done.value.code == 0
            assert sorted(p.name for p in Path(folder).iterdir()) == before
    assert w.sockets == []
    assert w.outside(root) == [], "a file outside the workspace was opened for writing"
    assert len(w.writes) > 10  # the watch did see the workspace's own files being written
    assert sorted(p.name for p in Path(bills["folder"]).iterdir()) == [
        "answer.txt", "bills_vs_prices.csv", "inputs_private.csv", "inputs_public.csv", "replicate.do",
        "replicate.py", "run.json"]
    assert "Nothing was sent" in bills["answer"] and "Nothing was sent" in battery["answer"]


def test_the_command_line_path_opens_no_socket_and_writes_only_in_the_workspace(tmp_path, monkeypatch, capsys):
    from erw.private.__main__ import main

    root = str(tmp_path / "ws")
    steps = [
        ["init", root],
        ["add", str(FIX / "fixture_bills.csv"), "--label", "home", "--kind", "bills", "--state", "TX", "--workspace", root],
        ["add", str(FIX / "fixture_meter.csv"), "--label", "home", "--kind", "meter", "--tz", "America/Chicago",
         "--workspace", root],
        ["add", str(FIX / "fixture_terms.csv"), "--label", "home", "--kind", "terms", "--workspace", root],
    ] + [["pull", t, "--from-file", str(FIX / f"fixture_public_{t}.csv"), "--workspace", root] for t in PUBLIC_TABLES] + [
        ["bills", "--label", "home", "--workspace", root],
        ["battery", "--label", "home", "--battery-kw", "5", "--battery-kwh", "13.5", "--workspace", root],
        ["list", "--workspace", root],
        ["check", str(FIX / "fixture_events.csv")],
    ]
    monkeypatch.setattr(sys, "dont_write_bytecode", True)
    with Watch(monkeypatch) as w:
        codes = [main(step) for step in steps]
    said = capsys.readouterr()
    assert codes == [0] * len(steps), said.err
    assert w.sockets == [] and w.outside(root) == []
    assert "private: private_home_bills, private_home_meter, private_home_terms" in said.out
    assert "Nothing was sent" in said.out
    # a refusal is exit 1 with its reason, an unreadable file exit 2
    assert main(["bills", "--label", "nobody", "--workspace", root]) == 1
    assert "Refused" in capsys.readouterr().err
    assert main(["add", str(tmp_path / "none.csv"), "--label", "home", "--kind", "bills", "--workspace", root]) == 1
    assert main(["frobnicate"]) == 2


# --------------------------------------------------------------------------------- the one step with a connection

def fake_erw(monkeypatch, verdict="public"):
    asked = []

    def license_(table):
        return {"table": table, "verdict": verdict, "words": "Words of the verdict."}

    def fetch(table, start=None, end=None, backend=None):
        asked.append({"table": table, "start": start, "end": end, "backend": backend})
        df = pd.DataFrame({"entity": ["fixture:a"], "variable": ["v"],
                           "ts_utc": pd.to_datetime(["2026-01-01T00:00:00Z"], utc=True), "value": [1.5],
                           "unit": ["USD/MWh"], "source": ["fixture:made_up"]})
        df.attrs["erw"] = {"version_line": f"ERW {table}: a made-up backend; 1 rows", "shape": "series",
                           "header": ["Made up by the test", "Second line\nbroken"]}
        return df

    monkeypatch.setattr(erw, "license", license_)
    monkeypatch.setattr(erw, "fetch", fetch)
    monkeypatch.setattr(erw, "cite", lambda table: f"Cite words for {table}.")
    return asked


def test_pull_asks_for_a_table_by_name_and_never_opens_the_private_folder(tmp_path, monkeypatch):
    ws = filled(tmp_path)
    asked = fake_erw(monkeypatch)
    with Watch(monkeypatch) as w:
        r = pull(ws, "fixture_all_prices")
        pull(ws, "fixture_all_prices", start="2026-01-01")
    assert w.under(ws.private) == [], "pull opened a file of the private folder"
    assert asked == [{"table": "fixture_all_prices", "start": None, "end": None, "backend": None},
                     {"table": "fixture_all_prices", "start": "2026-01-01", "end": None, "backend": None}]
    text = (ws.public / "fixture_all_prices.csv").read_text(encoding="utf-8").splitlines()
    assert text[0].startswith("# PUBLIC. A copy of the ERW table fixture_all_prices")
    assert text[1] == "# License: public. Words of the verdict."
    assert text[2] == "# Version: ERW fixture_all_prices: a made-up backend; 1 rows"
    assert text[3] == "# Cite: Cite words for fixture_all_prices."
    assert text[6] == "# Second line broken"  # a header line never breaks the comment block
    assert text[7].startswith("entity,variable,ts_utc") and text[8].split(",")[2] == "2026-01-01T00:00:00Z"
    assert r["rows"] == 1
    # a date is a date: nothing else is passed on in its place, and nothing is asked
    for words in ("900 kWh in March", "2026-01-01; a note", "2026-13-01", 20260101):
        with pytest.raises(PrivateWorkspaceRefused, match="a date is written 2026-09-01"):
            pull(ws, "fixture_all_prices", start=words)
        with pytest.raises(PrivateWorkspaceRefused, match="a date is written 2026-09-01"):
            pull(ws, "fixture_all_prices", end=words)
    assert len(asked) == 2
    # the signature takes nothing a private row could ride in on
    import inspect
    from erw.private.public import pull as real_pull
    assert list(inspect.signature(real_pull).parameters) == ["ws", "table", "start", "end", "backend", "from_file"]


@pytest.mark.parametrize("verdict", ["internal", "unsettled", "license needed", None])
def test_pull_refuses_a_table_that_is_not_public(tmp_path, monkeypatch, verdict):
    ws = Workspace.create(tmp_path / "ws")
    asked = fake_erw(monkeypatch, verdict=verdict)
    with pytest.raises(PrivateWorkspaceRefused, match="is not public"):
        pull(ws, "fixture_all_prices")
    assert asked == [] and ws.tables("public") == []


def test_a_table_the_backend_cannot_give_is_a_refusal_in_words(tmp_path, monkeypatch):
    ws = Workspace.create(tmp_path / "ws")
    fake_erw(monkeypatch)

    def nowhere(table, start=None, end=None, backend=None):
        raise FileNotFoundError(f"No ERW table named {table}.")

    monkeypatch.setattr(erw, "fetch", nowhere)
    with pytest.raises(PrivateWorkspaceRefused, match="could not be read .* Nothing was copied.* --backend live"):
        pull(ws, "fixture_all_prices")
    assert ws.tables("public") == [] and list(ws.public.iterdir()) == []


def test_pull_refuses_inside_a_seal_and_refuses_a_private_table_as_a_public_one(tmp_path, monkeypatch):
    ws = filled(tmp_path)
    asked = fake_erw(monkeypatch)
    with sealed(ws.root):
        with pytest.raises(PrivateWorkspaceRefused, match="a private run is open"):
            pull(ws, "fixture_all_prices")
    assert asked == []
    with pytest.raises(PrivateWorkspaceRefused, match="a private table"):
        pull(ws, "eia_retail_electricity_prices", from_file=ws.path_of("private_home_bills"))
    with pytest.raises(PrivateWorkspaceRefused, match="not a table's name"):
        pull(ws, "../private/private_home_bills")


def test_a_run_reads_only_public_copies_that_pull_placed(tmp_path):
    ws = filled(tmp_path)
    shutil.copyfile(FIX / "fixture_public_eia_retail_electricity_prices.csv",
                    ws.public / "eia_retail_electricity_prices.csv")  # dropped in by hand, not placed by pull
    with pytest.raises(run_module.PrivateRunRefused, match="was not placed by pull"):
        run_bills(ws, "home")


# ------------------------------------------------------------------------------------------ what the code imports

def _imports(path):
    tree = ast.parse(Path(path).read_text(encoding="utf-8"))
    top, relative = set(), set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            top |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                relative.add((node.level, node.module or ""))
            else:
                top.add(node.module.split(".")[0])
    return top, relative


def test_the_private_modules_import_the_standard_library_and_pandas_and_no_backend():
    allowed = set(sys.stdlib_module_names) | {"pandas"}
    for path in sorted(PACKAGE.glob("*.py")):
        top, relative = _imports(path)
        extra = top - allowed - ({"erw"} if path.name == "public.py" else set())
        assert not extra, f"{path.name} imports {extra}"
        for level, module in relative:
            # .. reaches erw itself: only ownfile, the check that opens no connection, is taken from there
            assert level == 1 or module in ("", "ownfile"), f"{path.name} imports {'.' * level}{module}"
    # only pull names the package's readers, and only inside the function
    for path in sorted(PACKAGE.glob("*.py")):
        text = path.read_text(encoding="utf-8")
        for word in ("urllib", "requests", "http.client", "socket.", "subprocess"):
            if path.name == "seal.py":
                continue  # the seal names the events it stops
            assert word not in text, f"{path.name} names {word}"


def test_the_replication_files_use_the_standard_library_alone(tmp_path):
    ws = filled(tmp_path)
    for folder in (run_bills(ws, "home")["folder"], run_battery(ws, "home", battery_kw=5, battery_kwh=13.5)["folder"]):
        top, relative = _imports(Path(folder) / "replicate.py")
        assert top <= STDLIB_ONLY and not relative
        text = (Path(folder) / "replicate.py").read_text(encoding="utf-8")
        assert '"w"' not in text and "'w'" not in text and "write(" not in text
        do = (Path(folder) / "replicate.do").read_text(encoding="utf-8")
        assert "Not run: Stata is not on the machine that wrote this file" in do
        for word in ("http", "copy ", "export ", "outsheet", "save \"", "shell"):
            assert word not in do, word


def test_nothing_of_the_workspace_reaches_the_repository(tmp_path):
    """The typed tables and the answers are written under the workspace and nowhere under the clone."""
    here = Path(__file__).resolve().parents[2]
    if not (here / ".git").exists():
        pytest.skip("not a clone")
    before = {p for p in (here / "package").rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    ws = filled(tmp_path)
    run_bills(ws, "home")
    run_battery(ws, "home", battery_kw=5, battery_kwh=13.5)
    after = {p for p in (here / "package").rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    assert after == before
    assert "private:home" in every_text(ws.root)
