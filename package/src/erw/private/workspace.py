"""The private workspace: one folder on the reader's own machine, outside any repository (chain 915, session 24001).

    <workspace>/
        ERW_PRIVATE_WORKSPACE.txt   what the folder is (the marker a later call looks for)
        .gitignore                  one line, *: if a repository is ever made around the folder, nothing in it is added
        private/                    the reader's own rows, typed: every row with source, retrieved_at and x_license private
        public/                     copies of public ERW tables, each under its own license, with its header
        runs/<run>/                 one folder a run: the answer, its CSV, a Python file and a Stata file
        log.csv                     what was typed and run, and when (no file name, no folder, no value)

A workspace is refused inside a version-control repository (git, Mercurial, Subversion) and inside a folder a sync
program copies to its servers (OneDrive, Dropbox, Google Drive, iCloud Drive, Box): in either place a private row
would leave the machine with no one sending it. The default folder is `erw-private` in the home folder, or the folder
the environment variable ERW_PRIVATE_DIR names.

Standard library only. Opens no connection.
"""

from __future__ import annotations

import csv
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional

__all__ = ["Workspace", "PrivateWorkspaceRefused", "default_folder", "LICENSE"]

LICENSE = "private"
# written into a typed table's header when the reader's file said, in its first lines, that it is made up (a test
# fixture, an example): a run then says so in its answer, so that a demonstration is never read as a finding
MADE_UP_LINE = ("# FIXTURE. The file typed said in its first lines that it is made up: invented numbers, not a real "
                "bill, meter or contract.")
MADE_UP_WORDS = ("FIXTURE", "MADE UP")
MARKER = "ERW_PRIVATE_WORKSPACE.txt"
MARKER_TEXT = """ERW private workspace

This folder holds a reader's own files, typed by the erw package (erw.private) to sit beside public ERW tables.

- private/  your own rows. License: private. They are yours and no one else's.
- public/   copies of public ERW tables, each under the license its header names.
- runs/     the answers, each with the CSV, the Python file and the Stata file that reproduce it.

Nothing in this folder is sent anywhere by the erw package. Keep it out of any repository, shared drive or synced
folder, and do not attach a file from private/ or runs/ to a message unless you mean to share it.

How to use it: docs/private_data.md in the ERW repository. The method: docs/methods/private_data.md.
"""
REPOSITORY_MARKS = (".git", ".hg", ".svn")
# folder names a sync program gives the folder it copies to its servers (compared in lower case)
SYNCED_NAMES = ("onedrive", "dropbox", "google drive", "googledrive", "my drive", "icloud drive", "iclouddrive",
                "mobile documents", "box", "box sync")
SYNCED_ENV = ("OneDrive", "OneDriveConsumer", "OneDriveCommercial")
LOG_COLUMNS = ["at_utc", "action", "table", "shape", "rows", "detail"]


class PrivateWorkspaceRefused(ValueError):
    """The folder cannot be a private workspace, or is not one. The message says why and what to do."""


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def default_folder() -> Path:
    named = os.environ.get("ERW_PRIVATE_DIR", "").strip()
    return Path(named) if named else Path.home() / "erw-private"


def repository_above(path: Path) -> Optional[Path]:
    """The root of the repository a folder lies in, or None."""
    here = path
    while True:
        for mark in REPOSITORY_MARKS:
            if (here / mark).exists():
                return here
        if here.parent == here:
            return None
        here = here.parent


def synced_above(path: Path) -> Optional[str]:
    """The part of a folder's path that a sync program copies to its servers, or None."""
    real = os.path.normcase(str(path))
    for name in SYNCED_ENV:
        root = os.environ.get(name, "").strip()
        if root:
            root = os.path.normcase(os.path.realpath(root))
            if real == root or real.startswith(root + os.sep):
                return root
    for part in path.parts:
        low = part.lower()
        if low in SYNCED_NAMES or low.startswith(("onedrive -", "dropbox (")):
            return part
    return None


def refuse_place(path: Path) -> None:
    repo = repository_above(path)
    if repo is not None:
        raise PrivateWorkspaceRefused(
            f"{path} is inside a repository ({repo}). A private workspace is never inside one: a commit or a push "
            "would carry your rows off this machine. Choose a folder outside it, for example erw-private in your home "
            "folder.")
    synced = synced_above(path)
    if synced is not None:
        raise PrivateWorkspaceRefused(
            f"{path} is inside a folder a sync program copies to its servers ({synced}). A private workspace is never "
            "inside one. Choose a folder on this machine only, for example erw-private in your home folder.")


class Workspace:
    """A private workspace that exists. Make one with Workspace.create, open one with Workspace.open."""

    def __init__(self, root: Path):
        self.root = root
        self.private = root / "private"
        self.public = root / "public"
        self.runs = root / "runs"
        self.made = []   # the run folders this object made, for a run that a stop ends to take away again

    def __repr__(self) -> str:
        return f"Workspace({str(self.root)!r})"

    @classmethod
    def create(cls, folder=None) -> "Workspace":
        """Make the workspace (or open it when it is already one). Refused inside a repository or a synced folder."""
        root = Path(os.path.realpath(os.fspath(folder if folder is not None else default_folder())))
        refuse_place(root)
        if root.exists() and not root.is_dir():
            raise PrivateWorkspaceRefused(f"{root} is a file, not a folder.")
        if root.exists() and not (root / MARKER).exists() and any(root.iterdir()):
            raise PrivateWorkspaceRefused(
                f"{root} already holds other files and is not a private workspace. Name an empty or a new folder.")
        ws = cls(root)
        for d in (root, ws.private, ws.public, ws.runs):
            d.mkdir(parents=True, exist_ok=True)
        if not (root / MARKER).exists():
            (root / MARKER).write_text(MARKER_TEXT + f"\nMade: {now_utc()}\n", encoding="utf-8")
        if not (root / ".gitignore").exists():
            (root / ".gitignore").write_text("# everything here is private: nothing is ever added to a repository\n*\n",
                                             encoding="utf-8")
        return ws

    @classmethod
    def open(cls, folder=None) -> "Workspace":
        """Open a workspace made earlier. The place is checked again: a repository may have been made around it."""
        root = Path(os.path.realpath(os.fspath(folder if folder is not None else default_folder())))
        if not (root / MARKER).is_file():
            raise PrivateWorkspaceRefused(
                f"{root} is not a private workspace (no {MARKER} in it). Make one first: python -m erw.private init"
                + (f" {folder}" if folder is not None else ""))
        refuse_place(root)
        ws = cls(root)
        for d in (ws.private, ws.public, ws.runs):
            d.mkdir(exist_ok=True)
        return ws

    # ------------------------------------------------------------------------------------------------ the log

    def log(self, action: str, table: str = "", shape: str = "", rows="", detail: str = "") -> None:
        """One line in the workspace's own log. It never holds a file name, a folder or a value of the reader's."""
        path = self.root / "log.csv"
        new = not path.exists()
        with open(path, "a", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            if new:
                w.writerow(LOG_COLUMNS)
            w.writerow([now_utc(), action, table, shape, rows, detail])

    # --------------------------------------------------------------------------------------------- what it holds

    def tables(self, side: str = "private") -> List[str]:
        """The names of the tables held on one side (private or public), sorted."""
        folder = self.private if side == "private" else self.public
        return sorted(p.stem for p in folder.glob("*.csv"))

    def path_of(self, table: str, side: str = "private") -> Path:
        folder = self.private if side == "private" else self.public
        path = folder / f"{table}.csv"
        if not path.is_file():
            held = ", ".join(self.tables(side)) or "none"
            raise PrivateWorkspaceRefused(f"the workspace holds no {side} table {table!r}. Held: {held}.")
        return path

    def new_run(self, name: str) -> Path:
        """A new, empty folder for one run: runs/<UTC time>_<name>."""
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        folder = self.runs / f"{stamp}_{name}"
        n = 1
        while folder.exists():
            n += 1
            folder = self.runs / f"{stamp}_{name}_{n}"
        folder.mkdir(parents=True)
        self.made.append(folder)
        return folder
