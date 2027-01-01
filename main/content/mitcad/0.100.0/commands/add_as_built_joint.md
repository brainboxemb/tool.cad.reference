{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_as_built_joint",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_as_built_joint.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_as_built_joint.json)

Joints \> Joint commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_as_built_joint.json)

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

- ` direction ` — ` object `: Only for an origin on a point (a vertex, a sketch point, the origin point or a construction or fixed point) or on an edge (a straight edge's middle, a circular edge's center): its z axis points along this geometry of the same component, a reference, so the frame turns when that geometry turns. The x axis is then the default for that z; frame\_override applies after it
    - ` geometry ` — ` string \| object ` (required in this object): Geometry with an axis or a plane, named as an origin's geometry is: a straight edge (from its start to its end), a circular edge, a sketch line, an origin, construction or fixed axis, a cylindrical, conical or toroidal face, or a planar face (its outward normal), an origin, construction or fixed plane or a joint origin (its normal); a point or a body is refused
    - ` reverse ` — ` boolean `: The z axis points the other way; default: ` false `
- ` frame_override ` — ` object `: The frame moved or turned: origin, z\_axis, x\_axis, shift (\[x, y, z\] each, all optional); relative: \{origin, z\_axis, x\_axis, nearest\} in the resolved frame's own axes instead (BUILD's parts on a plane or a face); thread\_end: the threaded end of the other side stands in this hole or on this round end (its Gap)
    - ` origin ` — ` array<not specified> `
    - ` relative ` — ` object `
        - ` nearest ` — ` boolean `
        - ` origin ` — ` array<not specified> `
        - ` x_axis ` — ` array<not specified> `
        - ` z_axis ` — ` array<not specified> `
    - ` shift ` — ` array<not specified> `
    - ` thread_end ` — ` boolean `
    - ` x_axis ` — ` array<not specified> `
    - ` z_axis ` — ` array<not specified> `
- ` geometry ` — ` string \| object ` (required in this object): The geometry the frame is on: an origin plane, axis or point ("xy", "z", "origin"), a construction feature ("F5"), or an object naming a face, edge or vertex of a body (\{"body", "face"\}), a sketch's curve or point (\{"sketch", "curve"\}, \{"sketch", "point"\}); model\_reference \{"section": "Joints"\}
- ` occurrence ` — ` string `: The occurrence by a path from the joint's component, uids or names ("O1/O4", "Arm:1"); "" or left out: the component's own geometry; default: ` "" `

### Structure: ` slide_direction `

- ` frame_override ` — ` object `: The frame moved or turned: origin, z\_axis, x\_axis, shift (\[x, y, z\] each, all optional); relative: \{origin, z\_axis, x\_axis, nearest\} in the resolved frame's own axes instead (BUILD's parts on a plane or a face); thread\_end: the threaded end of the other side stands in this hole or on this round end (its Gap)
    - ` origin ` — ` array<not specified> `
    - ` relative ` — ` object `
        - ` nearest ` — ` boolean `
        - ` origin ` — ` array<not specified> `
        - ` x_axis ` — ` array<not specified> `
        - ` z_axis ` — ` array<not specified> `
    - ` shift ` — ` array<not specified> `
    - ` thread_end ` — ` boolean `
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
        "direction": {
          "additionalProperties": false,
          "description": "Only for an origin on a point (a vertex, a sketch point, the origin point or a construction or fixed point) or on an edge (a straight edge's middle, a circular edge's center): its z axis points along this geometry of the same component, a reference, so the frame turns when that geometry turns. The x axis is then the default for that z; frame_override applies after it",
          "properties": {
            "geometry": {
              "description": "Geometry with an axis or a plane, named as an origin's geometry is: a straight edge (from its start to its end), a circular edge, a sketch line, an origin, construction or fixed axis, a cylindrical, conical or toroidal face, or a planar face (its outward normal), an origin, construction or fixed plane or a joint origin (its normal); a point or a body is refused",
              "type": [
                "string",
                "object"
              ]
            },
            "reverse": {
              "default": false,
              "description": "The z axis points the other way",
              "type": "boolean"
            }
          },
          "required": [
            "geometry"
          ],
          "type": "object"
        },
        "frame_override": {
          "additionalProperties": false,
          "description": "The frame moved or turned: origin, z_axis, x_axis, shift ([x, y, z] each, all optional); relative: {origin, z_axis, x_axis, nearest} in the resolved frame's own axes instead (BUILD's parts on a plane or a face); thread_end: the threaded end of the other side stands in this hole or on this round end (its Gap)",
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
            "thread_end": {
              "type": "boolean"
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
          "description": "The frame moved or turned: origin, z_axis, x_axis, shift ([x, y, z] each, all optional); relative: {origin, z_axis, x_axis, nearest} in the resolved frame's own axes instead (BUILD's parts on a plane or a face); thread_end: the threaded end of the other side stands in this hole or on this round end (its Gap)",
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
            "thread_end": {
              "type": "boolean"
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Joints > Joint commands and queries

| Command | Fields | Result |
|---|---|---|
| `add_as_built_joint` | `kind`, `slide_axis`, `a`, `b` (occurrence paths from the component, uids or names), `origin` (an origin, with `direction` when on a point), `limits`, `position`, `slide_direction` (occurrence by uids or names), `slide_reverse` (default false), `name`, `component` | the same; `relative` recorded from the placements at the marker |

#### Joints > Joint origins > Origins on a point aimed along a direction

A joint's origin on a point (a vertex, a sketch point, a construction
point, the origin point or a fixed point) resolves to the point with its
component's axes. Its `direction` turns that frame, so that a corner is
aimed along one of its edges without a joint origin feature in the part:

- `add_joint` and `add_as_built_joint` take `direction` in an origin; the
  `joint_frame` query takes `direction` beside `geometry`, so that a panel
  shows the turned frame before the joint exists; the `joints` query lists
  each side's `direction`.

#### Joints > Joint features > As-built joint feature: as_built_joint

- **`relative`.** `a`'s placement in `b`'s coordinates when it was made
  (rows of a rotation and a translation). `add_as_built_joint` records it
  from the placements at the marker; without it the joint takes the
  placements as they are at its point of the timeline.
