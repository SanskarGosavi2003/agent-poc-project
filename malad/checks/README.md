# Malad checks

First version: driving only (step 1). Bumps, people, and the picture review follow.

- Every connected road edge longer than 12 m was driven: 17,228 of 17,228, once with a clear road and once with parked vehicles.
- Coordinates are metres, x east, z south. Severity 3 is worst.

| kind | sev 3 | sev 2 | sev 1 |
|---|---|---|---|
| no-clear-line | 0 | 1 | 12 |
| stuck-building | 2 | 103 | 73 |
| stuck-compound | 2 | 0 | 8 |
| stuck-loop | 0 | 17 | 5 |
| stuck-parked | 3 | 40 | 63 |
