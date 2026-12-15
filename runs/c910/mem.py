"""Chain 910: free and total physical memory on this Windows machine (standard library only)."""
import ctypes


class M(ctypes.Structure):
    _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong), ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong), ("ullTotalVirtual", ctypes.c_ulonglong),
                ("ullAvailVirtual", ctypes.c_ulonglong), ("sullAvailExtendedVirtual", ctypes.c_ulonglong)]


m = M()
m.dwLength = ctypes.sizeof(M)
ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
print(f"physical memory: {m.ullAvailPhys / 2**30:.2f} GB free of {m.ullTotalPhys / 2**30:.2f} GB ({m.dwMemoryLoad}% in use); "
      f"page file {m.ullAvailPageFile / 2**30:.2f} GB free of {m.ullTotalPageFile / 2**30:.2f} GB")
