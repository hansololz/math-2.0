# A351871 verification guide

Read [report.md](report.md) first. All files are local Windows campaign artifacts. The verified environment used project Python 3.15.2, SymPy 1.14.0, Z3 5.5.0, Lean 4.36.0 and the installed .NET compiler via Windows PowerShell. Do not use Python optimization flags. Several checks rely on assertions. No network request or installation is part of the mathematical reproductions.

## Native checks from C:\Users\david\math-2.0

    .\lab.cmd List
    .\lab.cmd Run oeis-a351871
    .\lab.cmd Verify oeis-a351871

Run invokes check.py for initial controls, not the long searches. Verify checks [Proof.lean](Proof.lean). Confirm successful exit, then compare the ten names and axiom lists to [lean-report.txt](lean-report.txt). Compare the actual statements with Section 3 of the report. The initial sandbox Lake.olean access failure prevented test completion until an approved external launcher invocation. A failed invocation is not verification.

## Compact checks

From the project root enter the campaign once and then run the listed commands in that folder. Use a fresh PowerShell session for the sequence below if necessary.

    Set-Location .\problems\oeis-a351871
    $py='..\..\.local\venv\Scripts\python.exe'
    $tests=@('last_checks.py','proof_checks.py','zcheck.py','envelope_check.py','period_audit.py','batch_order.py','batch.py 0 32 41 0 1 1','batch.py 1 32 40 124790036000 151 1','replay.py 0 49 60 0 1','replay.py 1 51 70 124790035111 1','formulas.py')
    foreach ($entry in $tests) {
        $a=$entry.Split(' ')
        & $py @a
        if ($LASTEXITCODE -ne 0) { throw $entry }
    }

Compare to [compact_replay.txt](compact_replay.txt). Timing fields will vary. These commands read saved output where needed. They check explicit witnesses, totals, the rational high-sum certificate, local symbolic implications, the order of the modular obstruction, small blocks by two different packed computations against direct multiplication and the 15000-step formula comparisons. They do not repeat the long searches.

## Independent checks and expensive reproductions

From the campaign folder with the project interpreter configured as above, run each selected command separately. Inspect exit status and the final output line. Some timed search harnesses can exit normally after a partial range. Existing logs should be retained before any rerun that writes to a fixed filename.

| Scope | Command or detailed instructions | Completion evidence |
|---|---|---|
| Mixed starting grid | & $py grid_audit.py | [grid_audit.txt](grid_audit.txt) |
| Odd direct controls | & $py peaks_check.py | Compare the two small ranges in [log.md](log.md) and the raw totals. |
| Mixed and odd heights | [peaks.md](peaks.md) | [peaks](peaks.txt), [auditodd](auditodd.txt), [boundedcycles](boundedcycles.txt), [auditmarks](auditmarks.txt) |
| Large-scale exclusions | & $py audit_tight.py | [199 checked pairs](audit_tight.txt) |
| Finite scale partition | & $py rebuild_windows.py | [row-by-row checks](rebuild_windows.txt) |
| Residual trajectories | [scale.md](scale.md) | [first](tailwindows.txt) and [second](replayresidual.txt) |
| Low sums | & $py low_weight_audit.py | [all 12497500](low_weight_audit.txt) |
| Short periods | [short.md](short.md) | [mixed](certificate0.txt), [odd through 11](certificate1.txt), [odd 12](strips_odd.txt), [segment example](segment0.txt) |
| Gcd words | [neutral.md](neutral.md) | [audit](audit.txt) and [mixed](neutral_mixed.txt) |
| Slopes and resets | [slopes.md](slopes.md) | [compact](compact.txt), [long](longcorrect.txt), [final](ray_fast.txt) |
| (1,1) modular products | [tail.md](tail.md) | [batch 0](batch0.txt), [batch 1](batch1.txt), [replay 0](replay0.txt), [replay 1](replay1.txt) |
| Post-hit gcds | & $py after_audit.py | [15000 verified](after_audit.txt) |

The large product computations require substantial memory. Run them sequentially. Some Windows PowerShell redirected files use UTF-16LE with a BOM. Preserve line endings for the hashes in [windows.sha256](windows.sha256). If todo.txt is absent, forward_scale.py recreates it from windows2.txt. It is a roughly 289 MB disposable intermediate. The inventory covers the campaign's top-level files and excludes interpreter caches. Incomplete experimental logs are retained as records of attempts.

The final exact first-entry check uses grid_transient.py. See [transient output](grid_transient.txt) and the final section of [peaks.md](peaks.md). For a read-only check of the integrity manifest, run the project interpreter on inventory.py without arguments.
