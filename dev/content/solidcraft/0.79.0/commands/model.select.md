{
  "referenceBackend": "solidcraft",
  "referenceCategory": "model",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "model.select",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/model.select.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/model.select.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/model.select.json)

## Input JSON Schema

Find faces or edges of the model by what they are and where they lie, on one consistent state of the design, and return their persistent names. Every filter given must hold; \`furthest\` applies last, to what the others kept.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` SelectKind `](#input-json-schema-type-selectkind) | Yes | \`face\` or \`edge\`. |  |
| ` adjacent_to ` | ` array \| null ` | No | Faces: those that share an edge with every face named here. Edges: those that bound every face named here (two names: the edges between those two faces). Persistent face names, as \`model.faces\` and this command return them, of the body searched (1 to 16). | default: ` null `; minItems: ` 1 `; maxItems: ` 16 ` |
| ` angle_tolerance ` | ` number \| null ` | No | How far a direction in \`normal\` or \`axis\` may be off, in degrees (default 0.5, at most 45). | default: ` null `; format: ` "double" ` |
| ` area ` | [` Range `](#input-json-schema-type-range) \| ` null ` | No | Faces only: the area range (mm²). |  |
| ` axis ` | [` Direction3 `](#input-json-schema-type-direction3) \| ` null ` | No | Faces: cylindrical and conical faces whose axis runs this way, either sense. Edges: straight edges that run this way and circular edges whose axis does, either sense. |  |
| ` body ` | ` string \| null ` | No | Only this body (default: every solid body; mesh bodies have no faces or edges to name). | default: ` null `; minLength: ` 1 `; maxLength: ` 512 ` |
| ` feature ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | Only faces this feature made (a pattern's or mirror's copy counts as the copy's), and the edges of such faces: the feature's id or name. |  |
| ` furthest ` | [` Direction3 `](#input-json-schema-type-direction3) \| ` null ` | No | Keep only what lies furthest along this direction (\`\[0, 0, 1\]\`: the highest; \`\[0, 0, -1\]\`: the lowest): the candidates whose furthest point along it is greatest. Of faces tied there, those whose outward normal at that point is this direction win where any does (a box's top, not the sides that meet it at the top edge; a cylinder's side along a radial direction, not its caps); of edges tied there, those whose nearest point is furthest too. Ties that are left are all kept. A face is measured on its boundary, where a plane's, cylinder's or cone's extremes lie, so it must be one of those (filter by \`type\` first). Straight and circular edges are measured in closed form; other curves are sampled, and \`reach\_slack\` says by how much the reach may then be short. |  |
| ` length ` | [` Range `](#input-json-schema-type-range) \| ` null ` | No | Edges only: the length range (mm). |  |
| ` mode ` | [` SelectMode `](#input-json-schema-type-selectmode) \| ` null ` | No | \`all\` (default) returns every match; \`one\` returns exactly one or refuses, naming every candidate and what tells them apart. |  |
| ` normal ` | [` Direction3 `](#input-json-schema-type-direction3) \| ` null ` | No | Faces only: planar faces whose outward normal points this way (within \`angle\_tolerance\`). |  |
| ` type ` | [` GeometryType `](#input-json-schema-type-geometrytype) \| ` null ` | No | Only faces or edges on this geometry: plane, cylinder, cone, sphere, torus, spline or other for a face; line, circle, ellipse, polyline, spline or other for an edge. | default: ` null ` |


### Structure: ` adjacent_to `

- ` Array item ` — ` string `

### Structure: ` area `

- ` anyOf 1 ` — [` Range `](#input-json-schema-type-range)
- ` anyOf 2 ` — ` null `

### Structure: ` axis `

- ` anyOf 1 ` — [` Direction3 `](#input-json-schema-type-direction3)
- ` anyOf 2 ` — ` null `

### Structure: ` feature `

- ` anyOf 1 ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 2 ` — ` null `

### Structure: ` furthest `

- ` anyOf 1 ` — [` Direction3 `](#input-json-schema-type-direction3)
- ` anyOf 2 ` — ` null `

### Structure: ` length `

- ` anyOf 1 ` — [` Range `](#input-json-schema-type-range)
- ` anyOf 2 ` — ` null `

### Structure: ` mode `

- ` anyOf 1 ` — [` SelectMode `](#input-json-schema-type-selectmode)
- ` anyOf 2 ` — ` null `

### Structure: ` normal `

- ` anyOf 1 ` — [` Direction3 `](#input-json-schema-type-direction3)
- ` anyOf 2 ` — ` null `

### Structure: ` type `

- ` anyOf 1 ` — [` GeometryType `](#input-json-schema-type-geometrytype)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type GeometryType

` "plane" ` \| ` "cylinder" ` \| ` "cone" ` \| ` "sphere" ` \| ` "torus" ` \| ` "spline" ` \| ` "line" ` \| ` "circle" ` \| ` "ellipse" ` \| ` "polyline" ` \| ` "other" `

The geometry a face or an edge lies on, as \`model.faces\` (\`surface\_type\`) and the kernel name it.

- ` oneOf 1 ` — ` "plane" `: A face on a plane.
- ` oneOf 2 ` — ` "cylinder" `: A face on a cylinder.
- ` oneOf 3 ` — ` "cone" `: A face on a cone.
- ` oneOf 4 ` — ` "sphere" `: A face on a sphere.
- ` oneOf 5 ` — ` "torus" `: A face on a torus.
- ` oneOf 6 ` — ` "spline" `: A face or an edge held as a B-spline or NURBS.
- ` oneOf 7 ` — ` "line" `: A straight edge.
- ` oneOf 8 ` — ` "circle" `: A circular edge, whole or an arc.
- ` oneOf 9 ` — ` "ellipse" `: An elliptical edge, whole or an arc.
- ` oneOf 10 ` — ` "polyline" `: An edge of straight pieces end to end.
- ` oneOf 11 ` — ` "other" `: Any other face or edge.

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type Range

` object `

A range of a measure: either end may be left out. Both ends count as inside.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` number \| null ` | No | The greatest value kept. | default: ` null `; format: ` "double" ` |
| ` min ` | ` number \| null ` | No | The least value kept. | default: ` null `; format: ` "double" ` |


#### Input JSON Schema type SelectKind

` string `

What to find. enum: ` ["face", "edge"] `


#### Input JSON Schema type SelectMode

` "all" ` \| ` "one" `

How many matches the call accepts.

- ` oneOf 1 ` — ` "all" `: Every match, none included.
- ` oneOf 2 ` — ` "one" `: Exactly one match. None, or more than one, refuses the call, naming every candidate with what tells them apart; the first is never picked.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Direction3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
    },
    "GeometryType": {
      "description": "The geometry a face or an edge lies on, as `model.faces` (`surface_type`) and the kernel name it.",
      "oneOf": [
        {
          "const": "plane",
          "description": "A face on a plane.",
          "type": "string"
        },
        {
          "const": "cylinder",
          "description": "A face on a cylinder.",
          "type": "string"
        },
        {
          "const": "cone",
          "description": "A face on a cone.",
          "type": "string"
        },
        {
          "const": "sphere",
          "description": "A face on a sphere.",
          "type": "string"
        },
        {
          "const": "torus",
          "description": "A face on a torus.",
          "type": "string"
        },
        {
          "const": "spline",
          "description": "A face or an edge held as a B-spline or NURBS.",
          "type": "string"
        },
        {
          "const": "line",
          "description": "A straight edge.",
          "type": "string"
        },
        {
          "const": "circle",
          "description": "A circular edge, whole or an arc.",
          "type": "string"
        },
        {
          "const": "ellipse",
          "description": "An elliptical edge, whole or an arc.",
          "type": "string"
        },
        {
          "const": "polyline",
          "description": "An edge of straight pieces end to end.",
          "type": "string"
        },
        {
          "const": "other",
          "description": "Any other face or edge.",
          "type": "string"
        }
      ]
    },
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "Range": {
      "additionalProperties": false,
      "description": "A range of a measure: either end may be left out. Both ends count as inside.",
      "properties": {
        "max": {
          "default": null,
          "description": "The greatest value kept.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "min": {
          "default": null,
          "description": "The least value kept.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "SelectKind": {
      "description": "What to find.",
      "enum": [
        "face",
        "edge"
      ],
      "type": "string"
    },
    "SelectMode": {
      "description": "How many matches the call accepts.",
      "oneOf": [
        {
          "const": "all",
          "description": "Every match, none included.",
          "type": "string"
        },
        {
          "const": "one",
          "description": "Exactly one match. None, or more than one, refuses the call, naming every candidate with\nwhat tells them apart; the first is never picked.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Find faces or edges of the model by what they are and where they lie, on one consistent state\nof the design, and return their persistent names. Every filter given must hold; `furthest`\napplies last, to what the others kept.",
  "properties": {
    "adjacent_to": {
      "default": null,
      "description": "Faces: those that share an edge with every face named here. Edges: those that bound every\nface named here (two names: the edges between those two faces). Persistent face names, as\n`model.faces` and this command return them, of the body searched (1 to 16).",
      "items": {
        "type": "string"
      },
      "maxItems": 16,
      "minItems": 1,
      "type": [
        "array",
        "null"
      ]
    },
    "angle_tolerance": {
      "default": null,
      "description": "How far a direction in `normal` or `axis` may be off, in degrees (default 0.5, at most 45).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "area": {
      "anyOf": [
        {
          "$ref": "#/$defs/Range"
        },
        {
          "type": "null"
        }
      ],
      "description": "Faces only: the area range (mm²)."
    },
    "axis": {
      "anyOf": [
        {
          "$ref": "#/$defs/Direction3"
        },
        {
          "type": "null"
        }
      ],
      "description": "Faces: cylindrical and conical faces whose axis runs this way, either sense. Edges:\nstraight edges that run this way and circular edges whose axis does, either sense."
    },
    "body": {
      "default": null,
      "description": "Only this body (default: every solid body; mesh bodies have no faces or edges to name).",
      "maxLength": 512,
      "minLength": 1,
      "type": [
        "string",
        "null"
      ]
    },
    "feature": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdOrName"
        },
        {
          "type": "null"
        }
      ],
      "description": "Only faces this feature made (a pattern's or mirror's copy counts as the copy's), and the\nedges of such faces: the feature's id or name."
    },
    "furthest": {
      "anyOf": [
        {
          "$ref": "#/$defs/Direction3"
        },
        {
          "type": "null"
        }
      ],
      "description": "Keep only what lies furthest along this direction (`[0, 0, 1]`: the highest; `[0, 0, -1]`:\nthe lowest): the candidates whose furthest point along it is greatest. Of faces tied\nthere, those whose outward normal at that point is this direction win where any does (a\nbox's top, not the sides that meet it at the top edge; a cylinder's side along a radial\ndirection, not its caps); of edges tied there, those whose nearest point is furthest too.\nTies that are left are all kept. A face is measured on its boundary, where a plane's,\ncylinder's or cone's extremes lie, so it must be one of those (filter by `type` first).\nStraight and circular edges are measured in closed form; other curves are sampled, and\n`reach_slack` says by how much the reach may then be short."
    },
    "kind": {
      "$ref": "#/$defs/SelectKind",
      "description": "`face` or `edge`."
    },
    "length": {
      "anyOf": [
        {
          "$ref": "#/$defs/Range"
        },
        {
          "type": "null"
        }
      ],
      "description": "Edges only: the length range (mm)."
    },
    "mode": {
      "anyOf": [
        {
          "$ref": "#/$defs/SelectMode"
        },
        {
          "type": "null"
        }
      ],
      "description": "`all` (default) returns every match; `one` returns exactly one or refuses, naming every\ncandidate and what tells them apart."
    },
    "normal": {
      "anyOf": [
        {
          "$ref": "#/$defs/Direction3"
        },
        {
          "type": "null"
        }
      ],
      "description": "Faces only: planar faces whose outward normal points this way (within `angle_tolerance`)."
    },
    "type": {
      "anyOf": [
        {
          "$ref": "#/$defs/GeometryType"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Only faces or edges on this geometry: plane, cylinder, cone, sphere, torus, spline or other\nfor a face; line, circle, ellipse, polyline, spline or other for an edge."
    }
  },
  "required": [
    "kind"
  ],
  "title": "SelectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`model.select\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes | How many matched. | minimum: ` 0 `; format: ` "uint" ` |
| ` kind ` | [` SelectKind `](#output-json-schema-type-selectkind) | Yes | What was searched for. |  |
| ` matches ` | ` array ` of ([` Selected `](#output-json-schema-type-selected)) | Yes | The matches, by body in the model's order and then by index. With \`mode: one\`, exactly one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` matches `

- ` Array item ` — [` Selected `](#output-json-schema-type-selected)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type GeometryType

` "plane" ` \| ` "cylinder" ` \| ` "cone" ` \| ` "sphere" ` \| ` "torus" ` \| ` "spline" ` \| ` "line" ` \| ` "circle" ` \| ` "ellipse" ` \| ` "polyline" ` \| ` "other" `

The geometry a face or an edge lies on, as \`model.faces\` (\`surface\_type\`) and the kernel name it.

- ` oneOf 1 ` — ` "plane" `: A face on a plane.
- ` oneOf 2 ` — ` "cylinder" `: A face on a cylinder.
- ` oneOf 3 ` — ` "cone" `: A face on a cone.
- ` oneOf 4 ` — ` "sphere" `: A face on a sphere.
- ` oneOf 5 ` — ` "torus" `: A face on a torus.
- ` oneOf 6 ` — ` "spline" `: A face or an edge held as a B-spline or NURBS.
- ` oneOf 7 ` — ` "line" `: A straight edge.
- ` oneOf 8 ` — ` "circle" `: A circular edge, whole or an arc.
- ` oneOf 9 ` — ` "ellipse" `: An elliptical edge, whole or an arc.
- ` oneOf 10 ` — ` "polyline" `: An edge of straight pieces end to end.
- ` oneOf 11 ` — ` "other" `: Any other face or edge.

#### Output JSON Schema type MadeBy

` object `

The feature that made a face, as its name says.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string \| null ` | Yes | Its name; \`null\` when the design has no feature of that id (one deleted since). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SelectKind

` string `

What to find. enum: ` ["face", "edge"] `


#### Output JSON Schema type Selected

` object `

One face or edge found.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body it is on. |  |
| ` index ` | ` integer ` | Yes | Its index on the body, which changes when the body is rebuilt differently. | minimum: ` 0 `; format: ` "uint" ` |
| ` made_by ` | ` array ` of ([` MadeBy `](#output-json-schema-type-madeby)) | Yes | The feature that made it (a face), as its name says; for an edge, the features that made the faces it bounds. |  |
| ` name ` | ` string \| null ` | Yes | Its persistent name: what fillets, sketches on faces, \`face.delete\` and other commands take, and what stays with it through upstream edits. \`null\` when it has none. |  |
| ` point ` | ` array \| null ` | Yes | A point on it that picks it: a face's interior point, an edge's midpoint. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` type ` | [` GeometryType `](#output-json-schema-type-geometrytype) | Yes | The geometry it lies on. |  |
| ` area ` | ` number \| null ` | No | A face's area (mm²). | format: ` "double" ` |
| ` axis ` | ` array \| null ` | No | A cylindrical or conical face's axis, a straight edge's direction from its start to its end, or a circular edge's axis (unit). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` length ` | ` number \| null ` | No | An edge's length (mm). | format: ` "double" ` |
| ` name_exact ` | ` boolean \| null ` | No | Whether the name follows the face's exact history (a face; \`false\` when it was worked out from the geometry). |  |
| ` normal ` | ` array \| null ` | No | A planar face's outward unit normal. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` reach ` | ` number \| null ` | No | With \`furthest\`: how far along that direction its furthest point lies (mm from the origin). | format: ` "double" ` |
| ` reach_nearest ` | ` number \| null ` | No | With \`furthest\`: how far along that direction its nearest point lies (mm from the origin). | format: ` "double" ` |
| ` reach_slack ` | ` number \| null ` | No | With \`furthest\`: how far \`reach\` may be short of the exact value (mm): 0 when every edge it was measured on is straight or circular, else the sampling chord of the other curves. | format: ` "double" ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "GeometryType": {
      "description": "The geometry a face or an edge lies on, as `model.faces` (`surface_type`) and the kernel name it.",
      "oneOf": [
        {
          "const": "plane",
          "description": "A face on a plane.",
          "type": "string"
        },
        {
          "const": "cylinder",
          "description": "A face on a cylinder.",
          "type": "string"
        },
        {
          "const": "cone",
          "description": "A face on a cone.",
          "type": "string"
        },
        {
          "const": "sphere",
          "description": "A face on a sphere.",
          "type": "string"
        },
        {
          "const": "torus",
          "description": "A face on a torus.",
          "type": "string"
        },
        {
          "const": "spline",
          "description": "A face or an edge held as a B-spline or NURBS.",
          "type": "string"
        },
        {
          "const": "line",
          "description": "A straight edge.",
          "type": "string"
        },
        {
          "const": "circle",
          "description": "A circular edge, whole or an arc.",
          "type": "string"
        },
        {
          "const": "ellipse",
          "description": "An elliptical edge, whole or an arc.",
          "type": "string"
        },
        {
          "const": "polyline",
          "description": "An edge of straight pieces end to end.",
          "type": "string"
        },
        {
          "const": "other",
          "description": "Any other face or edge.",
          "type": "string"
        }
      ]
    },
    "MadeBy": {
      "description": "The feature that made a face, as its name says.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The feature's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name; `null` when the design has no feature of that id (one deleted since).",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    },
    "SelectKind": {
      "description": "What to find.",
      "enum": [
        "face",
        "edge"
      ],
      "type": "string"
    },
    "Selected": {
      "description": "One face or edge found.",
      "properties": {
        "area": {
          "description": "A face's area (mm²).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "axis": {
          "description": "A cylindrical or conical face's axis, a straight edge's direction from its start to its\nend, or a circular edge's axis (unit).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "body": {
          "description": "The body it is on.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "Its index on the body, which changes when the body is rebuilt differently.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "length": {
          "description": "An edge's length (mm).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "made_by": {
          "description": "The feature that made it (a face), as its name says; for an edge, the features that made\nthe faces it bounds.",
          "items": {
            "$ref": "#/$defs/MadeBy"
          },
          "type": "array"
        },
        "name": {
          "description": "Its persistent name: what fillets, sketches on faces, `face.delete` and other commands take,\nand what stays with it through upstream edits. `null` when it has none.",
          "type": [
            "string",
            "null"
          ]
        },
        "name_exact": {
          "description": "Whether the name follows the face's exact history (a face; `false` when it was worked out\nfrom the geometry).",
          "type": [
            "boolean",
            "null"
          ]
        },
        "normal": {
          "description": "A planar face's outward unit normal.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "point": {
          "description": "A point on it that picks it: a face's interior point, an edge's midpoint.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "reach": {
          "description": "With `furthest`: how far along that direction its furthest point lies (mm from the origin).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "reach_nearest": {
          "description": "With `furthest`: how far along that direction its nearest point lies (mm from the origin).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "reach_slack": {
          "description": "With `furthest`: how far `reach` may be short of the exact value (mm): 0 when every edge it\nwas measured on is straight or circular, else the sampling chord of the other curves.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "type": {
          "$ref": "#/$defs/GeometryType",
          "description": "The geometry it lies on."
        }
      },
      "required": [
        "body",
        "name",
        "index",
        "point",
        "type",
        "made_by"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `model.select` returns.",
  "properties": {
    "count": {
      "description": "How many matched.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kind": {
      "$ref": "#/$defs/SelectKind",
      "description": "What was searched for."
    },
    "matches": {
      "description": "The matches, by body in the model's order and then by index. With `mode: one`, exactly one.",
      "items": {
        "$ref": "#/$defs/Selected"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "kind",
    "count",
    "matches"
  ],
  "title": "SelectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
kind: face|edge; body?: name (default every solid body); type?: plane|cylinder|cone|sphere|torus|spline|other (faces), line|circle|ellipse|polyline|spline|other (edges); normal?: [x,y,z] (faces: planar faces facing this way); axis?: [x,y,z] (faces: cylinders and cones about this axis; edges: straight edges along it, circles about it; either sense); furthest?: [x,y,z] (keep what reaches furthest along it; of faces tied there, those facing it there; of edges, those whose nearest point is furthest too; ties kept: [0,0,1] = a box's top and not its sides; faces must be plane, cylinder or cone); feature?: id|name (faces it made, a copy's by the copying feature; edges of those faces); area?: {min?, max?} (faces, mm²); length?: {min?, max?} (edges, mm); adjacent_to?: [face names] (faces sharing an edge with each; edges bounding each); angle_tolerance?: degrees (default 0.5); mode?: all|one (one: exactly one match, else refused naming every candidate) → {kind, count, matches: [{body, name (persistent), index, point (picks it), type, area|length, normal?, axis?, reach?, reach_nearest?, reach_slack? (with furthest), made_by: [{id, name}], name_exact?}]}. Every filter must hold; furthest applies last. Read-only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "model.select",
  "label": "Find Faces or Edges",
  "panel": "",
  "params": "kind: face|edge; body?: name (default every solid body); type?: plane|cylinder|cone|sphere|torus|spline|other (faces), line|circle|ellipse|polyline|spline|other (edges); normal?: [x,y,z] (faces: planar faces facing this way); axis?: [x,y,z] (faces: cylinders and cones about this axis; edges: straight edges along it, circles about it; either sense); furthest?: [x,y,z] (keep what reaches furthest along it; of faces tied there, those facing it there; of edges, those whose nearest point is furthest too; ties kept: [0,0,1] = a box's top and not its sides; faces must be plane, cylinder or cone); feature?: id|name (faces it made, a copy's by the copying feature; edges of those faces); area?: {min?, max?} (faces, mm²); length?: {min?, max?} (edges, mm); adjacent_to?: [face names] (faces sharing an edge with each; edges bounding each); angle_tolerance?: degrees (default 0.5); mode?: all|one (one: exactly one match, else refused naming every candidate) → {kind, count, matches: [{body, name (persistent), index, point (picks it), type, area|length, normal?, axis?, reach?, reach_nearest?, reach_slack? (with furthest), made_by: [{id, name}], name_exact?}]}. Every filter must hold; furthest applies last. Read-only",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
