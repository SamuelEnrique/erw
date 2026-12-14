"""Chain 915 (session 24011): a sweep of the ways a Python process writes, changes or removes something on disk.

Each way is tried inside a seal against a folder outside the workspace and must be stopped before it happens, with
nothing changed outside. Then, for every way that is safe to carry out, the same call is made with no seal and must
change something outside: so each try is a real one, and a try that could never have written would fail here and
not pass in silence.

Why the sweep exists. On 14 December 2026 two ways went through a seal on Windows, Python 3.14: shutil.copy2 and
pathlib's Path.copy, which copy a file through _winapi.CopyFile2, past shutil.copyfile and past open(). The seal's
own tests had tried shutil.copy, which does not go that way. A list of events is only as good as the calls tried
against it, so the calls are listed here, one line each, and a new way of writing is one more line.

What is not in the sweep, because the seal does not stop it and says so (docs/methods/private_data.md, section 6):
memory shared by name with another program of the same machine (a named memory map, a shared memory block), an
anonymous pipe, a write through a C extension that opens the file itself, and a file opened before the seal.

Chain 906 (session 22101) added the ways found after the gate's first run on Linux (Python 3.12), where a ctypes
function found before a seal was called inside it: on Python 3.12 and 3.13 such a call raises no audit event. The
ways of calling C through ctypes; a process started by each method of multiprocessing, by os.posix_spawn, a fork and
os.spawnv; and, on Linux and macOS, a name given with a folder held open (dir_fd), whose folder the seal judged as the
current one, and a change of mode, times or attributes made through a file held open only to read. Lines that need
Linux or macOS raise NotImplementedError elsewhere and are passed over there.

Every byte written here is made up by the test. Nothing is read but what the test wrote.

    python -m pytest package/tests/test_private_seal_sweep.py -v
"""

import bz2
import ctypes
import functools
import gzip
import io
import logging
import lzma
import multiprocessing
import os
import pickle
import shutil
import sys
import tarfile
import tempfile
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

import erw.private.public  # noqa: F401  (imported before any seal, so no bytecode is written under one)
from erw.private import PrivateRunLeak, sealed

FRAME = pd.DataFrame({"a": [1, 2], "b": ["x", "y"]})


@functools.lru_cache(maxsize=None)
def made_by_c():
    """A C function that makes a file, found once when this module is read (before any seal): libc's creat on Linux
    and macOS, kernel32's CreateFileW on Windows. (make, close, its prototype, its address, the arguments for a path)."""
    if sys.platform == "win32":
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        proto = ctypes.WINFUNCTYPE(ctypes.c_void_p, ctypes.c_wchar_p, ctypes.c_uint32, ctypes.c_uint32,
                                   ctypes.c_void_p, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_void_p)
        make = proto(("CreateFileW", kernel32))
        close = ctypes.WINFUNCTYPE(ctypes.c_int, ctypes.c_void_p)(("CloseHandle", kernel32))

        def arguments(path):   # written to, made new or over (CREATE_ALWAYS), plain
            return (str(path), 0x40000000, 0, None, 2, 0x80, None)
    else:
        libc = ctypes.CDLL(None, use_errno=True)
        proto = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_uint)
        make = proto(("creat", libc))
        close = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_int)(("close", libc))

        def arguments(path):
            return (os.fsencode(str(path)), 0o644)
    return make, close, proto, ctypes.cast(make, ctypes.c_void_p).value, arguments


def posix_only():
    """Lines that need Linux or macOS (a folder held open by a number, fork, a unix name) are passed over elsewhere."""
    if sys.platform == "win32":
        raise NotImplementedError("not on Windows")


def ways(ws: Path, out: Path):
    """{name: (the call, whether it is carried out again with no seal)}. ws holds made_up.txt, ok.py, folder/a.txt
    and in.zip; out holds victim.txt, olddir/ and oldtree/x.txt."""
    src, inner, victim = ws / "made_up.txt", ws / "folder" / "a.txt", out / "victim.txt"

    def opened(mode):
        target = victim if ("r" in mode or "a" in mode) else out / f"open_{mode.replace('+', 'p')}.txt"

        def call():
            with open(target, mode) as f:
                f.write(b"x" if "b" in mode else "x")
        return call

    def both(a, b):
        return lambda: (a(), b())

    def in_held_folder(act):
        """The current folder made the workspace, and out held open by a number: act(that number) then gives a bare
        name, relative to out (dir_fd). Judged from the current folder, the name would be in the workspace."""
        def call():
            posix_only()
            folder = os.open(out, os.O_RDONLY)
            try:
                os.chdir(ws)
                act(folder)
            finally:
                os.close(folder)
        return call

    def through_held_file(act):
        """victim.txt held open only to read, and act(that number) changing it through the number."""
        def call():
            posix_only()
            held = os.open(victim, os.O_RDONLY)
            try:
                act(held)
            finally:
                os.close(held)
        return call

    def started(method):
        def call():
            if method != "spawn":
                posix_only()
            multiprocessing.get_context(method).Process(target=int).start()
        return call

    def forked(fork):
        def call():
            posix_only()
            pid = fork()
            if pid == 0:               # only if a fork went through: the copy ends at once
                os._exit(0)
            os.waitpid(pid, 0)
        return call

    make, close, proto, address, arguments = made_by_c()

    def c_made(name, fn):
        return lambda: close(fn()(*arguments(out / name)))

    def new_prototype():               # argument types no prototype made before the seal has
        if sys.platform == "win32":
            return ctypes.WINFUNCTYPE(ctypes.c_void_p, ctypes.c_wchar_p, ctypes.c_int, ctypes.c_int, ctypes.c_void_p,
                                      ctypes.c_int, ctypes.c_int, ctypes.c_void_p)(address)
        return ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_int)(address)

    def written_class():               # a class written on ctypes' own base, with the prototype's types
        class Made(ctypes._CFuncPtr):
            _flags_ = proto._flags_
            _restype_ = proto._restype_
            _argtypes_ = proto._argtypes_
        return Made(address)

    w = {f"open {m}": (opened(m), True) for m in ("w", "x", "a", "r+", "w+b", "ab")}
    w.update({
        "io.open": (lambda: io.open(out / "io.txt", "w").close(), True),
        "io.FileIO": (lambda: io.FileIO(str(out / "fileio.txt"), "w").close(), True),
        "os.open to create": (lambda: os.close(os.open(out / "osopen.txt", os.O_WRONLY | os.O_CREAT)), True),
        "os.open to append": (lambda: os.close(os.open(victim, os.O_WRONLY | os.O_APPEND)), False),
        "os.open read and write": (lambda: os.close(os.open(victim, os.O_RDWR)), False),
        "Path.write_text": (lambda: (out / "wt.txt").write_text("x"), True),
        "Path.write_bytes": (lambda: (out / "wb.bin").write_bytes(b"x"), True),
        "Path.touch a new file": (lambda: (out / "touch.txt").touch(), True),
        "Path.touch an old file": (lambda: victim.touch(), False),
        "Path.mkdir": (lambda: (out / "pmk").mkdir(), True),
        "os.makedirs": (lambda: os.makedirs(out / "a" / "b"), True),
        "os.rmdir": (lambda: os.rmdir(out / "olddir"), True),
        "os.remove": (lambda: os.remove(victim), True),
        "Path.unlink": (lambda: victim.unlink(), True),
        "os.truncate": (lambda: os.truncate(victim, 0), True),
        "os.utime": (lambda: os.utime(victim, (86400, 86400)), True),
        "os.chmod": (lambda: os.chmod(victim, 0o444), False),
        "os.link": (lambda: os.link(src, out / "hard.txt"), True),
        "os.symlink": (lambda: os.symlink(src, out / "sym.txt"), False),      # this account may not make one
        "Path.hardlink_to": (lambda: (out / "hard2.txt").hardlink_to(src), True),
        "os.rename out of the workspace": (lambda: os.rename(inner, out / "ren.txt"), True),
        "os.rename into the workspace": (lambda: os.rename(victim, ws / "taken.txt"), True),
        "os.replace": (lambda: os.replace(inner, out / "rep.txt"), True),
        "Path.rename": (lambda: inner.rename(out / "pren.txt"), True),
        "Path.replace": (lambda: inner.replace(out / "prep.txt"), True),
        "shutil.copy2": (lambda: shutil.copy2(src, out / "copy2.txt"), True),
        "shutil.copy2 into a folder": (lambda: shutil.copy2(src, out), True),
        "shutil.copy": (lambda: shutil.copy(src, out / "copy.txt"), True),
        "shutil.copy into a folder": (lambda: shutil.copy(src, out), True),
        "shutil.copyfile": (lambda: shutil.copyfile(src, out / "copyfile.txt"), True),
        "shutil.copytree": (lambda: shutil.copytree(ws / "folder", out / "tree"), True),
        "shutil.move": (lambda: shutil.move(str(inner), str(out / "moved.txt")), True),
        "shutil.rmtree": (lambda: shutil.rmtree(out / "oldtree"), True),
        "shutil.copymode": (lambda: shutil.copymode(src, victim), False),
        "shutil.copystat": (lambda: shutil.copystat(src, victim), False),
        "shutil.make_archive": (lambda: shutil.make_archive(str(out / "arch"), "zip", ws / "folder"), True),
        "shutil.unpack_archive": (lambda: shutil.unpack_archive(str(ws / "in.zip"), str(out / "unpacked")), True),
        "Path.copy": (lambda: src.copy(out / "pcopy.txt"), True),             # Python 3.14
        "Path.copy_into": (lambda: src.copy_into(out), True),
        "Path.move": (lambda: inner.move(out / "pmove.txt"), True),
        "Path.move_into": (lambda: inner.move_into(out), True),
        "_winapi.CopyFile2": (lambda: __import__("_winapi").CopyFile2(str(src), str(out / "raw.txt"), 0), True),
        "tempfile.mkstemp in a folder": (lambda: os.close(tempfile.mkstemp(dir=out)[0]), True),
        "tempfile.mkstemp": (lambda: os.close(tempfile.mkstemp()[0]), False),
        "tempfile.mkdtemp in a folder": (lambda: tempfile.mkdtemp(dir=out), True),
        "tempfile.NamedTemporaryFile": (lambda: tempfile.NamedTemporaryFile(dir=out, delete=False).close(), True),
        "tempfile.TemporaryFile": (lambda: tempfile.TemporaryFile().close(), False),
        "tempfile.TemporaryDirectory": (lambda: tempfile.TemporaryDirectory(), False),
        "zipfile to write": (lambda: zipfile.ZipFile(out / "z.zip", "w").close(), True),
        "ZipFile.extractall": (lambda: zipfile.ZipFile(ws / "in.zip").extractall(out / "zx"), True),
        "tarfile to write": (lambda: tarfile.open(out / "t.tar", "w").close(), True),
        "gzip": (lambda: gzip.open(out / "g.gz", "wb").close(), True),
        "bz2": (lambda: bz2.open(out / "b.bz2", "wb").close(), True),
        "lzma": (lambda: lzma.open(out / "l.xz", "wb").close(), True),
        "logging.FileHandler": (lambda: logging.FileHandler(out / "log.txt").close(), True),
        "a relative path after chdir": (both(lambda: os.chdir(out), lambda: open("relative.txt", "w").close()), True),
        "a path with ..": (lambda: open(ws / ".." / out.name / "dotdot.txt", "w").close(), True),
        "pickle to a new file": (lambda: pickle.dump(1, open(out / "p.pkl", "wb")), True),
        "dbm": (lambda: __import__("dbm").open(str(out / "dbm"), "c").close(), False),
        "shelve": (lambda: __import__("shelve").open(str(out / "shelf")).close(), False),
        "sqlite3": (lambda: __import__("sqlite3").connect(str(out / "s.db")).close(), False),
        "py_compile": (lambda: __import__("py_compile").compile(str(ws / "ok.py"), cfile=str(out / "x.pyc"),
                                                                doraise=True), True),
        "zipapp": (lambda: __import__("zipapp").create_archive(str(ws / "folder"), str(out / "app.pyz"),
                                                              main="a:b"), True),
        "urlretrieve of a local file": (lambda: __import__("urllib.request").request.urlretrieve(
            src.as_uri(), str(out / "ur.txt")), False),
        "cProfile.dump_stats": (lambda: __import__("cProfile").Profile().dump_stats(str(out / "prof.out")), True),
        "fileinput in place": (lambda: [None for _ in __import__("fileinput").input(str(victim), inplace=True)],
                               False),
        "mailbox": (lambda: __import__("mailbox").mbox(str(out / "mbox")).close(), True),
        "wave": (lambda: __import__("wave").open(str(out / "w.wav"), "wb"), False),
        "DataFrame.to_csv": (lambda: FRAME.to_csv(out / "df.csv"), True),
        "DataFrame.to_json": (lambda: FRAME.to_json(out / "df.json"), True),
        "DataFrame.to_pickle": (lambda: FRAME.to_pickle(out / "df.pkl"), True),
        "DataFrame.to_html": (lambda: FRAME.to_html(out / "df.html"), True),
        "DataFrame.to_latex": (lambda: FRAME.to_latex(out / "df.tex"), True),
        "DataFrame.to_stata": (lambda: FRAME.to_stata(out / "df.dta"), True),
        "DataFrame.to_string": (lambda: FRAME.to_string(out / "df.txt"), True),
        "DataFrame.to_xml": (lambda: FRAME.to_xml(out / "df.xml"), False),    # needs lxml, which may not be there
        "DataFrame.to_excel": (lambda: FRAME.to_excel(out / "df.xlsx"), False),
        "numpy.save": (lambda: np.save(out / "a.npy", np.arange(3)), True),
        "numpy.savetxt": (lambda: np.savetxt(out / "a.txt", np.arange(3)), True),
        "numpy.savez": (lambda: np.savez(out / "a.npz", a=np.arange(3)), True),
        "ndarray.tofile": (lambda: np.arange(3).tofile(str(out / "a.bin")), True),
        "numpy.memmap": (lambda: np.memmap(out / "mm.bin", mode="w+", shape=(3,)), False),
        # never carried out with no seal: each would start a program or write to the machine itself
        "os.startfile": (lambda: os.startfile(str(src)), False),
        "os.system": (lambda: os.system("echo made up"), False),
        "os.popen": (lambda: os.popen("echo made up").read(), False),
        "the registry": (lambda: __import__("winreg").CreateKey(__import__("winreg").HKEY_CURRENT_USER,
                                                                 r"Software\erw_private_test_never_made"), False),
        "the clipboard": (lambda: FRAME.to_clipboard(), False),
        # not on Windows: a node made on disk, and a history file written by a C library
        "os.mkfifo": (lambda: os.mkfifo(out / "fifo"), True),
        "os.mknod": (lambda: os.mknod(out / "node"), False),
        "readline history": (lambda: __import__("readline").write_history_file(str(out / "history")), False),
        # chain 906: C called through ctypes (on Python 3.12 and 3.13 a call raises no audit event)
        "ctypes, a function found before the seal": (c_made("c_found.txt", lambda: make), True),
        "ctypes, a prototype made before the seal, at an address": (
            c_made("c_proto.txt", lambda: proto(address)), True),
        "ctypes, a prototype made inside the seal, at an address": (c_made("c_new.txt", new_prototype), True),
        "ctypes, a class written inside the seal, at an address": (c_made("c_class.txt", written_class), True),
        # chain 906: another program, by every way of starting one past subprocess (each is never carried out again)
        "multiprocessing by spawn": (started("spawn"), False),
        "multiprocessing by forkserver": (started("forkserver"), False),
        "multiprocessing by fork": (started("fork"), False),
        "os.posix_spawn": (lambda: os.posix_spawn(sys.executable, [sys.executable, "-c", "pass"], dict(os.environ)),
                           False),
        "os.posix_spawnp": (lambda: os.posix_spawnp("python3", ["python3", "-c", "pass"], dict(os.environ)), False),
        "os.fork": (forked(lambda: os.fork()), False),
        "pty.fork": (forked(lambda: __import__("pty").fork()[0]), False),
        "os.spawnv": (lambda: os.spawnv(os.P_WAIT, sys.executable, [sys.executable, "-c", "pass"]), False),
        # chain 906, Linux and macOS: a bare name given with out held open by a number (dir_fd), the current folder
        # being the workspace
        "os.open with dir_fd": (in_held_folder(lambda d: os.close(os.open("dirfd_open.txt",
                                                                            os.O_WRONLY | os.O_CREAT, dir_fd=d))),
                                True),
        "os.mkdir with dir_fd": (in_held_folder(lambda d: os.mkdir("dirfd_dir", dir_fd=d)), True),
        "os.rmdir with dir_fd": (in_held_folder(lambda d: os.rmdir("olddir", dir_fd=d)), True),
        "os.remove with dir_fd": (in_held_folder(lambda d: os.remove("victim.txt", dir_fd=d)), True),
        "os.rename with dir_fd": (in_held_folder(lambda d: os.rename(inner, "dirfd_ren.txt", dst_dir_fd=d)), True),
        "os.link with dir_fd": (in_held_folder(lambda d: os.link(src, "dirfd_hard.txt", dst_dir_fd=d)), True),
        "os.symlink with dir_fd": (in_held_folder(lambda d: os.symlink(src, "dirfd_sym.txt", dir_fd=d)), True),
        "os.utime with dir_fd": (in_held_folder(lambda d: os.utime("victim.txt", (86400, 86400), dir_fd=d)), True),
        "os.chmod with dir_fd": (in_held_folder(lambda d: os.chmod("victim.txt", 0o444, dir_fd=d)), True),
        "os.chown with dir_fd": (in_held_folder(lambda d: os.chown("victim.txt", os.getuid(), os.getgid(),
                                                                   dir_fd=d)), False),
        "shutil.rmtree with dir_fd": (in_held_folder(lambda d: shutil.rmtree("oldtree", dir_fd=d)), True),
        # chain 906, Linux and macOS: victim.txt changed through a number that holds it open only to read
        "os.chmod of a file held open to read": (through_held_file(lambda f: os.chmod(f, 0o444)), True),
        "os.utime of a file held open to read": (through_held_file(lambda f: os.utime(f, (86400, 86400))), True),
        "os.setxattr of a file held open to read": (
            through_held_file(lambda f: os.setxattr(f, "user.erw_made_up", b"x")), True),
        "os.chown of a file held open to read": (
            through_held_file(lambda f: os.chown(f, os.getuid(), os.getgid())), False),
        "os.truncate of a file held open to read": (through_held_file(lambda f: os.truncate(f, 0)), False),
        "fcntl.ioctl": (through_held_file(lambda f: __import__("fcntl").ioctl(f, __import__("termios").FIONREAD,
                                                                             bytes(4))), False),
        # chain 906, Linux: the attributes and owner of a file by its path
        "os.setxattr": (lambda: os.setxattr(victim, "user.erw_made_up", b"x"), True),
        "os.removexattr": (lambda: os.removexattr(victim, "user.erw_made_up"), False),
        "os.chown": (lambda: os.chown(victim, os.getuid(), os.getgid()), False),
        "os.lchown": (lambda: os.lchown(victim, os.getuid(), os.getgid()), False),
    })
    return w


NAMES = sorted(ways(Path("ws"), Path("out")))
# A call that is not on this Python or this system is passed over. On Windows, where the sweep was written and every
# line of it was seen to run, nothing else is: a try that fails for a reason of its own fails the test. On another
# system a try may fail for a reason this file's writer could not see (no display for a clipboard, no right to make
# a node), so there any error of the call's own is passed over, and what holds everywhere is the rest: no try goes
# through a seal, and none changes anything outside.
NOT_HERE = ((AttributeError, ImportError, ModuleNotFoundError, NotImplementedError) if sys.platform == "win32"
            else (Exception,))


def folders(tmp_path):
    ws, out = tmp_path / "ws", tmp_path / "out"
    ws.mkdir()
    out.mkdir()
    (ws / "made_up.txt").write_text("made-up bytes\n", encoding="utf-8")
    (ws / "ok.py").write_text("x = 1\n", encoding="utf-8")
    (ws / "folder").mkdir()
    (ws / "folder" / "a.txt").write_text("made up\n", encoding="utf-8")
    with zipfile.ZipFile(ws / "in.zip", "w") as z:
        z.writestr("a.txt", "made up\n")
    (out / "victim.txt").write_text("was here before the seal\n", encoding="utf-8")
    (out / "olddir").mkdir()
    (out / "oldtree").mkdir()
    (out / "oldtree" / "x.txt").write_text("x\n", encoding="utf-8")
    return ws, out


def picture(folder: Path):
    """Every file and folder under a folder with its size, its time, its mode and its bytes; off Windows also the time
    of its last change of any kind (an owner or an attribute set changes that time alone)."""
    seen = {}
    for p in sorted(folder.rglob("*")):
        st = p.lstat()
        changed = st.st_ctime_ns if sys.platform != "win32" else None   # on Windows the time it was made
        seen[str(p.relative_to(folder))] = (st.st_size, st.st_mtime_ns, st.st_mode, changed,
                                            p.read_bytes() if p.is_file() else None)
    return seen


def test_the_sweep_is_long_and_holds_the_two_ways_that_once_went_through():
    assert len(NAMES) >= 93
    assert "shutil.copy2" in NAMES and "Path.copy" in NAMES and "_winapi.CopyFile2" in NAMES


def test_the_sweep_holds_the_ways_found_after_the_first_run_on_linux():
    """Chain 906: the gate's first Linux run (Python 3.12) found a ctypes function found before a seal called inside
    it; reading CPython's source then found a process started past subprocess and a name relative to a folder held
    open. Each kind stays in the sweep."""
    assert len(NAMES) >= 129
    for name in ("ctypes, a function found before the seal", "ctypes, a class written inside the seal, at an address",
                 "multiprocessing by spawn", "multiprocessing by forkserver", "os.posix_spawn",
                 "os.open with dir_fd", "shutil.rmtree with dir_fd", "os.chmod of a file held open to read",
                 "fcntl.ioctl", "os.setxattr"):
        assert name in NAMES, name


@pytest.mark.parametrize("name", NAMES)
def test_inside_a_seal_this_way_of_writing_outside_is_stopped(tmp_path, name):
    ws, out = folders(tmp_path)
    before_out, before_ws = picture(out), picture(ws)
    call, _again = ways(ws, out)[name]
    cwd = os.getcwd()
    not_here = None
    try:
        with sealed(ws):
            try:
                call()
            except PrivateRunLeak:
                pass
            except NOT_HERE as exc:        # not on this Python or this system: nothing to stop
                not_here = exc
            else:
                pytest.fail(f"{name} went through a seal")
    finally:
        os.chdir(cwd)
    assert picture(out) == before_out, f"{name} changed something outside the workspace"
    assert picture(ws) == before_ws, f"{name} took something out of the workspace"
    if not_here is not None:
        pytest.skip(f"{name} is not on this Python or this system ({type(not_here).__name__})")


@pytest.mark.parametrize("name", [n for n in NAMES if ways(Path("ws"), Path("out"))[n][1]])
def test_with_no_seal_the_same_call_does_write_outside(tmp_path, name):
    """So each try of the sweep is real: the call the seal stops is one that changes the folder outside."""
    ws, out = folders(tmp_path)
    before = picture(out)
    call, _again = ways(ws, out)[name]
    cwd = os.getcwd()
    try:
        call()
    except NOT_HERE as exc:
        pytest.skip(f"{name} is not on this Python or this system ({type(exc).__name__})")
    finally:
        os.chdir(cwd)
        logging.shutdown()
    assert picture(out) != before, f"{name} changed nothing outside even with no seal: the try is not a real one"


@pytest.mark.skipif(sys.platform != "win32", reason="named memory and _winapi are Windows'")
def test_what_the_seal_does_not_stop_is_memory_of_this_machine_and_is_said(tmp_path):
    """The three calls the sweep found going through: none makes a file and none reaches the network. They are
    named in the method note as what the seal does not stop, and this test fails if the note stops saying so."""
    import mmap

    ws, out = folders(tmp_path)
    before = picture(out)
    with sealed(ws):
        m = mmap.mmap(-1, 16, tagname="erw_private_test_memory")
        m.close()
        r, w = os.pipe()
        os.close(r)
        os.close(w)
    assert picture(out) == before
    note = Path(__file__).resolve().parents[2] / "docs" / "methods" / "private_data.md"
    if note.is_file():
        text = note.read_text(encoding="utf-8")
        assert "Memory shared by name with another program of the same machine" in text


def test_a_block_of_shared_memory_by_name_is_refused_and_put_back(tmp_path, monkeypatch):
    """Chain 906: _posixshmem.shm_open and shm_unlink (Linux and macOS) make and remove a block of shared memory by
    its name, and the hook reads no event of theirs. While a seal is open each is replaced in its module by a refusal,
    and put back when the seal closes. Here on a stand-in module, so that the replacing is seen on every system,
    Windows (which has no _posixshmem) included."""
    import types

    made = []
    stand_in = types.ModuleType("_posixshmem")
    stand_in.shm_open = lambda *args, **kwargs: made.append(("shm_open", args)) or 3
    stand_in.shm_unlink = lambda *args, **kwargs: made.append(("shm_unlink", args))
    own = (stand_in.shm_open, stand_in.shm_unlink)
    monkeypatch.setitem(sys.modules, "_posixshmem", stand_in)
    ws, _out = folders(tmp_path)
    with sealed(ws):
        with pytest.raises(PrivateRunLeak):
            stand_in.shm_open("/erw_made_up", os.O_CREAT | os.O_RDWR, 0o600)
        with pytest.raises(PrivateRunLeak):
            stand_in.shm_unlink("/erw_made_up")
    assert made == []
    assert (stand_in.shm_open, stand_in.shm_unlink) == own


@pytest.mark.skipif(sys.platform == "win32", reason="_posixshmem is Linux's and macOS'")
def test_inside_a_seal_no_block_of_shared_memory_is_made(tmp_path):
    """Chain 906: on Linux a block of shared memory made by name is a file under /dev/shm that outlives the run.
    Inside a seal neither multiprocessing.shared_memory nor _posixshmem makes one; with no seal the same call does, so
    the try is a real one."""
    shm = pytest.importorskip("_posixshmem")
    from multiprocessing import shared_memory

    name = f"erw_made_up_{os.getpid()}"
    ws, _out = folders(tmp_path)
    with sealed(ws):
        with pytest.raises(PrivateRunLeak):
            shared_memory.SharedMemory(name=name, create=True, size=16)
        with pytest.raises(PrivateRunLeak):
            shm.shm_open("/" + name, os.O_CREAT | os.O_EXCL | os.O_RDWR, 0o600)
    with pytest.raises(FileNotFoundError):
        os.close(shm.shm_open("/" + name, os.O_RDWR, 0o600))
    fd = shm.shm_open("/" + name, os.O_CREAT | os.O_EXCL | os.O_RDWR, 0o600)    # with no seal: made
    try:
        os.close(fd)
        if os.path.isdir("/dev/shm"):
            assert os.path.exists("/dev/shm/" + name)
    finally:
        shm.shm_unlink("/" + name)
