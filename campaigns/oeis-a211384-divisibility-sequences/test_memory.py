"""Small offline controls for memory checks and the native pointer table."""
import ctypes as ct
import gc
from datetime import datetime, timezone
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import memory_guard as guard
from mapped_input import map_input
import stream


class TestMemory(unittest.TestCase):
    def test_reserves(self):
        for extra in (0, 500_000_000):
            ram = guard.RAM_RESERVE + extra
            commit = guard.COMMIT_RESERVE + extra
            with patch.object(guard, 'headroom', return_value=(ram, commit)):
                guard.check_memory(extra)
            for sample in ((ram - 1, commit), (ram, commit - 1)):
                with patch.object(guard, 'headroom', return_value=sample):
                    with self.assertRaisesRegex(MemoryError, 'commit headroom'):
                        guard.check_memory(extra)

    @unittest.skipUnless(sys.platform == 'win32', 'Windows counters')
    def test_windows_counters(self):
        ram, commit = guard.headroom()
        self.assertGreaterEqual(ram, 0)
        self.assertIsInstance(commit, int)

    def test_stop_before_block_preserves_checkpoint(self):
        # The initial check succeeds. Allocating the next output would
        # consume the reserve. No native code or real ledger is needed.
        with TemporaryDirectory() as tmp:
            ledger = Path(tmp) / 'stream.jsonl'
            saved = b'{"end":268600000,"jumps":[],"powers":[],"last":"01"}\n'
            ledger.write_bytes(saved)
            with (patch.object(stream, 'LEDGER', ledger),
                  patch.object(stream, 'WORK', Path(tmp)),
                  patch.object(stream, 'Operands') as operands,
                  patch.object(stream, 'prime_powers', return_value={}),
                  patch.object(guard, 'headroom', return_value=(32 * guard.GIB, guard.COMMIT_RESERVE))):
                worker = operands.return_value
                worker.snapshot.return_value = (None, [], 0, 0)
                with self.assertRaises(MemoryError):
                    stream.main('stream', 2687, datetime.max.replace(tzinfo=timezone.utc), None)
                worker.snapshot.assert_called_once_with(2686)
                worker.lib.replay.assert_not_called()
            self.assertEqual(ledger.read_bytes(), saved)

    def test_read_only_mapping(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'sample.bin'
            expected = bytes(range(256))
            path.write_bytes(expected)
            pointers = (ct.c_void_p * 2)()
            block = map_input(path, pointers, 1)
            self.assertTrue(memoryview(block).readonly)
            with self.assertRaises(TypeError):
                block[0] = 1
            with self.assertRaises(BufferError):
                block.close()
            gc.collect()
            self.assertEqual(ct.string_at(pointers[1], len(block)), expected)
            del pointers
            gc.collect()
            block.close()
            self.assertEqual(path.read_bytes(), expected)


if __name__ == '__main__':
    unittest.main()
