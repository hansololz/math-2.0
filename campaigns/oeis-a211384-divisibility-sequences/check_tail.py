"""Replay both halves and interrupted resumes in a disposable scratch table.

The first four blocks must exactly match the original full-table digests.
"""
from csv import DictReader
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from datetime import datetime

import scan
import confirm


def test():
    assert __debug__
    # The archived rows let this smoke test run even on a new checkout.
    archive = Path(__file__).resolve().with_name('verification.csv')
    with archive.open(encoding='ascii') as f:
        rows = DictReader(f)
        original = [{k: v if k == 'sha256' else json.loads(v)
                     for k,v in next(rows).items()} for _ in range(4)]
    scan.CACHE.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=scan.CACHE.parent, prefix='tail-test-') as name:
        scratch = Path(name)
        assert scratch.resolve().parent == scan.CACHE.parent.resolve()
        scan.CACHE = confirm.CACHE = scratch
        scan.MANIFEST = scratch/'blocks.jsonl'
        confirm.REPORT = scratch/'checked.jsonl'
        os.environ['A211384_KEEP'] = '2'
        end = datetime.fromisoformat(os.environ['A211384_UNTIL'])
        for b in (3,4):
            scan.run(b)
            confirm.check(b,end)
            scanned = [json.loads(line) for line in scan.MANIFEST.read_text().splitlines()]
            reports = [json.loads(line) for line in confirm.REPORT.read_text().splitlines()]
            assert len(scanned) == len(reports) == b
            assert len(list(scratch.glob('*.bin'))) == 2
            for i,row in enumerate(reports):
                for key,value in original[i].items():
                    assert scanned[i][key] == value
                    if key not in ('bits','bytes'):
                        assert row[key] == value
    print('Full-table, streamed and resumed runs agree through block 4.')


if __name__ == '__main__':
    test()
