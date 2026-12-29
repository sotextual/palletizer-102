# Model janashelomi:palletizer-102:palletizer

Viam generic service (`rdk:service:generic`) that implements a configurable pick-and-place pattern in the Viam 102 simulated palletizing work cell. See the [project README](README.md) for the logic-harness results and limitations.

## Configuration

All four attributes are required:

| Name | Type | Meaning |
|---|---|---|
| `columns` | Positive whole number | Slots in each row, along the x axis |
| `rows` | Positive whole number | Rows in each layer, along the y axis |
| `layers` | Positive whole number | Stacked box layers |
| `box_height_mm` | Positive number | Height of each box, in millimeters |

The source uses a fixed 200 mm × 150 mm box footprint. Total slots are columns × rows × layers. Example attributes:

```json
{
  "columns": 2,
  "rows": 2,
  "layers": 2,
  "box_height_mm": 100
}
```

### Work-cell dependencies

| Resource name | API type | Required |
|---|---|---|
| `gripper-1` | Gripper | Yes |
| `pick-station` | Generic component | Yes |
| `pallet` | Generic component | Yes |
| `pack-sequencer` | World state store service | Yes |
| `builtin` | Motion service | Yes |
| `pallet-empty` | Sensor | No |
| `tray-dock` | Sensor | No |

These names are matched directly by the current Python implementation. The infeed `box-detect` sensor is not wired as a dependency in this revision.

## DoCommand

The generic service handles a JSON payload with a `command` string:

| Payload | Behavior |
|---|---|
| `{"command":"status"}` | Reports resolved resources and current packed count without motion. |
| `{"command":"pick"}` | Requests a pick from the infeed; returns a picked flag. |
| `{"command":"place"}` | Requests placement of the next box; returns its zero-based slot. |
| `{"command":"pack"}` | Clears recorded/displayed boxes and fills the configured pattern. Returns packed count. |
| `{"command":"autopack","max_boxes_to_pack":9}` | Packs up to the given count, swapping full trays as needed. Defaults to one pallet's capacity if omitted. |
| `{"command":"clear"}` | Clears the simulated transforms and packed state; resets the sequencer cursor. |

These payloads document current behavior against the simulated work cell. They are **not validated for physical robots**. The standalone test harness does not simulate real grasping, trajectory physics, hardware collision detection or network acknowledgement ambiguity.
