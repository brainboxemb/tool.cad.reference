{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.add_arc",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.add_arc.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.add_arc.json)

3D sketch commands \> Drawing in a 3D sketch

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.add_arc.json)

## Native command JSON Schema

An arc, counter-clockwise about its normal. Result: made, center, start, end. Its reference: model\_reference \{"command": "sketch3d.add\_arc"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.add_arc" ` | Yes |  |  |
| ` end ` | ` string ` \| ` array ` of (` number \| string `) | Yes | Its end: an existing point "p\<n\>", or \[x, y, z\] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` mode ` | ` string ` | Yes | three\_point (through), center (center, normal or normal\_axis) or tangent (from) | enum: ` ["three_point", "center", "tangent"] ` |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` start ` | ` string ` \| ` array ` of (` number \| string `) | Yes | Its start: an existing point "p\<n\>", or \[x, y, z\] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` arc_length ` | ` number \| string ` | No | A driving arc length: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` center ` | ` string ` \| ` array ` of (` number \| string `) | No | center: its center: an existing point "p\<n\>", or \[x, y, z\] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` construction ` | ` boolean ` | No | A construction arc | default: ` false ` |
| ` end_source ` | ` string \| object ` | No | Attaches the end: "origin", or an object that names its kind by its keys (\{"body", "vertex"\}, \{"body", "edge", "at"\}, \{"body", "face"\}, \{"sketch", "point"\}, \{"sketch", "curve", "at"\}, \{"feature"\}), with "occurrence" (and "context") for another component's geometry |  |
| ` from ` | ` string ` | No | tangent: the curve whose end start is (c\<n\>) |  |
| ` normal ` | ` array ` of (` number `) | No | center: its normal: \[x, y, z\] in the sketch's frame (numbers only) | minItems: ` 3 `; maxItems: ` 3 ` |
| ` normal_axis ` | ` string ` | No | Keep Plane: the normal along this frame axis | enum: ` ["x", "y", "z"] ` |
| ` normal_sense ` | ` string ` | No | The normal's sense | default: ` "positive" `; enum: ` ["positive", "negative"] ` |
| ` radius ` | ` number \| string ` | No | A driving radius: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` start_source ` | ` string \| object ` | No | Attaches the start: "origin", or an object that names its kind by its keys (\{"body", "vertex"\}, \{"body", "edge", "at"\}, \{"body", "face"\}, \{"sketch", "point"\}, \{"sketch", "curve", "at"\}, \{"feature"\}), with "occurrence" (and "context") for another component's geometry |  |
| ` through ` | ` array ` of (` number `) | No | three\_point: a place it passes (no point is made there): \[x, y, z\] in the sketch's frame (numbers only) | minItems: ` 3 `; maxItems: ` 3 ` |
| ` unlink_if_moved ` | ` boolean ` | No | While the sketch is edited: a source that a later feature (a joint) moves relative to the sketch's component is left out and the point stays where it is given, instead of refused; notes say so | default: ` false ` |


### Structure: ` center `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number \| string `

### Structure: ` end `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number \| string `

### Structure: ` normal `

- ` Array item ` — ` number `

### Structure: ` start `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number \| string `

### Structure: ` through `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.add_arc",
    "end": [
      10,
      0,
      0
    ],
    "mode": "three_point",
    "sketch": "F1",
    "start": [
      0,
      0,
      0
    ],
    "through": [
      5,
      5,
      0
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "An arc, counter-clockwise about its normal. Result: made, center, start, end. Its reference: model_reference {\"command\": \"sketch3d.add_arc\"}.",
  "examples": [
    {
      "cmd": "sketch3d.add_arc",
      "end": [
        10,
        0,
        0
      ],
      "mode": "three_point",
      "sketch": "F1",
      "start": [
        0,
        0,
        0
      ],
      "through": [
        5,
        5,
        0
      ]
    }
  ],
  "properties": {
    "arc_length": {
      "description": "A driving arc length: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "center": {
      "description": "center: its center: an existing point \"p<n>\", or [x, y, z] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": [
              "number",
              "string"
            ]
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      ]
    },
    "cmd": {
      "const": "sketch3d.add_arc"
    },
    "construction": {
      "default": false,
      "description": "A construction arc",
      "type": "boolean"
    },
    "end": {
      "description": "Its end: an existing point \"p<n>\", or [x, y, z] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": [
              "number",
              "string"
            ]
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      ]
    },
    "end_source": {
      "description": "Attaches the end: \"origin\", or an object that names its kind by its keys ({\"body\", \"vertex\"}, {\"body\", \"edge\", \"at\"}, {\"body\", \"face\"}, {\"sketch\", \"point\"}, {\"sketch\", \"curve\", \"at\"}, {\"feature\"}), with \"occurrence\" (and \"context\") for another component's geometry",
      "type": [
        "string",
        "object"
      ]
    },
    "from": {
      "description": "tangent: the curve whose end start is (c<n>)",
      "type": "string"
    },
    "mode": {
      "description": "three_point (through), center (center, normal or normal_axis) or tangent (from)",
      "enum": [
        "three_point",
        "center",
        "tangent"
      ],
      "type": "string"
    },
    "normal": {
      "description": "center: its normal: [x, y, z] in the sketch's frame (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "normal_axis": {
      "description": "Keep Plane: the normal along this frame axis",
      "enum": [
        "x",
        "y",
        "z"
      ],
      "type": "string"
    },
    "normal_sense": {
      "default": "positive",
      "description": "The normal's sense",
      "enum": [
        "positive",
        "negative"
      ],
      "type": "string"
    },
    "radius": {
      "description": "A driving radius: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "start": {
      "description": "Its start: an existing point \"p<n>\", or [x, y, z] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": [
              "number",
              "string"
            ]
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      ]
    },
    "start_source": {
      "description": "Attaches the start: \"origin\", or an object that names its kind by its keys ({\"body\", \"vertex\"}, {\"body\", \"edge\", \"at\"}, {\"body\", \"face\"}, {\"sketch\", \"point\"}, {\"sketch\", \"curve\", \"at\"}, {\"feature\"}), with \"occurrence\" (and \"context\") for another component's geometry",
      "type": [
        "string",
        "object"
      ]
    },
    "through": {
      "description": "three_point: a place it passes (no point is made there): [x, y, z] in the sketch's frame (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "unlink_if_moved": {
      "default": false,
      "description": "While the sketch is edited: a source that a later feature (a joint) moves relative to the sketch's component is left out and the point stays where it is given, instead of refused; notes say so",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "mode",
    "start",
    "end"
  ],
  "title": "sketch3d.add_arc",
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

3D sketch commands > Drawing in a 3D sketch

| Command | Fields | Result |
|---|---|---|
| `sketch3d.add_arc` | `mode`: `three_point` (`through` [x, y, z]: a position the arc passes, not stored), `center` (`center` point input, `normal` [x, y, z], or `normal_axis` alone for an axis's direction; a new end is placed on the arc's circle) or `tangent` (`from`: the line, arc or spline whose end `start` is; the arc continues it tangentially, in the plane of that tangent and `end`, with a `tangent` relation); `start`, `end` (point inputs), `construction`, `normal_axis` and `normal_sense` (`Keep Plane`: the normal along a frame axis), `radius`, `arc_length` (driving), `start_source`, `end_source` | `made` the arc, `center`, `start`, `end`; it runs counter-clockwise about its normal from start to end; `Add Arc` |

## Geometry a later feature moves

While a sketch edit holds the placements (`set_marker` with
`hold_placements`, [Where a sketch edit shows the
components](sketch-geometry.md#where-a-sketch-edit-shows-the-components)),
a feature after the sketch, a joint or a Move, may move another component
relative to the sketch's. A linked projection of its geometry would have it
where it is before that feature, away from where it is shown. So, for the
two components' geometry only when such a feature moves one against the
other (by more than the model's tolerance):

- `sketch3d.add_point`, `sketch3d.add_line`, `sketch3d.add_arc` and
  `sketch3d.attach` refuse such a source; with `unlink_if_moved` true the
  source is left out, the point stays where the command gives it, and
  `notes` say so (`sketch3d.attach` then changes nothing).
  `sketch3d.include` and `sketch3d.replace_reference` refuse it.

#### 3D sketch commands > Drawing in a 3D sketch > Coordinates written as expressions

A 3D sketch's drawing commands take coordinates written as expressions as
the planar ones do ([core.md](core.md), "Point coordinates as
expressions"): a new point's `[x, y, z]`
coordinate is a number (millimetres in the sketch's frame) or a text, an
expression of the document's parameters read as a dimension's value is
(`["w", 0, "h / 2"]`). The fields: `sketch3d.add_point`'s `at`, and the
point inputs of `sketch3d.add_line`, `sketch3d.add_arc` (`start`, `end`, a
centre arc's `center`), `sketch3d.add_circle`, `sketch3d.add_spline`,
`sketch3d.add_ellipse`, `sketch3d.add_rectangle` and
`sketch3d.add_polygon`.

### 3D sketch commands > Linked references of 3D sketches

`sketch3d.add_point`'s `source`, `sketch3d.add_line`'s and
`sketch3d.add_arc`'s `start_source` and `end_source`, an `attach` relation
of `sketch3d.add_constraint` and an `on_face` relation (`{"type":
"on_face", "point": "p3", "source": {...}}`) take every source: a curve
source puts the point on the curve, a face on the face. A record nothing
uses any more goes with its last user (also when its last relation is
removed or its last point deleted).
