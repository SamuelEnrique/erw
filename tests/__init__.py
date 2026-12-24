"""The tests, run by name as well as found by discovery.

Energy Research Warehouse (ERW). `python -m unittest discover -s tests` puts this folder on the path, and
`python -m unittest tests.test_sessionN` from the repository's root does not. The daily, monthly and nightly scripts run
some tests by name, so a test that imports a neighbour (`from open_pages import ...`, session 30079) stopped before its
first line there: GitHub's daily run of 24 December 2026 put the price board back for that reason (session 30097).
"""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)
