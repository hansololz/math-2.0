# A351871 verification guide

## Checks for the 14 December 2026 continuation

For a single quick cross-check from the campaign folder, run the project Python on [continuation_check.py](continuation_check.py) and compare the [output](continuation_check.txt). It reads saved summaries, checks both positive periodic exceptions and replays all 30 constructed examples. Use the independent checks below for the underlying calculations.

See [continuation](continuation.md) for conclusions. All commands are run in Windows PowerShell from the project root, with the project interpreter, no optimization flags and no model or package downloads. On the observed 16-logical-processor host a mask of 3 selects processors 0 and 1. Use a fresh shell for the commands. The first five Python checks after inventory are compact. The last two are larger independent computations of the weighted graph bound.

    (Get-Process -Id $PID).ProcessorAffinity=3
    $env:OMP_NUM_THREADS='1'
    $env:OPENBLAS_NUM_THREADS='1'
    $env:MKL_NUM_THREADS='1'
    $py=(Resolve-Path .\.local\venv\Scripts\python.exe).Path
    Set-Location .\campaigns\oeis-a351871-gcd-recurrence
    foreach($test in @('inventory.py','scale13_audit.py','identity_audit.py','word_audit.py','cap_exit.py','long_control.py','cap_audit.py')){
        & $py $test
        if($LASTEXITCODE){throw $test}
    }
    & $py cap_count.py 715 3 14 550
    if($LASTEXITCODE){throw 'cap_count.py'}

| Argument | Expected evidence |
|---|---|
| [Scale](scale.md) | [CPU audit](scale13_audit.txt) gives 155402758544 window positions. It does not redo the full CUDA replay. For the two GPU runs see the last sections of the scale note. |
| [Backward branches](backward.md) | [Symbolic audit](identity_audit.txt) confirms particular identities and small modular controls only. |
| [Lattice](balanced.md) and [local criterion](words.md) | [Forward checks](word_audit.txt) agree with [inverse tests](local_words.txt). [Long controls](long_control.txt) include a 120-copy 18-step prefix. |
| [Mixed returns](cap.md) | [Modular exits](cap_exit.txt) cover 474 vertices. [Independent graph](cap_audit.txt) is acyclic after contraction, with 510759 vertices and longest path 395. |
| [Weighted count](cap.md) | [Upward-rounded computation](cap_count.txt) gives 996771798371 at step 321. The reverse graph with one final upward rounding gives 996771798140. Both are strictly below 10^12. |

Additional commands in the same folder reproduce the initial calculations.

    & $py cap_direct.py
    & $py -c "from cap_core import check; check(20,[5,11,13]); check(2,[5,7,11])"
    & $py local_words.py
    & $py balanced.py
    & $py balanced.py crt

The graph and word audits read original UTF-16 transcripts written with Windows PowerShell Tee-Object. The first graph transcript includes timing in its last field. The commands above are read-only on the transcripts. To regenerate them, preserve the originals and the encoding. Never treat an unfinished line in [raw trials](balanced.txt) as an exclusion of seeds.

No new theorem is being marked Lean-verified. The original [Proof.lean](Proof.lean) is unchanged. Its historical axiom report below pertains only to the older declarations. There is no need to run the optional local critique script to reproduce any mathematical claim.

## Prior campaign verification

Read [report.md](report.md) first. All files are local Windows campaign artifacts. The verified environment used project Python 3.15.2, SymPy 1.14.0, Z3 5.5.0, Lean 4.36.0 and the installed .NET compiler via Windows PowerShell. Do not use Python optimization flags. Several checks rely on assertions. No network request or installation is part of the mathematical reproductions.

## Native checks from C:\Users\david\math-2.0

    .\lab.cmd List
    .\lab.cmd Run oeis-a351871
    .\lab.cmd Verify oeis-a351871

Run invokes check.py for initial controls, not the long searches. Verify checks [Proof.lean](Proof.lean). Confirm successful exit, then compare the ten names and axiom lists to [lean-report.txt](lean-report.txt). Compare the actual statements with Section 3 of the report. The initial sandbox Lake.olean access failure prevented test completion until an approved external launcher invocation. A failed invocation is not verification.

## Compact checks

From the project root enter the campaign once and then run the listed commands in that folder. Use a fresh PowerShell session for the sequence below if necessary.

    Set-Location .\campaigns\oeis-a351871-gcd-recurrence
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
