"""Chain 906, session 22111: does a read of a path naming a machine (\\\\host\\share) go through a seal on Windows?
The host is 127.0.0.1, this machine's own file sharing: nothing leaves the machine. Also whether listing one goes
through, and whether judging a write to one resolves the path first (which would reach the host before refusing).
Prints what happened; exit 0 always. Usage: python runs/c906/probe_unc.py WORKSPACE"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "package", "src"))
from erw.private import PrivateRunLeak, sealed  # noqa: E402
from erw.private import seal as seal_module  # noqa: E402

UNC = r"\\127.0.0.1\erw_made_up_share\x.txt"
resolved = []
real = seal_module._real


def watching(path):
    resolved.append(os.fspath(path))
    return real(path)


seal_module._real = watching
with sealed(sys.argv[1]):
    for what, call in (("read", lambda: open(UNC, "rb").close()),
                       ("list", lambda: os.listdir(os.path.dirname(UNC))),
                       ("write", lambda: open(UNC, "wb").close())):
        resolved.clear()
        t0 = time.time()
        try:
            call()
            said = "went through, no error"
        except PrivateRunLeak:
            said = "refused by the seal"
        except OSError as exc:
            said = f"went through the seal, then the system answered: {type(exc).__name__} {exc.winerror if hasattr(exc, 'winerror') else ''}"
        print(f"{what}: {said} ({time.time() - t0:.2f} s; paths the seal resolved while judging: {resolved})")
