# Palletizer 102

A Python [Viam](https://www.viam.com/) generic service for a **simulated robotic palletizing work cell**. This educational Viam 102 project takes boxes from a pick station, computes a configurable packing pattern, and places each box on a pallet. It also demonstrates retry handling, obstacle geometry and a tray-swapping loop.

**Status:** working palletizing logic with a recorded stand-in-cell test suite; not a hardware-validated or production-certified robot controller.

## What it implements

- Configurable rows, columns, layers and box height; a centered rectangular grid determines each placement.
- Pick, place, pack and autopack operations through Viam's generic service API.
- Clearance above placed boxes and obstacle geometry passed to Viam's motion service.
- Bounded RPC retries, including gripper grab/open calls, for transient exceptions.
- Optional pallet and tray-dock sensing; the box-detect sensor is not currently enabled.
- Simulated visual box transforms plus a tray-reset path when a pallet is full.

## Module and configuration

The registered model is `janashelomi:palletizer-102:palletizer` (`rdk:service:generic`). It expects the Viam 102 simulated work-cell resources, including `gripper-1`, `pick-station`, `pallet`, `pack-sequencer` and the `builtin` motion service. `pallet-empty` and `tray-dock` are optional.

The [model reference](janashelomi_palletizer-102_palletizer.md) lists the actual configuration attributes, commands and dependencies. See `meta.json` for the module manifest; the Viam registry visibility in that manifest is private.

For example, the test suite uses a 2 × 2 × 2 pattern with 100 mm box height and eight slots.

## Reproduce the logic-only test

Requires Python 3.10+ and the pinned Viam Python SDK in `requirements.txt`. These commands run the simulated stand-in, not a robot or Viam server.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python tests/run_50.py .
```

The harness runs 50 deterministic seeds in each condition, then a separate nine-box autopack check. Each run prints the path to a fresh `tests/results-<unique>.csv`. Earlier runs and the committed `tests/results.csv` stay intact. Run `python -m unittest discover -s tests -v` to check this behavior in a temporary directory. The module's Viam packaging scripts are `setup.sh` and `build.sh`.

## Recorded test results

The committed [CSV](tests/results.csv) and [test harness](tests/run_50.py) record 150 trials of eight-box pallets, including an intentional-error control.

| Condition | Full pallets within tolerance | Correct boxes | Simulated overlap detections |
|---|---:|---:|---:|
| Normal stand-in cell | 50/50 | 400/400 | 0 |
| 1% simulated call-drop probability | 50/50 | 400/400 | 0 |
| Placement intentionally shifted by 5 mm | 0/50 | 0/400 | 0 |

A correct placement is within 1 mm of the expected x, y and z coordinates. In the call-drop condition, 45 of 50 recorded trials experienced at least one dropped call. The intentional-error control shows the checker rejects the known geometric perturbation; it is not a physical accuracy test.

**Verification note (Dec 28, 2026):** an AI-assisted documentation audit independently parsed the Python source and test harness and recalculated these totals from the committed CSV. The Viam SDK was unavailable in the audit environment, so the end-to-end test was not rerun. The nine-box autopack check is included in the harness but does not have a separately recorded result in the CSV.

## Limitations and next steps

The stand-in cell moves exactly where instructed and uses simplified collision checks. It has no physics, robot calibration, grip-force feedback or real network/hardware. The dropped-call injection simulates failures before execution; it does not establish safe retries when an action executes but its acknowledgement is lost. No real grasping, movement accuracy or collision-free operation is claimed.

Next milestones: reproduce the tests in a pinned environment, record the autopack result in a machine-readable report, test ambiguous RPC outcomes and verify the simulated Viam work-cell integration. Treat physical deployment as a separate safety and validation project.

## Source layout

- `src/models/palletizer.py` — Viam service model and motion/packing logic.
- `src/main.py` — module entry point.
- `tests/run_50.py` — deterministic logic-check harness and intentional-error control.
- `tests/results.csv` — recorded trial-level results.
- `meta.json`, `setup.sh`, `build.sh` — packaging and module metadata.
