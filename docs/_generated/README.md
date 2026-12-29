# Generated gate timings

Use `./run.sh bench --render` to regenerate [gate-timings.md](gate-timings.md)
offline. Both `./run.sh docs` and `./run.sh bench --check` compare the complete
file with the render from the current gate definitions and these inputs.

| File | Origin |
| --- | --- |
| [gate-baseline.json](gate-baseline.json) | One-time pre-gate measurement, including setup costs. The benchmark preserves it. |
| [gate-measurements.json](gate-measurements.json) | After measurements. The initial values, host and date were extracted from the 2026-11-12 timing page. The original cache state is unverified, so `gnn_cold_requested` is `null`. |

An authorized `./run.sh bench` measures every arm and refreshes the second
receipt and the page. `./run.sh bench --cold` also requests a GNN environment
rebuild. That flag says nothing about the pip wheel cache. Both measurement
commands require the full gate prerequisites and can use the network.

Preserve historical measurements until a real run completes. A successful
render check establishes consistency with the recorded inputs only.
