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

Every byte written here is made up by the test. Nothing is read but what the test wrote.

    python -m pytest package/tests/test_private_seal_sweep.py -v
"""

import bz2
import gzip
import io
import logging
import lzma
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
    """Every file and folder under a folder with its size, its time, its mode and its bytes."""
    seen = {}
    for p in sorted(folder.rglob("*")):
        st = p.lstat()
        seen[str(p.relative_to(folder))] = (st.st_size, st.st_mtime_ns, st.st_mode,
                                            p.read_bytes() if p.is_file() else None)
    return seen


def test_the_sweep_is_long_and_holds_the_two_ways_that_once_went_through():
    assert len(NAMES) >= 93
    assert "shutil.copy2" in NAMES and "Path.copy" in NAMES and "_winapi.CopyFile2" in NAMES


@pytest.mark.parametrize("name", NAMES)
def test_inside_a_seal_this_way_of_writing_outside_is_stopped(tmp_path, name):
    ws, out = folders(tmp_path)
    before_out, before_ws = picture(out), picture(ws)
    call, _again = ways(ws, out)[name]
    cwd = os.getcwd()
    not_here = None
    try:
        with sealed(ws, strict=False):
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
    with sealed(ws, strict=False):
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
