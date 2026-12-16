# Resume A211384

The user requested a 12-hour run, starting 2026-12-15T19:38:06Z and ending
2026-12-16T07:38:06Z. The full 43200 seconds elapsed. The desk confirmed
release at 07:37:54 UTC. Sleep prevention is inactive and no research
jobs remain. See the [last log entry](log.md). No submission or publication.

## Current results

The [problem summary](problem.md) distinguishes the open goal from the
partial proofs. The exact recurrence was checked through 100000000 with
only the two expected composite jumps. The H3 hypotheses never all held
in that range. See [power-transfer.md](power-transfer.md) for the simpler
equivalent statement of H3 and the exponent exclusions, [smooth.md](smooth.md)
for infinite families and the limits of the gcd test, and [queue.md](queue.md)
for the next proof questions.

## Restart

Check the public tracker and pending work first. Run these from the
project root in a fresh shell with the [project resource limits](reproduce.md).

```powershell
.\lab.cmd List
.\lab.cmd Run oeis-a211384
$dir = 'campaigns/oeis-a211384-divisibility-sequences'
$py = '.\.local\venv\Scripts\python.exe'
& $py "$dir/check_records.py"
& $py "$dir/check_obstruction.py"
.\lab.cmd Verify oeis-a211384
```

The local proof uses Lean 4.36.0. Its 46 printed axiom reports contain
only subsets of propext, Classical.choice and Quot.sound. The tracker
pins 4.33.1 upstream. Neither the root nor H3 was proved.

The ignored local cache in `.local/a211384-run/table` holds about 27.6 GB
of generated data for reuse. Cleanup was blocked by automatic review.
On this workspace, `archive.py` compares the two completed manifests,
and `check_obstruction.py --table` rechecks the two hard powers.
No fresh computation of the entire sequence is needed to resume proof
work. See [reproduce.md](reproduce.md) for the full replay in a separate
workspace and the short checks that use only archived results.

The operation deadlines in older log entries and in `extend.ps1` belong
to this session. They do not authorize a new run or another claim.
