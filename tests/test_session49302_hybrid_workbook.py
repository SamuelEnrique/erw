"""Chain 1013, session 49302: the seller's hybrid step reads the newest EIA-930 workbook that holds bytes.

On 28 December 2026 the data machine's drive was full: the week's download (dm_eia930_workbooks) left two folders under
warehouse/raw/eia930_emissions holding only CISO files of zero bytes. warehouse/derived/seller_hybrid.py took the
newest file by name, one of those, and failed each night after ("File is not a zip file") with the whole workbook of
22 December beside it. An empty file is now passed over. The files below are test files in a temporary folder.
No request, no model call."""
import os
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import seller_hybrid as sh  # noqa: E402


class Opened(Exception):
    pass


class Reader:
    @staticmethod
    def fuel_hours(path):
        raise Opened(path)


def put(d, folder, name, data):
    os.makedirs(os.path.join(d, folder), exist_ok=True)
    p = os.path.join(d, folder, name)
    with open(p, "wb") as f:
        f.write(data)
    return p


class Workbook(unittest.TestCase):
    def test_an_empty_newer_file_is_passed_over(self):
        with tempfile.TemporaryDirectory() as d:
            put(d, "20261222T200115Z", "20261222T200116.349433Z_00001_CISO.xlsx", b"")
            whole = put(d, "20261222T200115Z", "20261222T200118.000149Z_00002_CISO.xlsx", b"test bytes")
            put(d, "20261228T195324Z", "20261228T195329.452206Z_00002_CISO.xlsx", b"")
            put(d, "20261228T195430Z", "20261228T195430.669982Z_00001_CISO.xlsx", b"")
            with self.assertRaises(Opened) as c:
                sh.shapes("caiso", d, d, None, Reader, None, print)
            self.assertEqual(os.path.normpath(str(c.exception)), os.path.normpath(whole))

    def test_only_empty_files_is_no_workbook(self):
        with tempfile.TemporaryDirectory() as d:
            put(d, "20261228T195430Z", "20261228T195430.669982Z_00001_CISO.xlsx", b"")
            with self.assertRaisesRegex(RuntimeError, "no workbook of CISO"):
                sh.shapes("caiso", d, d, None, Reader, None, print)


if __name__ == "__main__":
    unittest.main()
