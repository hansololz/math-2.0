# Start the 38-square packing problem

Prepared 2026-12-14. No timed research session has started. Read the [statement](problem.md), [log](log.md) and [formal goal](Proof.lean). Check for new layouts and pending proofs first.

## Reproduce the starting checks

From the project root in a dedicated PowerShell shell, use two of this machine's 16 logical processors.

    (Get-Process -Id $PID).ProcessorAffinity=3
    $env:LEAN_NUM_THREADS='2'
    .\lab.cmd Run mse-2049089
    .\lab.cmd Verify mse-2049089

The default [checker](check.py) validates [Vol Case's 37-piece example](volcase-37.csv). It should report missing side 11 and unused area 146. Verify only prints the local proposition.

## First experiment

1. On an integer grid, score all possible positions for side 11 by the total area of the existing squares they intersect. Use strict interior overlap. Touching is legal.
2. Try the cheapest positions first. Keep the new square fixed, free the intersecting squares and ask Z3 to place those squares around the fixed ones using the four alternatives in [problem.md](problem.md). If that fails, progressively free neighboring pieces. Record the fixed set and distinguish solver timeouts from infeasibility.
3. A negative result applies only to those fixed positions. For a different approach, search for sides 2 through 38 using horizontal and vertical ordering constraints, then insert side 1 into a free unit cell.

## Check a proposed solution

Keep the reference data unchanged. Write a separate candidate.csv with header side,x,y and one row for each integer side 1 through 38. Coordinates are integers measured from the lower-left corner. Run from the project root.

    .\.local\venv\Scripts\python.exe campaigns/mse-2049089-square-packing/check.py campaigns/mse-2049089-square-packing/candidate.csv

An explicit path always requests a full solution. The checker tests exact side coverage, containment and all 703 unordered pairs. Expect 25 unused square units for a passing layout. Independently replay via unit-cell occupancy before translating the witness to Lean. The checker alone cannot certify a formal proof.
