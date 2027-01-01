{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.add_point",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.add_point.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.add_point.json)

3D sketch commands \> Drawing in a 3D sketch

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.add_point.json)

## Native command JSON Schema

A new point. Result: made. Its reference: model\_reference \{"command": "sketch3d.add\_point"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number \| string `) | Yes | Where: \[x, y, z\]; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) | minItems: ` 3 `; maxItems: ` 3 ` |
| ` cmd ` | ` "sketch3d.add_point" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` fixed ` | ` boolean ` | No | Fixed where it is | default: ` false ` |
| ` source ` | ` string \| object ` | No | Attached to a source point, or put on a source curve or face: "origin", or an object that names its kind by its keys (\{"body", "vertex"\}, \{"body", "edge", "at"\}, \{"body", "face"\}, \{"sketch", "point"\}, \{"sketch", "curve", "at"\}, \{"feature"\}), with "occurrence" (and "context") for another component's geometry |  |
| ` unlink_if_moved ` | ` boolean ` | No | While the sketch is edited: a source that a later feature (a joint) moves relative to the sketch's component is left out and the point stays where it is given, instead of refused; notes say so | default: ` false ` |


### Structure: ` at `

- ` Array item ` — ` number \| string `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      "w",
      0,
      "h"
    ],
    "cmd": "sketch3d.add_point",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A new point. Result: made. Its reference: model_reference {\"command\": \"sketch3d.add_point\"}.",
  "examples": [
    {
      "at": [
        "w",
        0,
        "h"
      ],
      "cmd": "sketch3d.add_point",
      "sketch": "F1"
    }
  ],
  "properties": {
    "at": {
      "description": "Where: [x, y, z]; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
      "items": {
        "type": [
          "number",
          "string"
        ]
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "sketch3d.add_point"
    },
    "fixed": {
      "default": false,
      "description": "Fixed where it is",
      "type": "boolean"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "source": {
      "description": "Attached to a source point, or put on a source curve or face: \"origin\", or an object that names its kind by its keys ({\"body\", \"vertex\"}, {\"body\", \"edge\", \"at\"}, {\"body\", \"face\"}, {\"sketch\", \"point\"}, {\"sketch\", \"curve\", \"at\"}, {\"feature\"}), with \"occurrence\" (and \"context\") for another component's geometry",
      "type": [
        "string",
        "object"
      ]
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
    "at"
  ],
  "title": "sketch3d.add_point",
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
| `sketch3d.add_point` | `at` [x, y, z] (its coordinates may be expressions; a point id is refused), `source` (optional: a [linked source](#sources-of-linked-references): a source point the point is attached to, a source curve it is put on, a face of a body it lies on, a construction point), `fixed` (default false: a Fix where it is) | `made` the point; `Add Point` |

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

- **Refused in words**, the sketch as it was: an expression that does not
  evaluate (`at.x: …`); a text where the command makes no point of its own,
  a place only: a three-point arc's `through`, a three-point rectangle's
  `c`, a circumscribed polygon's `vertex`, a text's `at` and `frame`
  (`through: the command makes no point of its own there, so its
  coordinates cannot follow parameters: give numbers, and dimension a point
  afterwards`); `sketch3d.add_point`'s `at` given as a point id. On a point
  that is also fixed or attached the solve refuses a contradiction, or
  lists the redundant dimension in `status`'s `redundant`.

### 3D sketch commands > Linked references of 3D sketches

`sketch3d.add_point`'s `source`, `sketch3d.add_line`'s and
`sketch3d.add_arc`'s `start_source` and `end_source`, an `attach` relation
of `sketch3d.add_constraint` and an `on_face` relation (`{"type":
"on_face", "point": "p3", "source": {...}}`) take every source: a curve
source puts the point on the curve, a face on the face. A record nothing
uses any more goes with its last user (also when its last relation is
removed or its last point deleted).
