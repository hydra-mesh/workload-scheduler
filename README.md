# workload-scheduler

Experimental workload distribution across browser workers. The
[device profiler](https://github.com/hydra-mesh/device-profiler) supplies initial
capacity estimates. The [scheduler](scripts/scheduler.mjs) updates each worker's
share using observed throughput for the current task.

## Run the prototype

With Node 24, run `npm ci` and `npm test`. The latter runs allocation tests
and replays the archived browser traces. The live experiment requires Linux,
three logical CPUs and Playwright browsers. See the [experiment guide](scripts/SCHEDULER.md)
for installation, usage and CPU selection.

The profiler is a development dependency pinned to the original experiment
revision. Only the live experiment needs it. The scheduler itself has no runtime
dependencies.

## Evidence

Two live experiments on one Linux VM compared eight batches per strategy
across Chromium, Firefox and Playwright WebKit. Each strategy processed the same
inputs. The second experiment rotated the logical CPUs.

| Workload | Fixed profile | Adaptive | Equal shares | Adaptive wins vs profile |
| --- | ---: | ---: | ---: | ---: |
| Matrix | 17.37 s | 14.44 s | 19.45 s | 21/24 |
| SHA-256 | 22.56 s | 17.73 s | 20.87 s | 16/24 |
| Gzip round trip and verification | 41.69 s | 29.58 s | 36.84 s | 20/24 |
| Total | 81.62 s | 61.75 s | 77.16 s | 57/72 |

Adaptation reduced total time by 24.3% on this workload mix. The slowest
relative result took 1.82 times the fixed-profile time. In a separate trace
replay, historical task medians beat adaptation for all three tasks. Results
do not establish performance across physical devices or networks.

- [Interactive report](results/scheduler.html) — download and open locally.
- [Raw runs, replay and analysis](results/) — run `python3 results/vergelijk.py`
  to reproduce [the combined figures](results/resultaten.txt).
- [Dutch notes](results/LEESMIJ.md) and [original experiment commit](https://github.com/hydra-mesh/device-profiler/commit/e4cc722a24fe17f933b9f168d3f0cfff53259ab2).

Generated runs go into the ignored `reports/` directory, separate from archived results.
