"""erw.private: a reader's own files beside the public record, without leaving the reader's machine (chain 915).

    from erw.private import Workspace, add, pull, run_bills, run_battery

    ws = Workspace.create()                                    # ~/erw-private: never inside a repository
    add(ws, "bills.csv", label="home", kind="bills", state="TX")
    add(ws, "usage.csv", label="home", kind="meter", tz="America/Chicago")
    add(ws, "plan.csv", label="home", kind="terms")
    pull(ws, "eia_retail_electricity_prices")                  # the one step that uses the network: public tables only
    pull(ws, "ercot_peak_premium_monthly")
    run_bills(ws, "home", sector="RES")                        # sealed: no network, no write outside the workspace
    run_battery(ws, "home", battery_kw=5, battery_kwh=13.5)

    python -m erw.private --help                               # the same from a shell

Three steps, kept apart:

1. add   reads one of the reader's files and writes a typed table to <workspace>/private/. No network.
2. pull  copies a public ERW table to <workspace>/public/. This is the only step that opens a connection. It takes
         a table's name and nothing else, and it does not read the private folder, so nothing of the reader's can
         shape a request.
3. run   reads the two folders and writes the answer, with the CSV, the Python file and the Stata file that
         reproduce it, to <workspace>/runs/. It runs inside a seal (erw/private/seal.py): a connection, another
         program or a write outside the workspace raises PrivateRunLeak before it happens.

How to use it: docs/private_data.md. The method: docs/methods/private_data.md. The tests that hold it:
package/tests/test_private_*.py.

Importing this module imports the standard library, pandas and erw.ownfile only: never the package's backends (pull
imports them when it is called).
"""

from .intake import KINDS, TERMS, PrivateFileRefused, add
from .seal import PrivateRunLeak, is_sealed, sealed
from .shapes import check
from .workspace import LICENSE, PrivateWorkspaceRefused, Workspace, default_folder

__all__ = [
    "Workspace", "default_folder", "PrivateWorkspaceRefused", "LICENSE",
    "add", "check", "KINDS", "TERMS", "PrivateFileRefused",
    "sealed", "is_sealed", "PrivateRunLeak",
    "pull", "run_bills", "run_battery", "run_load", "run_meter", "run_large", "run_revenue",
]


def pull(*args, **kwargs):
    """Copy a public ERW table into the workspace's public folder (erw/private/public.py). The one step with a
    connection."""
    from .public import pull as _pull
    return _pull(*args, **kwargs)


def run_bills(*args, **kwargs):
    """The reader's bills beside the retail and wholesale prices held for the place and months (erw/private/run.py)."""
    from .run import run_bills as _run
    return _run(*args, **kwargs)


def run_battery(*args, **kwargs):
    """What a battery saves the reader, on the reader's own terms and meter (erw/private/run.py)."""
    from .run import run_battery as _run
    return _run(*args, **kwargs)


def run_load(*args, **kwargs):
    """A flat load's last twelve months at a hub's price, beside the same months on the reader's contract
    (erw/private/load.py)."""
    from .load import run_load as _run
    return _run(*args, **kwargs)


def run_meter(*args, **kwargs):
    """The reader's meter intervals at a hub's interval price, beside the same energy spread evenly
    (erw/private/meter.py)."""
    from .meter import run_meter as _run
    return _run(*args, **kwargs)


def run_large(*args, **kwargs):
    """A large load's own intervals on its own contract, beside the hub's interval price, the grid's average and
    marginal carbon rates and the waits to connect (erw/private/large.py, chain 906)."""
    from .large import run_large as _run
    return _run(*args, **kwargs)


def run_revenue(*args, **kwargs):
    """A battery owner's own statement lines beside its settlement point's and the hub's real-time prices, the
    ancillary services' clearing prices and the grid's average and marginal carbon rates (erw/private/revenue.py,
    chain 906)."""
    from .revenue import run_revenue as _run
    return _run(*args, **kwargs)
