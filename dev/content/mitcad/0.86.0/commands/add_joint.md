{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "add_joint",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/add_joint.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/add_joint.json)

Joints \> Commands and queries

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/add_joint.json)

## Native command JSON Schema

Adds a joint: origin a on geometry of one occurrence joined to origin b on another's. Result: uid, name, parameters, state, solved. Its reference: model\_reference \{"command": "add\_joint"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` object ` | Yes | The first origin (the occurrence that moves) |  |
| ` b ` | ` object ` | Yes | The second origin |  |
| ` cmd ` | ` "add_joint" ` | Yes |  |  |
| ` kind ` | ` string ` | Yes | The joint's kind: its free motions | enum: ` ["rigid", "revolute", "slider", "cylindrical", "pin_slot", "planar", "ball"] ` |
| ` angle ` | ` number \| string ` | No | An angle about the joint's z axis: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` component ` | ` string ` | No | The component (uid or name) it goes into; the active component when left out |  |
| ` flip ` | ` boolean ` | No | Flips the joint's z axis | default: ` false ` |
| ` limits ` | ` object ` | No | The free motions' limits, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression ("30 deg"): \{"min", "max", "rest"\} each, all optional |  |
| ` name ` | ` string ` | No | Its name; default the next Joint\<n\> |  |
| ` offset ` | ` number \| string ` | No | An offset along the joint's z axis: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` position ` | ` object ` | No | The values the free motions are driven to, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression ("30 deg") |  |
| ` slide_axis ` | ` string ` | No | A slider's axis in the joint's frame | default: ` "z" `; enum: ` ["x", "y", "z"] ` |
| ` start ` | ` object ` | No | The motions' values where the joint starts, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression ("30 deg") (numbers only) |  |


### Structure: ` a `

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

### Structure: ` b `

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
    "a": {
      "geometry": "z",
      "occurrence": "Arm:1"
    },
    "b": {
      "geometry": "z"
    },
    "cmd": "add_joint",
    "kind": "revolute"
  },
  {
    "a": {
      "geometry": "xy",
      "occurrence": "Carriage:1"
    },
    "b": {
      "geometry": "xy"
    },
    "cmd": "add_joint",
    "kind": "slider",
    "limits": {
      "tx": {
        "max": "stroke",
        "min": 0
      }
    },
    "name": "Slide",
    "position": {
      "tx": 10
    },
    "slide_axis": "x"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a joint: origin a on geometry of one occurrence joined to origin b on another's. Result: uid, name, parameters, state, solved. Its reference: model_reference {\"command\": \"add_joint\"}.",
  "examples": [
    {
      "a": {
        "geometry": "z",
        "occurrence": "Arm:1"
      },
      "b": {
        "geometry": "z"
      },
      "cmd": "add_joint",
      "kind": "revolute"
    },
    {
      "a": {
        "geometry": "xy",
        "occurrence": "Carriage:1"
      },
      "b": {
        "geometry": "xy"
      },
      "cmd": "add_joint",
      "kind": "slider",
      "limits": {
        "tx": {
          "max": "stroke",
          "min": 0
        }
      },
      "name": "Slide",
      "position": {
        "tx": 10
      },
      "slide_axis": "x"
    }
  ],
  "properties": {
    "a": {
      "additionalProperties": false,
      "description": "The first origin (the occurrence that moves)",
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
    "angle": {
      "description": "An angle about the joint's z axis: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "b": {
      "additionalProperties": false,
      "description": "The second origin",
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
    "cmd": {
      "const": "add_joint"
    },
    "component": {
      "description": "The component (uid or name) it goes into; the active component when left out",
      "type": "string"
    },
    "flip": {
      "default": false,
      "description": "Flips the joint's z axis",
      "type": "boolean"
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
      "description": "Its name; default the next Joint<n>",
      "type": "string"
    },
    "offset": {
      "description": "An offset along the joint's z axis: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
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
    "start": {
      "description": "The motions' values where the joint starts, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression (\"30 deg\") (numbers only)",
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
    }
  },
  "required": [
    "cmd",
    "kind",
    "a",
    "b"
  ],
  "title": "add_joint",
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
| `add_joint` | `kind`, `slide_axis`, `a`, `b` (origins; `occurrence` by uids or names from the component), `offset`, `angle`, `flip`, `limits`, `position`, `start` (where the free motions start, as the definition's; `{"tz": 0, "rz": 0}` puts a cylindrical joint's origins together as the Joint command does), `name`, `component` (the active one when left out) | `uid`, `name`, `parameters` (created), `state`, `solved` |

### Joints > Kinds and frames

**Origins.** `{"occurrence": "O1/O4", "geometry": <reference>,
"frame_override": {...}}`. `occurrence` is a path of occurrences from the
joint's component (uids in definitions; `add_joint` also takes names,
`Arm:1/Pin:2`), empty or left out for the component's own geometry (which
never moves). `geometry` is a [reference](#references-to-geometry) to
geometry of the component the path ends in, resolved there:

| Geometry | Origin | z axis |
|---|---|---|
| planar face | its middle (`Kernel::face_plane`) | the outward normal |
| cylindrical or conical face | the axis point nearest to the face's middle | the axis (along its largest component) |
| toroidal face | the centre | the axis |
| spherical face | the centre | the component's z |
| circular edge | the centre | the axis (along its largest component) |
| straight edge | the middle | along the edge |
| vertex, sketch point, construction point, the origin, a fixed point | the point | the component's z |
| sketch circle or arc | the centre | the sketch's normal |
| sketch line, construction or origin axis, fixed axis | the start or the axis's origin | along it |
| origin plane, construction plane, joint origin, fixed plane | its origin | its normal (its x axis kept) |

### Joints > Feature definitions

- `start` (mitcad#1745): per free motion of the kind, a number (mm,
  radians): where the motion is when the joint places its moving side,
  instead of the value nearest to where that side is. The application's
  Joint command writes 0 for every free motion of a new joint, so that the
  moving side goes where its origin meets the other at the offset and
  angle (a cylindrical joint's offset then moves it), and `drag_occurrence`
  writes the values a drag leaves its free motions at. Unused for a driven
  motion (its `position` or `rest`), for a joint that closes a loop
  (the solver iterates those from where the occurrences are) and when a
  later joint's solve places the joint again where it holds (it starts at
  the values it is at there, mitcad#2199); kept within
  the motion's limits. A joint without it (older designs, imports,
  `add_joint` without it) keeps its free motions nearest to where the
  moving side is, so that its offset along a free slide only shifts the
  slide's value.

### Joints > The component that holds the picks

A joint, an as-built joint, a rigid group or a constraint set moves,
joins or holds only the units of its own component. Made in a
sub-assembly, it cannot place that sub-assembly in its parent; made in
the parent (`add_feature`'s or `add_joint`'s `component`), the same joint
moves the sub-assembly's occurrence whole, its own joints and rigid
groups kept. The `joint_holder` query finds the lowest component that
holds every pick, so that the application can offer it (app/COMMANDS.md,
"The component that holds the picks"):

| Query | Fields | Result |
|---|---|---|
| `joint_holder` | `occurrences` (two or more: each pick's occurrence path from the root, uids or names; `""` for the root's own geometry), `component` (the one compared with it; the active one when left out) | `component` (the holder's uid) and `name`, `path` (the occurrence path from the root that places it, uids; `""` for the root), `active` and `active_name` (the component compared), `relation`, `picks` (per pick, in order: `path` from the holder, `top` the holder's top-level occurrence it lies in, null for the holder's own geometry, `occurrence` its name, `name` its component's name, the holder's for its own geometry), with `inside` also `whole` (a component name) and `whole_occurrence`; `error` when no joint joins the picks even there; `editable`, `linked`, `linked_name` and `flexible` (mitcad#4005, "The holder of a joint's picks in a linked design") |

- `relation`: `same` (the compared component is the holder), `inside`
  (it is placed under the pick of `whole_occurrence`: a joint made in it
  moves only its own parts, one made in the holder moves `whole` as a
  whole), `above` (it holds the holder: every pick lies in one of its
  top-level occurrences, which a joint made in it moves only whole) or
  `apart`.

- `error`, in words: every pick on one occurrence (`both picks are on
  Pin:1: a joint joins two different components`). A rigid group that
  joins both sides in the holder is not found here: the joint's recompute
  says so (`both sides move as one (a rigid group joins …)`).

- Refused: fewer than two picks, a path that does not lead from the root
  (`no occurrence Frame:1/X`).

```json
{"query": "joint_holder", "occurrences": ["Roller:1/Shaft:1", "Frame:1"]}
{"component": "C0", "name": "Root", "path": "", "active": "C1", "active_name": "Roller",
 "relation": "inside", "whole": "Roller", "whole_occurrence": "O1",
 "picks": [{"path": "O1/O2", "top": "O1", "occurrence": "Roller:1", "name": "Roller"},
           {"path": "O5", "top": "O5", "occurrence": "Frame:1", "name": "Frame"}]}
```

## Joints: return to the rest value on release

```json
{"cmd": "add_joint", "kind": "slider", "a": {"occurrence": "Plunger:1", "geometry": {"point": [0, 0, 0]}},
 "b": {"geometry": {"point": [0, 0, 0]}},
 "limits": {"tz": {"min": 0, "max": "40 mm", "rest": 0, "return_on_release": true}}}
```

## Joints inside a library design

A library design whose parts are components joined by joints (a box
whose lid turns on a revolute hinge with limits, a folding stand, a
clamp) keeps its components and joints when it is inserted, so that its
hinge opens and closes in the design with Drive Joint and Animate Joint
and its limits hold. It is the mechanism of [A whole design linked with
its components](#a-whole-design-linked-with-its-components-mitcad2209),
extended to library parts:

- **Script-built designs.** A library's generator makes such a design
  with commands alone, in a script (`run_script`, `mitcad-cli run`):
  `create_component` for each part (with its `transform`), the part's
  features while it is active, `activate_component` of `C0`,
  `ground_occurrence`, and `add_joint` with its `kind`, origins on the
  parts (`{"occurrence": "Lid:1", "geometry": {"point": [0, 0, 0]}}`) and
  `limits`; an `expect` of the `joints` query checks that it holds.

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

## Joints keep a pattern's copies in line

What a joint made in the component that holds its picks moves
(mitcad#1856, `add_joint`'s `component`), and what stays:

- A joint moves units of its own component (*Joints*, the solver): a
  pick below a top-level occurrence only locates its geometry, and the
  joint moves that top-level occurrence whole, with every occurrence
  inside it at its own placement there. A Rigid Joint made in the root
  between a half of a shell (`Shell:1/Upper:1`) and a part beside it
  moves the part when the part is the free first side (`a`), and the
  whole shell, both halves with it, when the half is (or when the part
  cannot move). Nothing else moves: other occurrences, the root's own
  bodies (a Circular Pattern of bodies included) and the joint's own
  component's origin stay. The preview's `placements` list exactly what
  the commit moves; undo, the joint's deletion and a reopen leave every
  placement as it was before.

- Ground keeps an occurrence where it is from then on (`set_occurrence_grounded`):
  grounded before a joint, the shell stays and the joint moves its other
  side, also when the shell's half is the first pick. Grounding after a
  joint moved it keeps it where the joint put it while the joint is
  there; it does not put it back. Deleting the joint, undo or a Move
  with the shell's own placement do.

- New: a copy that a Rectangular, Circular or Path Pattern, a Mirror of
  components or Pattern at Points places stays in the joint solves of the
  component it is placed in as a grounded occurrence does
  (`joints::stays_in_solve`), as a pattern of bodies' copies (the
  component's own geometry) always did. A joint on a copy moves its
  other side; the occurrences a rigid group joins to a copy stay with it;
  a copy inside a flexible occurrence stays with that occurrence. Before,
  a later joint moved the copy and took it out of line with the others,
  and a drag moved it until the release, which the pattern then refused.
  The pattern's source is an occurrence like any other, and a Move of
  occurrences still moves a copy.

- When neither side can move the joint fails saying so: `neither side
  can move (Seed:3 is a copy that its pattern places, and Shell:1 is
  grounded) and the joint does not hold`; one in a rigid group with copies:
  `Pin:1 is in a rigid group with Seed:3, a copy that its pattern places`.
  A drag of a copy is refused: `Seed:3 is placed by its pattern; edit the
  pattern to move it`.

## Mount frames

So a part dropped in is joined later with `add_joint` by a frame as by
any joint origin (`"a": {"occurrence": "Lamp:1", "geometry": "F12"}`).
Paste New of a linked part copies its bodies only, not its frames.
