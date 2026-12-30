# Dataset and recorded evidence

## Provenance

Existing results.csv generated for the stand-in-cell experiments in tests/run_50.py; see the README for the test limitations.

Source commit: `ac6712909011c5053374cabe6e76ce271cb72977`. The [manifest](data-manifest.json) records exact bytes, SHA-256 digests, and record counts. The source commit identifies where the files came from; it is not a claim that the original data collection is reproducible.

| File | Role | Records |
| --- | --- | ---: |
| `tests/results.csv` | Recorded stand-in-cell test outcomes | 150 |

## Verify locally

No network, API key, or model calls are required (Python 3.12).

```sh
python tools/verify_snapshot.py
python tools/check_dataset.py
python -m unittest discover -s tools -p 'test_verify_snapshot.py' -v
```

The integrity workflow executes these commands on pushes and pull requests. Scenario/seed keys are unique, with 50 recorded trials in each of the three scenarios.

## Interpretation

These 150 rows are recorded simulations, not physical robot trials or safety certification. A simulated collision count cannot certify physical clearance.

## Changes to evidence

Treat this snapshot as a versioned baseline. Do not overwrite recorded results to improve a metric. For a new collection or evaluation, record the upstream version, collection rules, split policy, configuration, seed where applicable, and metric definition. Use a new versioned location, add a separate manifest, and document the comparison and its limitations. Review any data or manifest changes together; a digest verifies identity, not accuracy or licensing.
