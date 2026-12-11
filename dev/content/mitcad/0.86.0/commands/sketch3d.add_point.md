{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch3d.add_point",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch3d.add_point.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch3d.add_point.json)

3D sketches: \`spatial\_sketch\` and \`sketch3d\`

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch3d.add_point.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

3D sketches: `spatial_sketch` and `sketch3d`

| Command | Fields | Result |
|---|---|---|
| `sketch3d.add_point` | `at` [x, y, z] (its coordinates may be expressions, mitcad#1912), `source` (optional: a source point the point is attached to, or a source curve or a face of a body it is put on; see "Linked references" and "Points on faces" below), `fixed` (default false: a Fix where it is) | `made` the point |

## Construction points offset from a face and at coordinates

**A 3D sketch's linked point at a construction point**: the source
`{"datum": "F7"}` (with `link` or `occurrence` for another component's, as
the other sources) attaches a point of a 3D sketch to a construction point
(`sketch3d.add_point`, `add_line`'s `start_source` and `end_source`, and
the others that take sources). It is a point (`kind` `point` in the
sketch's `references`), takes no `at`, and is found again on every
evaluation, so that a route made of the sketch's lines follows the point
when it moves and a Pipe along the route is made again along it. A
source that names anything but a construction point is refused. Converted
to a planar sketch, it becomes the projection of the point (mitcad#3238).

### 3D sketches: `spatial_sketch` and `sketch3d` > Linked references of 3D sketches

`sketch3d.add_point`'s `source`, `sketch3d.add_line`'s and
`sketch3d.add_arc`'s `start_source` and `end_source`, and an `attach`
relation of `sketch3d.add_constraint` take every source: a curve source
puts the point on the curve. `sketch3d.detach` removes a point's
attachment or its relations with reference curves, and a record nothing
uses any more goes with its last user (also when its last relation is
removed or its last point deleted). The `sketch3d` query lists the records
in `references`: [{`id` (`k3` or `c7`), `kind` (`point`, `curve`, or
`face` for an On Face relation, mitcad#1549),
`source`, `body`, `occurrence` (the link's source path), `mode` (`include`
or `project`), `users` (the attached point, or the relations with the
reference curve), `status` (`ok`, `failed` with its `message`, or `unknown`
when the last evaluation stopped before it)}].

### 3D sketches: `spatial_sketch` and `sketch3d` > Points on faces of 3D sketches

`sketch3d.add_point`'s `source`, `sketch3d.add_line`'s and
`sketch3d.add_arc`'s `start_source` and `end_source`, and an `on_face`
relation of `sketch3d.add_constraint` (`{"type": "on_face", "point":
"p3", "source": {...}}`) put a point on a face. `sketch3d.detach` removes
a point's On Face relations with its other links. The `sketch3d` query
lists each On Face relation in `constraints` and in `references` with
`kind` `face`, its `body`, `occurrence`, `users` (the point) and `status`.

## Point coordinates as expressions in 3D sketches

A 3D sketch's drawing commands take coordinates written as expressions as
the planar ones do ([Point coordinates as
expressions](#point-coordinates-as-expressions-mitcad1897)): a new point's
`[x, y, z]` coordinate is a number (millimetres in the sketch's frame) or a
text, an expression of the document's parameters read as a dimension's
value is (`["w", 0, "h / 2"]`). The fields: `sketch3d.add_point`'s `at`,
and the point inputs of `sketch3d.add_line`, `sketch3d.add_arc` (`start`,
`end`, a centre arc's `center`), `sketch3d.add_circle`,
`sketch3d.add_spline`, `sketch3d.add_ellipse`, `sketch3d.add_rectangle`
and `sketch3d.add_polygon`.

- **Refused in words**, the sketch as it was: an expression that does not
  evaluate (`at.x: …`); a text where the command makes no point of its own,
  a place only: a three-point arc's `through`, a three-point rectangle's
  `c`, a circumscribed polygon's `vertex`, a text's `at` and `frame`
  (`through: the command makes no point of its own there, so its
  coordinates cannot follow parameters: give numbers, and dimension a point
  afterwards`); `sketch3d.add_point`'s `at` given as a point id. On a point
  that is also fixed or attached the solve refuses a contradiction, or
  lists the redundant dimension in `status`'s `redundant`.
