"""Chain 910: method_note_sides.py appended its paragraph with a doubled carriage return (CR CR LF), which made git store
the whole method note with other line endings. This puts every line ending of the working file back to CR LF, the form
git's autocrlf checks in as LF.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\fix_note_eol.py <path to the note>
"""
import sys

p = sys.argv[1]
b = open(p, "rb").read()
n = b.replace(b"\r\n", b"\n").replace(b"\r", b"").replace(b"\n", b"\r\n")
open(p, "wb").write(n)
print("bytes", len(b), "->", len(n), "| lone or doubled CR left:", n.replace(b"\r\n", b"").count(b"\r"))
