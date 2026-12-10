"""erw: a Python client for the Energy Research Warehouse (ERW).

The ERW is an open, harmonized energy data warehouse (in sustainability circles
"ERW" also means enhanced rock weathering; here it never does). Modeled on the
IRW's Python package, github.com/itemresponsewarehouse/Python-pkg.

    import erw
    erw.tables()                                   # every table, its shape, window and license verdict
    df = erw.fetch("eia_fuel_spot_prices", entity="eia:henry_hub", start="2025-01-01")
    df.attrs["erw"]["version_line"]                # what was read, from where, when
    erw.cite("eia_fuel_spot_prices")
    erw.license("eia_fuel_spot_prices")
    erw.standard("eia_fuel_spot_prices")
    erw.describe("eia_fuel_spot_prices")           # the codebook: what a row is, each column's label, unit and values
    erw.variables("eia_fuel_spot_prices")          # one row a column (chain 630)
    df = erw.fetch("iso_dam_hub_prices", market="ercot_dam")
    df.attrs["erw"]["sources"]
    erw.filter(iso="ERCOT", market="rtm")
    erw.cite("iso_dam_hub_prices")

Session 536: the examples name today's tables; ercot_dam_hub_prices became the ercot_dam partition of
iso_dam_hub_prices in session 29 (warehouse/metadata/table_migrations.csv).

Session 3298: tables() lists every table of warehouse/metadata/coverage.csv (in a clone) or of the copy the package
ships, erw/data/tables.csv (installed), held tables included with their verdict. The same list, written out with each
public table's description, unit, period, granularity, license, method note and download address, is the last
section of package/llms.txt, which scripts/build_llms.py writes from the same record.

Chain 830 (session 15401): check_file and read_file take a reader's own csv (prices, a battery's dispatch), say whether
it fits docs/datastandard.md and what to change, and read it typed for a join with an ERW table. The file stays on the
reader's machine: erw/ownfile.py opens no connection, and package/tests/test_ownfile.py fails if a socket opens.

    report = erw.check_file("my_dispatch.csv", kind="dispatch")
    print(report)
    own = erw.read_file("my_dispatch.csv")
"""

__version__ = "0.1.0"

from .api import (  # noqa: E402
    ERWBadWindow,
    cite,
    coverage,
    describe,
    fetch,
    filter,
    get_backend,
    info,
    license,
    list_tables,
    migrations,
    requests,
    set_backend,
    sources,
    standard,
    tables,
    tier,
    variables,
    version,
)
from .backends import Backend, ERWDataNotFound, ERWLicenseHeld, ERWLicenseWarning, LocalBackend  # noqa: E402
from .live import LiveBackend  # noqa: E402
from .ownfile import ERWFileDoesNotFit, ERWFileUnreadable, check_file, read_file  # noqa: E402
from .remote import RedivisBackend, SupabaseBackend  # noqa: E402

# Session 1001 (docs/methods/packages.md): the six calls of the one specification are tables, coverage, fetch, cite,
# license and standard; requests counts the package's requests to Redivis and the live set.
__all__ = [
    "tables", "coverage", "fetch", "cite", "license", "standard", "requests", "describe", "variables",
    "info", "list_tables", "filter", "sources", "tier", "version", "migrations",
    "get_backend", "set_backend", "Backend", "LocalBackend", "ERWDataNotFound", "ERWLicenseHeld", "ERWLicenseWarning", "ERWBadWindow",
    "RedivisBackend", "SupabaseBackend", "LiveBackend",
    # chain 830 (session 15401): a reader's own file, checked and read on the reader's machine, nothing sent (erw/ownfile.py)
    "check_file", "read_file", "ERWFileDoesNotFit", "ERWFileUnreadable",
]
