"""Cooperative memory checks for the Windows block workers."""
import ctypes as ct
from sys import platform

GIB = 1 << 30
RAM_RESERVE = 6 * GIB
COMMIT_RESERVE = 8 * GIB


class _PerformanceInfo(ct.Structure):
    # PERFORMANCE_INFORMATION, in pages except for PageSize and counts.
    _fields_ = [('cb', ct.c_uint32)] + [
        (name, ct.c_size_t) for name in (
            'CommitTotal', 'CommitLimit', 'CommitPeak', 'PhysicalTotal',
            'PhysicalAvailable', 'SystemCache', 'KernelTotal', 'KernelPaged',
            'KernelNonpaged', 'PageSize')
    ] + [(name, ct.c_uint32) for name in ('HandleCount', 'ProcessCount', 'ThreadCount')]


if platform == 'win32':
    _query = ct.WinDLL('psapi', use_last_error=True).GetPerformanceInfo
    _query.argtypes = [ct.POINTER(_PerformanceInfo), ct.c_uint32]
    _query.restype = ct.c_int


def headroom():
    if platform != 'win32':
        # Keep the existing physical check for non-Windows reproductions.
        import psutil
        return psutil.virtual_memory().available, None
    info = _PerformanceInfo()
    if not _query(ct.byref(info), ct.sizeof(info)):
        raise ct.WinError(ct.get_last_error())
    if not info.PageSize or not info.CommitLimit:
        raise RuntimeError('Invalid Windows memory counters')
    return (info.PhysicalAvailable * info.PageSize,
            (info.CommitLimit - info.CommitTotal) * info.PageSize)


def check_memory(extra=0):
    """Call before large allocations and between blocks, including on restart."""
    ram, commit = headroom()
    if ram < RAM_RESERVE + extra or (commit is not None and commit < COMMIT_RESERVE + extra):
        available = 'unknown' if commit is None else f'{commit / GIB:.2f} GiB'
        raise MemoryError(
            f'Stopping at memory check. Available RAM {ram / GIB:.2f} GiB, '
            f'commit headroom {available}. Need {(RAM_RESERVE + extra) / GIB:.2f} '
            f'and {(COMMIT_RESERVE + extra) / GIB:.2f} GiB respectively. '
            'Retry from the last completed checkpoint when memory is available.')
