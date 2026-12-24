"""Energy Research Warehouse (ERW), chain 1001 (session 43000): the front page's fourteen prices, from the board main has published.

    git show origin/main:site/data/board.json > <file>
    <repo python> docs/state/c1001/tools/board_data.py <file> <commit>

Runs chain 985's own copy (docs/state/c985/tools/design_board_data.py: the same fourteen rows, nothing computed) on that file and
writes site/data/design1001/board.json. Chain 985's file, which its own pages read, is left as it is.
"""
import importlib.util
import json
import pathlib
import shutil
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[4]
spec = importlib.util.spec_from_file_location("board985", ROOT / "docs/state/c985/tools/design_board_data.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)
with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d)
    (d / "design985").mkdir()
    shutil.copyfile(sys.argv[1], d / "board.json")
    tool.DATA = str(d)
    tool.main()
    out = json.loads((d / "design985" / "board.json").read_text(encoding="utf-8"))
out["_about"] = f"Written by docs/state/c1001/tools/board_data.py from site/data/board.json of main at {sys.argv[2]}."
(ROOT / "site/data/design1001/board.json").write_text(json.dumps(out, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
