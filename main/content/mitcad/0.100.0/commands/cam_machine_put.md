{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_machine_put",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_machine_put.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_machine_put.json)

CAM: posts, machines and tool libraries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_machine_put.json)

## Native command JSON Schema

Puts a machine with its tool library into the design, replacing the machine of its id. Result: machine (its id). Its reference: model\_reference \{"command": "cam\_machine\_put"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_machine_put" ` | Yes |  |  |
| ` machine ` | ` object ` | Yes | The machine: id (letters, digits, \_ and -), machine \{name, controller (grbl, grblhal, reprapfirmware, millenniumos, mach3, mach4, linuxcnc, carvera, carvera\_air, estlcam, haas\_pre\_ngc, masso, richauto\_dsp, twotrees\_ttc6050, centroid), travel \{min, max\} (mm, machine coordinates), spindle \{min\_rpm, max\_rpm, spin\_up\_seconds, nose\_diameter, nose\_length, power\_kw\}, max\_feed, rapid\_feed (mm/min), max\_feed\_z (mm/min) and acceleration\_z (mm/s², times only) for a slower Z axis (left out: as max\_feed and acceleration; not on a lathe), rigidity (router, small, medium, heavy: the speeds and feeds calculator's cut sizes), zones, tool\_changer, park, table (optional, drawn in the simulation only: \{kind t\_slot with slots, pitch, width; or grid\_plate with pitch, first \[x, y\], hole\_diameter, counterbore \[diameter, depth\]; or bed; size \[x, y, thickness\], position \[x, y, z\] of its top front left corner in machine coordinates\}), lathe\}, tools \{tools\} (model\_reference \{"section": "CAM: setups, operations and machines"\}). A lathe has lathe \{turret\_stations (1 to 99), chuck\_diameter, chuck\_length (mm), axes\} and a turning controller (fanuc\_turning, linuxcnc\_turning, linuxcnc\_turning\_t\_station\_offset, linuxcnc\_turning\_t\_offset\_station; cam\_dialects lists them with lathe true); its travel and zones are in the lathe's axes: X the distance from the spindle axis (a radius, Y unused), Z along the spindle (model\_reference \{"section": "CAM: turning on a lathe"\}) |  |


### Structure: ` machine `

- ` id ` — ` string ` (required in this object): pattern: ` "^[A-Za-z0-9_-]{1,64}$" `
- ` machine ` — ` object ` (required in this object)
- ` origin ` — ` object `
- ` tools ` — ` object `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_machine_put",
    "machine": {
      "id": "router",
      "machine": {
        "controller": "grbl",
        "max_feed": 5000,
        "name": "Router",
        "rapid_feed": 8000,
        "spindle": {
          "max_rpm": 24000,
          "min_rpm": 8000,
          "nose_diameter": 52,
          "nose_length": 60
        },
        "travel": {
          "max": [
            800,
            600,
            0
          ],
          "min": [
            0,
            0,
            -80
          ]
        }
      }
    }
  },
  {
    "cmd": "cam_machine_put",
    "machine": {
      "id": "lathe",
      "machine": {
        "controller": "fanuc_turning",
        "lathe": {
          "chuck_diameter": 160,
          "chuck_length": 50,
          "turret_stations": 12
        },
        "max_feed": 5000,
        "name": "Lathe",
        "rapid_feed": 20000,
        "spindle": {
          "max_rpm": 3000,
          "min_rpm": 50,
          "nose_diameter": 0,
          "nose_length": 0
        },
        "travel": {
          "max": [
            150,
            0,
            200
          ],
          "min": [
            -5,
            0,
            -300
          ]
        }
      }
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Puts a machine with its tool library into the design, replacing the machine of its id. Result: machine (its id). Its reference: model_reference {\"command\": \"cam_machine_put\"}.",
  "examples": [
    {
      "cmd": "cam_machine_put",
      "machine": {
        "id": "router",
        "machine": {
          "controller": "grbl",
          "max_feed": 5000,
          "name": "Router",
          "rapid_feed": 8000,
          "spindle": {
            "max_rpm": 24000,
            "min_rpm": 8000,
            "nose_diameter": 52,
            "nose_length": 60
          },
          "travel": {
            "max": [
              800,
              600,
              0
            ],
            "min": [
              0,
              0,
              -80
            ]
          }
        }
      }
    },
    {
      "cmd": "cam_machine_put",
      "machine": {
        "id": "lathe",
        "machine": {
          "controller": "fanuc_turning",
          "lathe": {
            "chuck_diameter": 160,
            "chuck_length": 50,
            "turret_stations": 12
          },
          "max_feed": 5000,
          "name": "Lathe",
          "rapid_feed": 20000,
          "spindle": {
            "max_rpm": 3000,
            "min_rpm": 50,
            "nose_diameter": 0,
            "nose_length": 0
          },
          "travel": {
            "max": [
              150,
              0,
              200
            ],
            "min": [
              -5,
              0,
              -300
            ]
          }
        }
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_machine_put"
    },
    "machine": {
      "description": "The machine: id (letters, digits, _ and -), machine {name, controller (grbl, grblhal, reprapfirmware, millenniumos, mach3, mach4, linuxcnc, carvera, carvera_air, estlcam, haas_pre_ngc, masso, richauto_dsp, twotrees_ttc6050, centroid), travel {min, max} (mm, machine coordinates), spindle {min_rpm, max_rpm, spin_up_seconds, nose_diameter, nose_length, power_kw}, max_feed, rapid_feed (mm/min), max_feed_z (mm/min) and acceleration_z (mm/s², times only) for a slower Z axis (left out: as max_feed and acceleration; not on a lathe), rigidity (router, small, medium, heavy: the speeds and feeds calculator's cut sizes), zones, tool_changer, park, table (optional, drawn in the simulation only: {kind t_slot with slots, pitch, width; or grid_plate with pitch, first [x, y], hole_diameter, counterbore [diameter, depth]; or bed; size [x, y, thickness], position [x, y, z] of its top front left corner in machine coordinates}), lathe}, tools {tools} (model_reference {\"section\": \"CAM: setups, operations and machines\"}). A lathe has lathe {turret_stations (1 to 99), chuck_diameter, chuck_length (mm), axes} and a turning controller (fanuc_turning, linuxcnc_turning, linuxcnc_turning_t_station_offset, linuxcnc_turning_t_offset_station; cam_dialects lists them with lathe true); its travel and zones are in the lathe's axes: X the distance from the spindle axis (a radius, Y unused), Z along the spindle (model_reference {\"section\": \"CAM: turning on a lathe\"})",
      "properties": {
        "id": {
          "pattern": "^[A-Za-z0-9_-]{1,64}$",
          "type": "string"
        },
        "machine": {
          "type": "object"
        },
        "origin": {
          "type": "object"
        },
        "tools": {
          "type": "object"
        }
      },
      "required": [
        "id",
        "machine"
      ],
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "machine"
  ],
  "title": "cam_machine_put",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

CAM: posts, machines and tool libraries

| Command | Fields | Result |
|---|---|---|
| `cam_machine_put` | `machine`: `{id (letters, digits, _ and -), machine: {name, controller, travel {min, max} (mm, machine coordinates), spindle {min_rpm, max_rpm, spin_up_seconds, nose_diameter, nose_length, power_kw}, max_feed, rapid_feed (mm/min), max_feed_z (mm/min) and acceleration_z (mm/s², the times only) of a mill or a router whose Z axis is slower (left out: as max_feed and acceleration; above zero, refused on a lathe), rigidity (router, small, medium, heavy: the cut sizes of the speeds and feeds calculator), zones, tool_changer, park, table (drawn in the simulation only: a `t_slot` table with slots, pitch, width; a `grid_plate` with pitch, first [x, y], hole_diameter, counterbore [diameter, depth]; or a `bed`; its size [x, y, thickness] and the position [x, y, z] of its top front left corner in machine coordinates), lathe}, tools: {tools}, origin}`. `controller` a milling dialect's id (grbl, grblhal, reprapfirmware, millenniumos, mach3, mach4, linuxcnc, carvera, carvera_air, estlcam, haas_pre_ngc, masso, richauto_dsp, twotrees_ttc6050, centroid), on a lathe a turning dialect's ([CAM: turning on a lathe](#cam-turning-on-a-lathe)), or a post of your own `my:<id>`, taken whether or not the design keeps that post (posting refuses it then) | `{"machine": id}`; replaces the machine of its id; undo `Set CAM Machine`. Refused: a controller MitCad does not write for ("The machine Router has a controller MitCad does not write for."), a dialect of the other kind of machine ("The machine Router is a milling machine; Fanuc (turning) writes for lathes.", "The lathe Lathe needs a lathe controller; grbl writes for milling machines."), two tools of one number. A design file's machine whose controller MitCad does not write for (a design made in another build) is read and kept as it is: the design opens with its setups and toolpaths, and `cam_post` refuses in words |

### CAM: turning on a lathe > Lathe machines

A lathe is a machine (`cam_machine_put`) with `"lathe":
{"turret_stations", "chuck_diameter", "chuck_length", "axes",
"change_g30", "mill_turn", "sub_spindle", "turret_body",
"station_bodies"}` and a turning dialect as its `controller`:
`fanuc_turning`, `linuxcnc_turning`, `linuxcnc_turning_t_station_offset`
or `linuxcnc_turning_t_offset_station` ([CAM: lathe posts](#cam-lathe-posts)).
`turret_stations` is 12 when left out; `chuck_diameter` and
`chuck_length` (how far the jaws reach out along Z from the face they
grip at) are checked as a zone where the setup's `placement` puts them.
`cam_dialects` lists the turning dialects with `"lathe": true`. A milling
dialect on a lathe is refused, as a turning dialect on a mill is, in words
that name the kind the dialect writes for ("The machine Router is a
milling machine; LinuxCNC (turning) writes for lathes.").

## CAM: a lathe tool's own offset number

- **`cam_tool_put`** and the tools of **`cam_machine_put`** take `offset`
  (an integer, 1 to 99) on a lathe tool (`turning`, `boring`, `grooving`,
  `parting`, `threading`); left out, the tool takes its station's number.
  It is kept and saved with the tool (`"offset": 13` in the tool as
  `cam_machines` lists it, none when left out) and shown by
  `cam_tool_shape` as `cam_tool_put` would keep it.

## CAM: live tools on a lathe's C axis

- **The lathe** (`cam_machine_put`): `"lathe": {"axes": {"c": true,
  "live_tools": true}, "mill_turn": {...}}`. `mill_turn` (each field the
  default when left out, the whole left out of the file when all are)
  holds the live spindle's `live_min_rpm` (0) and `live_max_rpm` (6000)
  and the builder's codes, one block each: `c_axis_on` (`["M154", "G28
  H0."]`, a list), `c_axis_off` (`["M155"]`), `c_clamp` (`M14`),
  `c_unclamp` (`M15`), `live_cw` (`M133 P{rpm}`), `live_ccw` (`M134
  P{rpm}`), `live_stop` (`M135`); `{rpm}` (the live tool's speed) is the
  only name filled in, in the live spindle's blocks. The Y axis, the B
  head and the sub-spindle add codes of their own (their sections).

## CAM: the Y axis and the B head on a lathe

- **The lathe** (`cam_machine_put`): the travel's Y minimum and maximum
  are the Y axis's. `mill_turn` adds, each its default when left out:
  `b_clamp` (`M107`), `b_unclamp` (`M108`).

## CAM: the sub-spindle

**The lathe** (`cam_machine_put`):

- `mill_turn` adds, each its default when left out: `sub_axis` (`A`; `B`
  without a B head, or `E`), `sync_on` (`M213`), `sync_off` (`M212`),
  `sub_chuck_close` (`M78`), `sub_chuck_open` (`M79`), `main_chuck_open`
  (`M69`), `sub_cw` (`M203`), `sub_ccw` (`M204`), `sub_stop` (`M205`); the
  sub-spindle's C axis: `sub_c_axis_on` (one to eight blocks, `["M254",
  "G28 H0."]`), `sub_c_axis_off` (`["M255"]`), `sub_c_clamp` (`M114`),
  `sub_c_unclamp` (`M115`); and `sub_mirror_z_only` (false: [A sub-spindle
  control mirroring Z](#a-sub-spindle-control-mirroring-z)).

- `sub_spindle` (left out at its defaults): `min_rpm`, `max_rpm` (0: the
  main spindle's range), `travel` `[lowest, highest]` (the machine Z of
  its jaws' face; none: not checked), `chuck_diameter`, and its body and
  zones ([The sub-spindle's body and its moving
  zones](#the-sub-spindles-body-and-its-moving-zones)).

- Refused in words: "The sub-spindle's travel must run from its lowest Z
  up to its highest.", "The sub-spindle's C axis needs one to eight blocks
  that switch it on.", "The sub-spindle's speeds must run from a minimum
  up to a maximum, or be left at zero." and the like.

### CAM: the sub-spindle > The sub-spindle's body and its moving zones

- **The lathe** (`cam_machine_put`): `sub_spindle` takes, each left out at
  its default: `chuck_length` (how far its chuck reaches back from its
  jaws' face; 0: without end), `housing_diameter` and `housing_length`
  (its housing, a cylinder from the chuck's back; a diameter of 0: none, a
  length of 0: without end), `profile` (left out when empty: `[[z,
  diameter], …]`, z from its jaws' face (negative: a nose in front of it),
  in order along z, two points at one z a step: a revolved body of its own
  beside the chuck and the housing, from its first z to its last), `park`
  (the machine Z of its jaws' face while the main spindle cuts alone;
  none: the highest end of its `travel`, and with neither those
  operations are not checked against it) and `zones` (`[{name, bounds:
  {min, max}}]`, as the machine's: boxes moving with it, X the machine's,
  Z measured from its jaws' face, positive away from the main spindle;
  their Y is checked on a lathe with a Y axis only). Refused in words:
  "The sub-spindle's chuck length and its housing's size must be zero or
  more.", "Where the sub-spindle waits must be a machine Z of its jaws'
  face.", "A zone that moves with the sub-spindle needs a name and bounds
  from a minimum up to a maximum.", "The sub-spindle's profile needs two
  or more points in order along Z, each with a diameter of zero or more."

## CAM: turret and zones in the lathe check

- **The lathe** (`cam_machine_put`): `turret_body` (left out when none):
  the turret's body round the tool, `{x: [lowest, highest], z: [lowest,
  highest]}` from the tool's controlled point, X along the machine's X (a
  radius, positive away from the spindle axis), Z along its Z (positive
  away from the main spindle). `station_bodies` (left out when empty):
  `[{station, x: [lowest, highest], z: [lowest, highest]}, …]`, the
  turret's body round the tools at one station, in place of `turret_body`
  for them. Refused in words: "The turret's body needs X and Z from the
  tool, each from a lowest up to a highest.", "A station's turret body
  needs a station on the turret, each station once."

### CAM: lathe posts > A lathe's tool change position by G30

```json
{"cmd": "cam_machine_put", "machine": {"id": "lathe", "machine": {
  "controller": "fanuc_turning",
  "lathe": {"turret_stations": 8, "chuck_diameter": 160, "chuck_length": 50,
            "change_g30": true}}}}
```

## CAM: Copies of operations and setups

| Command | Fields | Result |
|---|---|---|
| `cam_operations_paste` | `setup` (the setup the copies go into), `operations` (ids of this design's operations) or `copied` (another design's operations, each whole as that design's `cam_operations` gives it), `index` (the first copy's place; last when left out), `machine` (put into the design first, as `cam_machine_put` puts it) | `{setup, operations, follows_none, needs_picks, needs_tabs, left_out, patterns_left_out}`; undo `Paste CAM Operations` |
| `cam_setup_paste` | `setup` (a setup of this design) or `copied` (another design's, whole as that design's `cam_setups` gives it), `name` (the copy's; the next free one when left out), `machine` | The same, `setup` the copy's id; the copy is the last setup; undo `Paste CAM Setup` |
