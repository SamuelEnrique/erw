"""List the Redivis draft's tables whose name matches argv[1]."""
import sys
import redivis_read as rr

rr._env()
from erw.remote import RedivisBackend
b = RedivisBackend(version="next")
print(b.describe())
print([t for t in b.list_tables() if sys.argv[1] in t])
