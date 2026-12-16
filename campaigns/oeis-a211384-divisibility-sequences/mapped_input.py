"""Pin read-only block mappings for the native routines' const pointer tables."""
import ctypes as ct
from mmap import ACCESS_READ, mmap
from weakref import finalize


# CPython Py_buffer (stable ABI since 3.11). ctypes.from_buffer requires
# writable memory, which would charge the entire copy-on-write view on Windows.
class _Buffer(ct.Structure):
    _fields_ = [('buf', ct.c_void_p), ('obj', ct.c_void_p),
                ('len', ct.c_ssize_t), ('itemsize', ct.c_ssize_t),
                ('readonly', ct.c_int), ('ndim', ct.c_int),
                ('format', ct.c_void_p), ('shape', ct.c_void_p),
                ('strides', ct.c_void_p), ('suboffsets', ct.c_void_p),
                ('internal', ct.c_void_p)]


_acquire = ct.pythonapi['PyObject_GetBuffer']
_acquire.argtypes = [ct.py_object, ct.POINTER(_Buffer), ct.c_int]
_acquire.restype = ct.c_int
_release = ct.pythonapi['PyBuffer_Release']
_release.argtypes = [ct.POINTER(_Buffer)]
_release.restype = None


def map_input(path, pointers, index):
    """Keep the exported buffer alive until the original ctypes table dies.

    The first 500 entries are immutable. Any snapshot using their addresses
    must keep the original table alive for the duration of the native call.
    """
    with path.open('rb') as src:
        data = mmap(src.fileno(), 0, access=ACCESS_READ)
    view = _Buffer()
    _acquire(data, ct.byref(view), 0)  # PyBUF_SIMPLE owns a reference to data.
    finalize(pointers, _release, ct.byref(view))
    if not view.readonly or view.len != len(data) or not view.buf:
        raise BufferError('Expected a contiguous read-only input block')
    pointers[index] = view.buf
    return data
