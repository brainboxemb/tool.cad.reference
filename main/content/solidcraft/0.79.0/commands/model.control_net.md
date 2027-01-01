{
  "referenceBackend": "solidcraft",
  "referenceCategory": "model",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "model.control_net",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/model.control_net.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/model.control_net.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/model.control_net.json)

## Input JSON Schema

The control net of the B-spline surface a face lies on: its control points, weights, knots and degrees, which points are one point, and whether an edit of the net would take the face. Read-only.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | [` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` object ` | Yes | The face: a point \[x,y,z\] on it, \`\{"name": face name\}\` (\`model.faces\`) or \`\{"index": k\}\`, its index in the body's faces. |  |
| ` body ` | ` string \| null ` | No | The body (needed with \`\{"index": k\}\`; else it narrows a point or a name to its faces). | default: ` null `; minLength: ` 1 ` |
| ` edit ` | ` boolean \| null ` | No | Read the net Edit Face moves (\`surface.edit\_face\`): an analytic face's exact NURBS form, where the plain read refuses it. | default: ` null ` |
| ` frame ` | ` enum ` | No | The frame the control points are in: \`world\` (default; where the body is placed) or \`component\` (the body's own component's frame). | default: ` null `; enum: ` ["world", "component", null] ` |


### Structure: ` face `

- ` oneOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` oneOf 2 ` — ` object `
    - ` name ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
- ` oneOf 3 ` — ` object `
    - ` index ` — ` integer ` (required in this object): minimum: ` 0 `

### Referenced types

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Point3": {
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
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The control net of the B-spline surface a face lies on: its control points, weights, knots\nand degrees, which points are one point, and whether an edit of the net would take the face.\nRead-only.",
  "properties": {
    "body": {
      "default": null,
      "description": "The body (needed with `{\"index\": k}`; else it narrows a point or a name to its faces).",
      "minLength": 1,
      "type": [
        "string",
        "null"
      ]
    },
    "edit": {
      "default": null,
      "description": "Read the net Edit Face moves (`surface.edit_face`): an analytic face's exact NURBS form,\nwhere the plain read refuses it.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "face": {
      "description": "The face: a point [x,y,z] on it, `{\"name\": face name}` (`model.faces`) or\n`{\"index\": k}`, its index in the body's faces.",
      "oneOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "additionalProperties": false,
          "properties": {
            "name": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            }
          },
          "required": [
            "name"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "index": {
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "index"
          ],
          "type": "object"
        }
      ]
    },
    "frame": {
      "default": null,
      "description": "The frame the control points are in: `world` (default; where the body is placed) or\n`component` (the body's own component's frame).",
      "enum": [
        "world",
        "component",
        null
      ]
    }
  },
  "required": [
    "face"
  ],
  "title": "ControlNetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`model.control\_net\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name. |  |
| ` clamped ` | [` Uv4 `](#output-json-schema-type-uv4) | Yes | Whether each knot vector's first and last \`degree + 1\` knots are each one value. |  |
| ` control_points ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | \`control\_points\[i\]\[j\]\`: the point of u index \`i\` and v index \`j\`, in mm. |  |
| ` count ` | [` Uv `](#output-json-schema-type-uv) | Yes | Control points along u and along v. |  |
| ` degree ` | [` Uv `](#output-json-schema-type-uv) | Yes |  |  |
| ` distinct_knots ` | [` Uv3 `](#output-json-schema-type-uv3) | Yes | The knot values each knot vector holds, ascending, with their multiplicities. |  |
| ` domain ` | [` Uv5 `](#output-json-schema-type-uv5) | Yes | The surface's natural parameter range along u and along v. |  |
| ` editable ` | [` NetEditable `](#output-json-schema-type-neteditable) | Yes |  |  |
| ` face ` | ` integer ` | Yes | The face's index in the body. | minimum: ` 0 `; format: ` "uint" ` |
| ` face_name ` | ` string \| null ` | Yes | The face's name (\`model.faces\`), when it has one. |  |
| ` frame ` | [` NetFrame `](#output-json-schema-type-netframe) | Yes | The frame \`control\_points\` are in. |  |
| ` knots ` | [` Uv2 `](#output-json-schema-type-uv2) | Yes | The knot vectors, each \`count + degree + 1\` long. |  |
| ` periodic ` | [` Uv4 `](#output-json-schema-type-uv4) | Yes | Whether each knot vector is periodic (unclamped, its knots one period apart at both ends). |  |
| ` same_sense ` | ` boolean \| null ` | Yes | Whether the face's outward normal is its surface's natural normal (∂S/∂u × ∂S/∂v); null for a face no shell uses. |  |
| ` surface ` | [` NetSurface `](#output-json-schema-type-netsurface) | Yes |  |  |
| ` ties ` | ` array ` of (` array ` of (` array ` of (` integer `))) | Yes | Groups of points that are one point (a closed surface's seam, a collapsed edge), each as \[i, j\] indices. |  |
| ` trimmed ` | ` boolean ` | Yes | Whether the face is less than its surface's whole natural box (the net is the whole surface's all the same). |  |
| ` version ` | ` integer ` | Yes | The reply's version (\[\`NET\_VERSION\`\]). | minimum: ` 0 `; format: ` "uint32" ` |
| ` weights ` | ` array \| null ` | Yes | Each point's weight, laid out as \`control\_points\`, for a rational surface; else null. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` control_points `

- ` Array item ` — ` array ` of (` array ` of (` number `))
    - ` Array item ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` ties `

- ` Array item ` — ` array ` of (` array ` of (` integer `))
    - ` Array item ` — ` array ` of (` integer `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` weights `

- ` Array item ` — ` array ` of (` number `)
    - ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Output JSON Schema type DistinctKnot

` object `

A knot value and how many times it is repeated.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` multiplicity ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` value ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NetEditable

` object `

Whether an edit of the control net would take the face as it is.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` ok ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | ` string \| null ` | No | Why not, when not: \`trimmed\` (the face is less than its whole surface), \`periodic\` or \`unclamped\` (the knots are not clamped at both ends). |  |


#### Output JSON Schema type NetFrame

` "world" ` \| ` "component" `

Which frame the control points are given in.

- ` oneOf 1 ` — ` "world" `: Where the body is placed in the assembly.
- ` oneOf 2 ` — ` "component" `: The body's own component's frame, as it is modelled.

#### Output JSON Schema type NetSurface

` "spline" ` \| ` "rational_spline" `

The kind of B-spline surface a net places.

- ` oneOf 1 ` — ` "spline" `: Every weight 1.
- ` oneOf 2 ` — ` "rational_spline" `: Weighted points (\`weights\`).

#### Output JSON Schema type Uv

` object `

One value for u and one for v.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` u ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` v ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Uv2

` object `

One value for u and one for v.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` u ` | ` array ` of (` number `) | Yes |  |  |
| ` v ` | ` array ` of (` number `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Uv3

` object `

One value for u and one for v.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` u ` | ` array ` of ([` DistinctKnot `](#output-json-schema-type-distinctknot)) | Yes |  |  |
| ` v ` | ` array ` of ([` DistinctKnot `](#output-json-schema-type-distinctknot)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Uv4

` object `

One value for u and one for v.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` u ` | ` boolean ` | Yes |  |  |
| ` v ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Uv5

` object `

One value for u and one for v.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` u ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` v ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "DistinctKnot": {
      "description": "A knot value and how many times it is repeated.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "multiplicity": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "value": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value",
        "multiplicity"
      ],
      "type": "object"
    },
    "NetEditable": {
      "description": "Whether an edit of the control net would take the face as it is.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "ok": {
          "type": "boolean"
        },
        "reason": {
          "description": "Why not, when not: `trimmed` (the face is less than its whole surface), `periodic` or\n`unclamped` (the knots are not clamped at both ends).",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "ok"
      ],
      "type": "object"
    },
    "NetFrame": {
      "description": "Which frame the control points are given in.",
      "oneOf": [
        {
          "const": "world",
          "description": "Where the body is placed in the assembly.",
          "type": "string"
        },
        {
          "const": "component",
          "description": "The body's own component's frame, as it is modelled.",
          "type": "string"
        }
      ]
    },
    "NetSurface": {
      "description": "The kind of B-spline surface a net places.",
      "oneOf": [
        {
          "const": "spline",
          "description": "Every weight 1.",
          "type": "string"
        },
        {
          "const": "rational_spline",
          "description": "Weighted points (`weights`).",
          "type": "string"
        }
      ]
    },
    "Uv": {
      "description": "One value for u and one for v.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "u": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "v": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "u",
        "v"
      ],
      "type": "object"
    },
    "Uv2": {
      "description": "One value for u and one for v.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "u": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        },
        "v": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        }
      },
      "required": [
        "u",
        "v"
      ],
      "type": "object"
    },
    "Uv3": {
      "description": "One value for u and one for v.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "u": {
          "items": {
            "$ref": "#/$defs/DistinctKnot"
          },
          "type": "array"
        },
        "v": {
          "items": {
            "$ref": "#/$defs/DistinctKnot"
          },
          "type": "array"
        }
      },
      "required": [
        "u",
        "v"
      ],
      "type": "object"
    },
    "Uv4": {
      "description": "One value for u and one for v.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "u": {
          "type": "boolean"
        },
        "v": {
          "type": "boolean"
        }
      },
      "required": [
        "u",
        "v"
      ],
      "type": "object"
    },
    "Uv5": {
      "description": "One value for u and one for v.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "u": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "v": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "u",
        "v"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `model.control_net` returns.",
  "properties": {
    "body": {
      "description": "The body, by name.",
      "type": "string"
    },
    "clamped": {
      "$ref": "#/$defs/Uv4",
      "description": "Whether each knot vector's first and last `degree + 1` knots are each one value."
    },
    "control_points": {
      "description": "`control_points[i][j]`: the point of u index `i` and v index `j`, in mm.",
      "items": {
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "type": "array"
      },
      "type": "array"
    },
    "count": {
      "$ref": "#/$defs/Uv",
      "description": "Control points along u and along v."
    },
    "degree": {
      "$ref": "#/$defs/Uv"
    },
    "distinct_knots": {
      "$ref": "#/$defs/Uv3",
      "description": "The knot values each knot vector holds, ascending, with their multiplicities."
    },
    "domain": {
      "$ref": "#/$defs/Uv5",
      "description": "The surface's natural parameter range along u and along v."
    },
    "editable": {
      "$ref": "#/$defs/NetEditable"
    },
    "face": {
      "description": "The face's index in the body.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "face_name": {
      "description": "The face's name (`model.faces`), when it has one.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frame": {
      "$ref": "#/$defs/NetFrame",
      "description": "The frame `control_points` are in."
    },
    "knots": {
      "$ref": "#/$defs/Uv2",
      "description": "The knot vectors, each `count + degree + 1` long."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "periodic": {
      "$ref": "#/$defs/Uv4",
      "description": "Whether each knot vector is periodic (unclamped, its knots one period apart at both ends)."
    },
    "same_sense": {
      "description": "Whether the face's outward normal is its surface's natural normal (∂S/∂u × ∂S/∂v); null\nfor a face no shell uses.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "surface": {
      "$ref": "#/$defs/NetSurface"
    },
    "ties": {
      "description": "Groups of points that are one point (a closed surface's seam, a collapsed edge), each\nas [i, j] indices.",
      "items": {
        "items": {
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "type": "array"
      },
      "type": "array"
    },
    "trimmed": {
      "description": "Whether the face is less than its surface's whole natural box (the net is the whole\nsurface's all the same).",
      "type": "boolean"
    },
    "version": {
      "description": "The reply's version ([`NET_VERSION`]).",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "weights": {
      "description": "Each point's weight, laid out as `control_points`, for a rational surface; else null.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "type": "array"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "required": [
    "version",
    "body",
    "face",
    "face_name",
    "frame",
    "surface",
    "trimmed",
    "same_sense",
    "degree",
    "count",
    "knots",
    "distinct_knots",
    "clamped",
    "periodic",
    "domain",
    "control_points",
    "weights",
    "ties",
    "editable"
  ],
  "title": "ControlNet",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
face: [x,y,z] a point on the face | {"name": face name from model.faces} | {"index": k} (needs `body`); body?: name (narrows a point or a name to its faces); frame?: world (default: where the body is placed) | component (the body's own component's frame). → the control net of the B-spline surface the face lies on: version, body, face, face_name, frame, surface (spline|rational_spline), trimmed (the face is less than its whole surface; the net is the whole surface's), same_sense (the face's outward normal is ∂S/∂u × ∂S/∂v), degree {u,v}, count {u,v}, knots {u,v}, distinct_knots {u,v: [{value, multiplicity}]}, clamped {u,v}, periodic {u,v}, domain {u,v: [start, end]}, control_points[i][j] (i the u index, j the v index; mm), weights (laid out as control_points; null unless rational), ties ([[i,j]…] groups of points that are one point) and editable {ok, reason?: trimmed|periodic|unclamped}. A face on a plane, an analytic surface, a blend or a sweep has no control net and is refused, naming its surface; edit?: true reads the net surface.edit_face moves instead, an analytic face's exact NURBS form (same_sense null)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "spline_cv",
  "id": "model.control_net",
  "label": "Read Control Net",
  "panel": "",
  "params": "face: [x,y,z] a point on the face | {\"name\": face name from model.faces} | {\"index\": k} (needs `body`); body?: name (narrows a point or a name to its faces); frame?: world (default: where the body is placed) | component (the body's own component's frame). → the control net of the B-spline surface the face lies on: version, body, face, face_name, frame, surface (spline|rational_spline), trimmed (the face is less than its whole surface; the net is the whole surface's), same_sense (the face's outward normal is ∂S/∂u × ∂S/∂v), degree {u,v}, count {u,v}, knots {u,v}, distinct_knots {u,v: [{value, multiplicity}]}, clamped {u,v}, periodic {u,v}, domain {u,v: [start, end]}, control_points[i][j] (i the u index, j the v index; mm), weights (laid out as control_points; null unless rational), ties ([[i,j]…] groups of points that are one point) and editable {ok, reason?: trimmed|periodic|unclamped}. A face on a plane, an analytic surface, a blend or a sweep has no control net and is refused, naming its surface; edit?: true reads the net surface.edit_face moves instead, an analytic face's exact NURBS form (same_sense null)",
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
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
