{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "add_as_built_joint",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/add_as_built_joint.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/add_as_built_joint.json)

Joints \> Commands and queries

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/add_as_built_joint.json)

## Native command JSON Schema

Joins two occurrences where they are; an origin sets the frame of the free motions. Result: uid, name, parameters, state, solved. Its reference: model\_reference \{"command": "add\_as\_built\_joint"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The first occurrence: a path from the joint's component, uids or names |  |
| ` b ` | ` string ` | Yes | The second occurrence |  |
| ` cmd ` | ` "add_as_built_joint" ` | Yes |  |  |
| ` kind ` | ` string ` | Yes | The joint's kind: its free motions | enum: ` ["rigid", "revolute", "slider", "cylindrical", "pin_slot", "planar", "ball"] ` |
| ` component ` | ` string ` | No | The component (uid or name) it goes into; the active component when left out |  |
| ` limits ` | ` object ` | No | The free motions' limits, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression ("30 deg"): \{"min", "max", "rest"\} each, all optional |  |
| ` name ` | ` string ` | No | Its name |  |
| ` origin ` | ` object ` | No | The frame of the free motions |  |
| ` position ` | ` object ` | No | The values the free motions are driven to, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression ("30 deg") |  |
| ` slide_axis ` | ` string ` | No | A slider's axis in the joint's frame | default: ` "z" `; enum: ` ["x", "y", "z"] ` |
| ` slide_direction ` | ` object ` | No | A slider's line: a straight edge, a sketch line or an axis whose direction the slide\_axis is turned along |  |
| ` slide_reverse ` | ` boolean ` | No | Slides the other way along slide\_direction | default: ` false ` |


### Structure: ` origin `

- ` frame_override ` — ` object `: The frame moved or turned: origin, z\_axis, x\_axis, shift (\[x, y, z\] each, all optional); relative: \{origin, z\_axis, x\_axis, nearest\} in the resolved frame's own axes instead (BUILD's parts on a plane or a face)
    - ` origin ` — ` array<not specified> `
    - ` relative ` — ` object `
        - ` nearest ` — ` boolean `
        - ` origin ` — ` array<not specified> `
        - ` x_axis ` — ` array<not specified> `
        - ` z_axis ` — ` array<not specified> `
    - ` shift ` — ` array<not specified> `
    - ` x_axis ` — ` array<not specified> `
    - ` z_axis ` — ` array<not specified> `
- ` geometry ` — ` string \| object ` (required in this object): The geometry the frame is on: an origin plane, axis or point ("xy", "z", "origin"), a construction feature ("F5"), or an object naming a face, edge or vertex of a body (\{"body", "face"\}), a sketch's curve or point (\{"sketch", "curve"\}, \{"sketch", "point"\}); model\_reference \{"section": "Joints"\}
- ` occurrence ` — ` string `: The occurrence by a path from the joint's component, uids or names ("O1/O4", "Arm:1"); "" or left out: the component's own geometry; default: ` "" `

### Structure: ` slide_direction `

- ` frame_override ` — ` object `: The frame moved or turned: origin, z\_axis, x\_axis, shift (\[x, y, z\] each, all optional); relative: \{origin, z\_axis, x\_axis, nearest\} in the resolved frame's own axes instead (BUILD's parts on a plane or a face)
    - ` origin ` — ` array<not specified> `
    - ` relative ` — ` object `
        - ` nearest ` — ` boolean `
        - ` origin ` — ` array<not specified> `
        - ` x_axis ` — ` array<not specified> `
        - ` z_axis ` — ` array<not specified> `
    - ` shift ` — ` array<not specified> `
    - ` x_axis ` — ` array<not specified> `
    - ` z_axis ` — ` array<not specified> `
- ` geometry ` — ` string \| object ` (required in this object): The geometry the frame is on: an origin plane, axis or point ("xy", "z", "origin"), a construction feature ("F5"), or an object naming a face, edge or vertex of a body (\{"body", "face"\}), a sketch's curve or point (\{"sketch", "curve"\}, \{"sketch", "point"\}); model\_reference \{"section": "Joints"\}
- ` occurrence ` — ` string `: The occurrence by a path from the joint's component, uids or names ("O1/O4", "Arm:1"); "" or left out: the component's own geometry; default: ` "" `

### Upstream examples (not replay-verified)

```json
[
  {
    "a": "Arm:1",
    "b": "Base:1",
    "cmd": "add_as_built_joint",
    "kind": "revolute",
    "origin": {
      "geometry": "z",
      "occurrence": "Arm:1"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Joins two occurrences where they are; an origin sets the frame of the free motions. Result: uid, name, parameters, state, solved. Its reference: model_reference {\"command\": \"add_as_built_joint\"}.",
  "examples": [
    {
      "a": "Arm:1",
      "b": "Base:1",
      "cmd": "add_as_built_joint",
      "kind": "revolute",
      "origin": {
        "geometry": "z",
        "occurrence": "Arm:1"
      }
    }
  ],
  "properties": {
    "a": {
      "description": "The first occurrence: a path from the joint's component, uids or names",
      "type": "string"
    },
    "b": {
      "description": "The second occurrence",
      "type": "string"
    },
    "cmd": {
      "const": "add_as_built_joint"
    },
    "component": {
      "description": "The component (uid or name) it goes into; the active component when left out",
      "type": "string"
    },
    "kind": {
      "description": "The joint's kind: its free motions",
      "enum": [
        "rigid",
        "revolute",
        "slider",
        "cylindrical",
        "pin_slot",
        "planar",
        "ball"
      ],
      "type": "string"
    },
    "limits": {
      "description": "The free motions' limits, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression (\"30 deg\"): {\"min\", \"max\", \"rest\"} each, all optional",
      "propertyNames": {
        "enum": [
          "tx",
          "ty",
          "tz",
          "rx",
          "ry",
          "rz"
        ]
      },
      "type": "object"
    },
    "name": {
      "description": "Its name",
      "type": "string"
    },
    "origin": {
      "additionalProperties": false,
      "description": "The frame of the free motions",
      "properties": {
        "frame_override": {
          "additionalProperties": false,
          "description": "The frame moved or turned: origin, z_axis, x_axis, shift ([x, y, z] each, all optional); relative: {origin, z_axis, x_axis, nearest} in the resolved frame's own axes instead (BUILD's parts on a plane or a face)",
          "properties": {
            "origin": {
              "type": "array"
            },
            "relative": {
              "additionalProperties": false,
              "properties": {
                "nearest": {
                  "type": "boolean"
                },
                "origin": {
                  "type": "array"
                },
                "x_axis": {
                  "type": "array"
                },
                "z_axis": {
                  "type": "array"
                }
              },
              "type": "object"
            },
            "shift": {
              "type": "array"
            },
            "x_axis": {
              "type": "array"
            },
            "z_axis": {
              "type": "array"
            }
          },
          "type": "object"
        },
        "geometry": {
          "description": "The geometry the frame is on: an origin plane, axis or point (\"xy\", \"z\", \"origin\"), a construction feature (\"F5\"), or an object naming a face, edge or vertex of a body ({\"body\", \"face\"}), a sketch's curve or point ({\"sketch\", \"curve\"}, {\"sketch\", \"point\"}); model_reference {\"section\": \"Joints\"}",
          "type": [
            "string",
            "object"
          ]
        },
        "occurrence": {
          "default": "",
          "description": "The occurrence by a path from the joint's component, uids or names (\"O1/O4\", \"Arm:1\"); \"\" or left out: the component's own geometry",
          "type": "string"
        }
      },
      "required": [
        "geometry"
      ],
      "type": "object"
    },
    "position": {
      "description": "The values the free motions are driven to, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression (\"30 deg\")",
      "propertyNames": {
        "enum": [
          "tx",
          "ty",
          "tz",
          "rx",
          "ry",
          "rz"
        ]
      },
      "type": "object"
    },
    "slide_axis": {
      "default": "z",
      "description": "A slider's axis in the joint's frame",
      "enum": [
        "x",
        "y",
        "z"
      ],
      "type": "string"
    },
    "slide_direction": {
      "additionalProperties": false,
      "description": "A slider's line: a straight edge, a sketch line or an axis whose direction the slide_axis is turned along",
      "properties": {
        "frame_override": {
          "additionalProperties": false,
          "description": "The frame moved or turned: origin, z_axis, x_axis, shift ([x, y, z] each, all optional); relative: {origin, z_axis, x_axis, nearest} in the resolved frame's own axes instead (BUILD's parts on a plane or a face)",
          "properties": {
            "origin": {
              "type": "array"
            },
            "relative": {
              "additionalProperties": false,
              "properties": {
                "nearest": {
                  "type": "boolean"
                },
                "origin": {
                  "type": "array"
                },
                "x_axis": {
                  "type": "array"
                },
                "z_axis": {
                  "type": "array"
                }
              },
              "type": "object"
            },
            "shift": {
              "type": "array"
            },
            "x_axis": {
              "type": "array"
            },
            "z_axis": {
              "type": "array"
            }
          },
          "type": "object"
        },
        "geometry": {
          "description": "The geometry the frame is on: an origin plane, axis or point (\"xy\", \"z\", \"origin\"), a construction feature (\"F5\"), or an object naming a face, edge or vertex of a body ({\"body\", \"face\"}), a sketch's curve or point ({\"sketch\", \"curve\"}, {\"sketch\", \"point\"}); model_reference {\"section\": \"Joints\"}",
          "type": [
            "string",
            "object"
          ]
        },
        "occurrence": {
          "default": "",
          "description": "The occurrence by a path from the joint's component, uids or names (\"O1/O4\", \"Arm:1\"); \"\" or left out: the component's own geometry",
          "type": "string"
        }
      },
      "required": [
        "geometry"
      ],
      "type": "object"
    },
    "slide_reverse": {
      "default": false,
      "description": "Slides the other way along slide_direction",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "kind",
    "a",
    "b"
  ],
  "title": "add_as_built_joint",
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

Joints > Commands and queries

| Command | Fields | Result |
|---|---|---|
| `add_as_built_joint` | `kind`, `slide_axis`, `a`, `b` (occurrence paths), `origin`, `limits`, `position`, `name`, `component` | the same; `relative` recorded from the placements at the marker |

### Joints > Feature definitions

- `as_built_joint` (`AsBuiltJoint<n>`): two occurrence paths `a` and `b`
  joined where they are: `relative` is `a`'s placement in `b`'s
  coordinates when it was made (rows of a rotation and a translation;
  `add_as_built_joint` records it; without it the joint takes the
  placements as they are at its point of the timeline). `origin` (optional,
  an origin as above) is the frame of the free motions, `b`'s coordinates
  without it; an origin on `a`'s side is taken where the recorded
  relation puts it. The joint holds when `a`'s displacement from where
  the recorded relation puts it is the kind's motions in that frame
  (values 0 at the recorded relation). Same kinds, limits and position.

## A joint origin on a point aimed along a direction

A joint's origin on a point (a vertex, a sketch point, a construction
point, the origin point or a fixed point) resolves to the point with its
component's axes ([Kinds and frames](#kinds-and-frames)). Its `direction`
turns that frame (GitHub mitcad/Mitcad#1044: aiming a corner along one of
its edges without a joint origin feature in the part):

- `add_joint` and `add_as_built_joint` take `direction` in an origin; the
  `joint_frame` query takes `direction` beside `geometry`, so that a
  panel shows the turned frame before the joint exists; the `joints`
  query lists each side's `direction`.

## An as-built slider along a picked line

- `add_as_built_joint` takes `slide_direction` (occurrence by uids or
  names) and `slide_reverse`; the `joints` query gives an as-built
  joint's `slide_direction` (as `origin` is given: `occurrence`, `path`,
  `geometry`, `on`, `component`) and `slide_reverse`; its `frames` are the
  turned ones.
