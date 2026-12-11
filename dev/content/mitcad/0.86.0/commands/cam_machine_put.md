{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_machine_put",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/cam_machine_put.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/cam_machine_put.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/cam_machine_put.json)

## Native command JSON Schema

Puts a machine with its tool library into the design, replacing the machine of its id. Result: machine (its id). Its reference: model\_reference \{"command": "cam\_machine\_put"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_machine_put" ` | Yes |  |  |
| ` machine ` | ` object ` | Yes | The machine: id (letters, digits, \_ and -), machine \{name, controller (grbl, grblhal, reprapfirmware, millenniumos, mach3, mach4, linuxcnc, carvera, carvera\_air, estlcam, haas\_pre\_ngc), travel \{min, max\} (mm, machine coordinates), spindle \{min\_rpm, max\_rpm, spin\_up\_seconds, nose\_diameter, nose\_length, power\_kw\}, max\_feed, rapid\_feed (mm/min), rigidity (router, small, medium, heavy: the speeds and feeds calculator's cut sizes), zones, tool\_changer, park, lathe\}, tools \{tools\} (model\_reference \{"section": "CAM: setups, operations and machines"\}). A lathe has lathe \{turret\_stations (1 to 99), chuck\_diameter, chuck\_length (mm), axes\} and a turning controller (fanuc\_turning, linuxcnc\_turning, linuxcnc\_turning\_t\_station\_offset, linuxcnc\_turning\_t\_offset\_station; cam\_dialects lists them with lathe true); its travel and zones are in the lathe's axes: X the distance from the spindle axis (a radius, Y unused), Z along the spindle (model\_reference \{"section": "CAM: turning on a lathe"\}) |  |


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
      "description": "The machine: id (letters, digits, _ and -), machine {name, controller (grbl, grblhal, reprapfirmware, millenniumos, mach3, mach4, linuxcnc, carvera, carvera_air, estlcam, haas_pre_ngc), travel {min, max} (mm, machine coordinates), spindle {min_rpm, max_rpm, spin_up_seconds, nose_diameter, nose_length, power_kw}, max_feed, rapid_feed (mm/min), rigidity (router, small, medium, heavy: the speeds and feeds calculator's cut sizes), zones, tool_changer, park, lathe}, tools {tools} (model_reference {\"section\": \"CAM: setups, operations and machines\"}). A lathe has lathe {turret_stations (1 to 99), chuck_diameter, chuck_length (mm), axes} and a turning controller (fanuc_turning, linuxcnc_turning, linuxcnc_turning_t_station_offset, linuxcnc_turning_t_offset_station; cam_dialects lists them with lathe true); its travel and zones are in the lathe's axes: X the distance from the spindle axis (a radius, Y unused), Z along the spindle (model_reference {\"section\": \"CAM: turning on a lathe\"})",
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

CAM: setups, operations and machines

| Command | Fields | Result |
|---|---|---|
| `cam_machine_put` | `machine`: `{id, machine: {name, controller, travel, spindle, max_feed, rapid_feed, zones, tool_changer, park}, tools: {tools}}` | `{"machine": id}`; replaces the machine of its id; undo `Set CAM Machine`. Refused: a controller MitCad does not write for ("The machine Router has a controller MitCad does not write for."), a dialect of the other kind of machine ("The machine Router is a milling machine; Fanuc (turning) writes for lathes.", "The lathe Lathe needs a lathe controller; grbl writes for milling machines.", mitcad#2119), two tools of one number. A design file's machine whose controller MitCad does not write for (a design made in another build) is read and kept as it is: the design opens with its setups and toolpaths, and `cam_post` refuses in words (mitcad#2531) |

## CAM: live tools on the sub-spindle

- **The lathe** (`cam_machine_put`): `mill_turn` adds the sub-spindle's
  C axis, each its default when left out: `sub_c_axis_on` (one to eight
  blocks, `["M254", "G28 H0."]`), `sub_c_axis_off` (`["M255"]`),
  `sub_c_clamp` (`M114`), `sub_c_unclamp` (`M115`). `sub_spindle` (left
  out at its defaults) `{min_rpm, max_rpm, travel, chuck_diameter}`: its
  speeds (`max_rpm` 0: the main spindle's range), its travel `[lowest,
  highest]` (the machine Z of its jaws' face; none: not checked) and its
  chuck's diameter. Refused in words: "The sub-spindle's travel must run
  from its lowest Z up to its highest.", "The sub-spindle's C axis needs
  one to eight blocks that switch it on.", "The sub-spindle's speeds must
  run from a minimum up to a maximum, or be left at zero." and the like.

## CAM: the sub-spindle's body, its moving zones and a Z-only control

- **The lathe** (`cam_machine_put`): `sub_spindle` adds, each left out
  at its default: `chuck_length` (how far its chuck reaches back from its
  jaws' face; 0: without end, as before), `housing_diameter` and
  `housing_length` (its housing, a cylinder from the chuck's back; a
  diameter of 0: none, a length of 0: without end), `park` (the machine Z
  of its jaws' face while the main spindle cuts alone; none: the highest
  end of its `travel`, and with neither those operations are not checked
  against it) and `zones` (`[{name, bounds: {min, max}}]`, as the
  machine's: boxes moving with it, X the machine's, Z measured from its
  jaws' face, positive away from the main spindle; their Y is kept, not
  checked). `mill_turn.sub_mirror_z_only` (false): the control mirrors
  only Z on the sub-spindle. Refused in words: "The sub-spindle's chuck
  length and its housing's size must be zero or more.", "Where the
  sub-spindle waits must be a machine Z of its jaws' face.", "A zone that
  moves with the sub-spindle needs a name and bounds from a minimum up to
  a maximum."

## CAM: the sub-spindle drawn in Simulate, the turret's body against it, its own profile

- **The lathe** (`cam_machine_put`): `turret_body` (left out when none):
  the turret's body round the tool, `{x: [lowest, highest], z: [lowest,
  highest]}` from the tool's controlled point, X along the machine's X (a
  radius, positive away from the spindle axis), Z along its Z (positive
  away from the main spindle); checked against the sub-spindle's body and
  the zones moving with it. `sub_spindle.profile` (left out when empty):
  `[[z, diameter], …]`, z from its jaws' face (negative: a nose in front
  of it), in order along z, two points at one z a step: a revolved body of
  its own beside the chuck and the housing, from its first z to its last.
  Refused in words: "The turret's body needs X and Z from the tool, each
  from a lowest up to a highest.", "The sub-spindle's profile needs two
  or more points in order along Z, each with a diameter of zero or more."

## CAM: the zones and the turret drawn in Simulate, the turret against the main chuck and the fixed zones

- **The lathe** (`cam_machine_put`): `station_bodies` (left out when
  empty): `[{station, x: [lowest, highest], z: [lowest, highest]}, …]`,
  the turret's body round the tools at one station, in place of
  `turret_body` for them. Refused in words: "A station's turret body
  needs a station on the turret, each station once." and, for its ends,
  "The turret's body needs X and Z from the tool, each from a lowest up to
  a highest.".

## CAM: a lathe's tool change position by G30

```json
{"cmd": "cam_machine_put", "machine": {"id": "lathe", "machine": {
  "controller": "fanuc_turning",
  "lathe": {"turret_stations": 8, "chuck_diameter": 160, "chuck_length": 50,
            "change_g30": true}}}}
```

## CAM: posts of your own and the changed lines of a repeat post

- **`cam_machine_put`** takes a controller `my:<id>` whether or not the
  design keeps the post (the post refuses it then);
  **`cam_machine_from_library`** brings the post the machine's controller
  names from the same library when the design does not keep it;
  **`cam_library`** lists the libraries' `posts`: `[{library, id,
  controller, name, version, lathe, path, in_design}]`.

## CAM: a lathe tool's own offset number

- **`cam_tool_put`** and the tools of **`cam_machine_put`** take
  `offset` (an integer, 1 to 99) on a lathe tool (`turning`, `boring`,
  `grooving`, `parting`, `threading`); left out, the tool takes its
  station's number, as before. It is kept and saved with the tool (`"offset":
  13` in the tool as `cam_machines` lists it, none when left out) and
  shown by `cam_tool_shape` as `cam_tool_put` would keep it.

## CAM: machine libraries edited in place and tool tables

| Command | Fields | Result |
|---|---|---|
| `cam_library_put` | `library`, `project`, `machine` (as `cam_machine_put` takes it; its `origin` is not kept), `new` | `{path, version}`: the machine with its tools written as the next version of its file (version 1 of a new one), checked as `cam_machine_put` checks it, its tools kept by number. With `new` refused when the library has a machine of that id ("The library has a machine of that id already: replace it or add it as a copy.") |
| `cam_library_delete` | `library`, `project`, `id` | `{}`: the machine's file taken out ("The library has no such machine.") |
| `cam_library_tool_put` | `library`, `project`, `machine` (the library machine's id), `tool` (as `cam_tool_put` takes it, lengths with units) | `{tool, version}`: the tool as kept, replacing the one of its number; refused as `cam_tool_put` refuses (a lathe tool on a milling machine: "The machine Router takes milling tools only.") |
| `cam_library_tool_delete` | `library`, `project`, `machine`, `number` | `{version}`; "The machine has no tool 7." |
| `cam_tool_library_put` | `library`, `project`, `id`, `name`, `new`, `expected_version` | `{path, version}`: a new, empty standard library (`new`; "The tool library shop exists already.") or the library renamed |
| `cam_tool_library_delete` | `library`, `project`, `id` | `{}`: the standard library's file taken out; crib entries from it work on (`library_tool_gone`) |
| `cam_tool_library_tool_put` | `library`, `project`, `file`, `tool_id` (the tool replaced; a new tool with a new id when left out), `tool` (as `cam_tool_put` takes it; the number is not kept), `expected_version` | `{tool: {id, version, tool}, version}`: the tool's version counts up when it changed; milling tools only |
| `cam_tool_library_tool_delete` | `library`, `project`, `file`, `tool_id`, `expected_version` | `{version}` |
| `cam_crib_add` | `library`, `project`, `machine` (the library machine), `from: {library, file, tool}`, `number` (the next free one when left out), `expected_version` | `{number, version}`: the library tool as a numbered entry naming it (`source`); "The machine has a tool 2 already." |
| `cam_crib_update` | `library`, `project`, `machine`, `numbers` (every entry whose library changed when left out), `expected_version` | `{updated, version}`: the entries' fields they do not keep as their own copied from their library tools |
| `cam_crib_back_to_library` | `library`, `project`, `machine`, `number`, `field`, `expected_version` | `{version}`: the entry takes the library tool's value for `field` and keeps it as its own no longer |
| `cam_tool_library_from_cribs` | `library`, `project`, `file`, `name` and `new` (a new library), `groups` (each `[{machine, number}]`: the same tool in the cribs, none from a library yet), `expected_version` | `{file, version, tools: [id], linked, machines: [{machine, version}]}`: one library tool per group (the first member's values, the name most members have, the holder and speeds only when all agree) and every member linked to it, its values unchanged and the fields where it differs kept as its own. Refused: a member missing, from a library already, a lathe tool, in two groups, two of one machine in a group, or not the same tool as its group |
| `cam_design_tool_update` | `machine` (the design's), `numbers`, `project` | `{updated}`: the design's tools copied from the crib its machine came from; undo `Update CAM Tools` |
| `cam_machines_put` | `machines` (each as `cam_machine_put` takes it), `renumbered` (`[{machine, from, to}]`: tools given another number), `take_waiting` (numbers) | `{machines: [ids]}`: every machine put, replacing the one of its id, as one undo step `Set CAM Machines`, or none when one is refused. The operations of the setups on a machine that cut with a renumbered tool (`tool`, a rest machining's `from_tool`) follow it to its new number. Refused: a renumber whose new number an operation uses that does not follow ("An operation uses a number a renumbered tool would take: it would then cut with that tool. Choose other numbers."), unless that number is in `take_waiting` (the user was asked); a `to` the machine has no tool of; one tool renumbered twice; the same machine twice |

## CAM: turning on a lathe

- **A lathe** (`cam_machine_put`): a machine with `"lathe":
  {"turret_stations", "chuck_diameter", "chuck_length", "axes"}` and a
  turning dialect as its `controller` (`fanuc_turning`, `linuxcnc_turning`
  ([mitcad#2425](commands.md#cam-linuxcnc-on-a-lathe-mitcad2425)),
  `linuxcnc_turning_t_station_offset` or
  `linuxcnc_turning_t_offset_station`
  ([mitcad#2804](commands.md#cam-linuxcnc-on-a-lathe-with-a-remapped-t-word-mitcad2804)); a milling
  dialect is refused, as a turning dialect on a mill is, in words that
  name the kind the dialect writes for). Its `travel`
  and `zones` are in the lathe's axes: X the controlled point's distance
  from the spindle axis (a radius; Y unused), Z along the spindle. `axes`
  `c` and `live_tools` give it live tools on a C axis ([CAM: live tools
  on a lathe's C axis](#cam-live-tools-on-a-lathes-c-axis-mitcad2067));
  `y` and `b` are kept for later work and unused. `change_g30`: the
  tool change position by the controller's own G30 ([CAM: a lathe's
  tool change position by G30](commands.md#cam-a-lathes-tool-change-position-by-g30-mitcad2765)).
  `cam_dialects` lists the turning dialects with `"lathe": true`.

## CAM: live tools on a lathe's C axis

- **The lathe** (`cam_machine_put`): `"lathe": {"axes": {"c": true,
  "live_tools": true}, "mill_turn": {...}}`. `mill_turn` (each field the
  default when left out, the whole left out of the file when all are)
  holds the live spindle's `live_min_rpm` (0) and `live_max_rpm` (6000)
  and the builder's codes, one block each: `c_axis_on` (`["M154", "G28
  H0."]`, a list), `c_axis_off` (`["M155"]`), `c_clamp` (`M14`),
  `c_unclamp` (`M15`), `live_cw` (`M133 P{rpm}`), `live_ccw` (`M134
  P{rpm}`), `live_stop` (`M135`); `{rpm}` (the live tool's speed) is the
  only name filled in, in the live spindle's blocks.

## CAM: the Y axis, the B head and the sub-spindle

- **The lathe** (`cam_machine_put`): `axes` `y` (the turret moves in Y;
  the travel's Y min and max are the Y axis's), `b` (a milling head that
  tilts about Y) and `sub_spindle`; `y` and `b` need `c` and
  `live_tools` ("A Y axis or a B head mills with live tools on a C
  axis."). `mill_turn` adds, each its default when left out: `b_clamp`
  (`M107`), `b_unclamp` (`M108`), `sub_axis` (`A`; `B` without a B head,
  or `E`), `sync_on` (`M213`), `sync_off` (`M212`), `sub_chuck_close`
  (`M78`), `sub_chuck_open` (`M79`), `main_chuck_open` (`M69`),
  `sub_cw` (`M203`), `sub_ccw` (`M204`), `sub_stop` (`M205`).
