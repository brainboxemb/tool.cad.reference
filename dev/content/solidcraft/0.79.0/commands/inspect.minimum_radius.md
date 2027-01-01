{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.minimum_radius",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.minimum_radius.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.minimum_radius.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.minimum_radius.json)

## Input JSON Schema

The smallest radius of curvature of each sketch curve, edge or face, and where it is. With none of \`curves\`, \`edges\` and \`faces\`: every face of every shown body. A pick finds only a shown body's edge or face.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Sketch curve ids, flat or 3D (the first 1000 are used). |  |
| ` edges ` | ` array \| null ` | No |  | minItems: ` 0 ` |
| ` faces ` | ` array \| null ` | No |  | minItems: ` 0 ` |
| ` sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) \| ` null ` | No | The sketch the curves are in (default: the one being edited). Read only with \`curves\`. |  |


### Structure: ` curves `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` edges `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

### Structure: ` faces `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchRef `](#input-json-schema-type-sketchref)
- ` anyOf 2 ` — ` null `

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

#### Input JSON Schema type SketchRef

` number \| string `

A sketch's feature id (a number) or its name.


#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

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
    },
    "SketchRef": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The smallest radius of curvature of each sketch curve, edge or face, and where it is. With\nnone of `curves`, `edges` and `faces`: every face of every shown body. A pick finds only a\nshown body's edge or face.",
  "properties": {
    "curves": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Sketch curve ids, flat or 3D (the first 1000 are used)."
    },
    "edges": {
      "items": {
        "$ref": "#/$defs/Point3"
      },
      "minItems": 0,
      "type": [
        "array",
        "null"
      ]
    },
    "faces": {
      "items": {
        "$ref": "#/$defs/Point3"
      },
      "minItems": 0,
      "type": [
        "array",
        "null"
      ]
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch the curves are in (default: the one being edited). Read only with `curves`."
    }
  },
  "title": "MinimumRadiusParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.minimum\_radius\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| null ` | Yes | Where that is; \`null\` with it. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` items ` | ` array ` of ([` RadiusItem `](#output-json-schema-type-radiusitem)) | Yes | Each curve, edge or face looked at. |  |
| ` min_radius ` | ` number \| null ` | Yes | The smallest measured radius (mm); \`null\` when no finite radius was measured. Refused faces are excluded (see \`unmeasured\`). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` joins ` | ` array ` of ([` CurveJoin `](#output-json-schema-type-curvejoin)) | No | Where two of the curves and edges meet end to end. Omitted when none do. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` unmeasured ` | ` integer ` | No | How many of the faces could not be measured, so that \`min\_radius\` leaves them out: a tighter bend may be on one. Their items carry a \`note\`. Absent when every face was read. | minimum: ` 0 `; format: ` "uint" ` |


### Structure: ` at `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` items `

- ` Array item ` — [` RadiusItem `](#output-json-schema-type-radiusitem)

### Structure: ` joins `

- ` Array item ` — [` CurveJoin `](#output-json-schema-type-curvejoin)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type CurveJoin

` object `

Where an end of one curve or edge meets an end of another, within 0.001 mm. A reply lists the first 1000.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_deg ` | ` number ` | Yes | How far the second turns from the first running on (degrees, 0 to 180); 0 is tangent. | format: ` "double" ` |
| ` at ` | ` array ` of (` number `) | Yes | The first one's end. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` curvature_jump_per_mm ` | ` number ` | Yes | The length of the difference between their curvature vectors there (1/mm); 0 at a tangent join is curvature-continuous (G2). | format: ` "double" ` |
| ` curves ` | ` array ` of (` string `) | Yes | The two, named as in the reply's list. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RadiusItem

` object `

One curve, edge or face's smallest radius of curvature.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` item ` | ` string ` | Yes | A sketch curve's id, \`edge@x,y,z\`, \`face@x,y,z\` (the point given) or \`\<body\>:face\<n\>\`. |  |
| ` min_radius ` | ` number \| null ` | Yes | Its smallest radius of curvature (mm); \`null\` when straight, flat or refused (see \`note\`). | format: ` "double" ` |
| ` at ` | ` array \| null ` | No | Where that is; only with a radius. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | Why the exact reading was refused, naming the body and face, for picks and listings. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CurveJoin": {
      "description": "Where an end of one curve or edge meets an end of another, within 0.001 mm. A reply lists the\nfirst 1000.",
      "properties": {
        "angle_deg": {
          "description": "How far the second turns from the first running on (degrees, 0 to 180); 0 is tangent.",
          "format": "double",
          "type": "number"
        },
        "at": {
          "description": "The first one's end.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "curvature_jump_per_mm": {
          "description": "The length of the difference between their curvature vectors there (1/mm); 0 at a tangent\njoin is curvature-continuous (G2).",
          "format": "double",
          "type": "number"
        },
        "curves": {
          "description": "The two, named as in the reply's list.",
          "items": {
            "type": "string"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "curves",
        "at",
        "angle_deg",
        "curvature_jump_per_mm"
      ],
      "type": "object"
    },
    "RadiusItem": {
      "description": "One curve, edge or face's smallest radius of curvature.",
      "properties": {
        "at": {
          "description": "Where that is; only with a radius.",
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "item": {
          "description": "A sketch curve's id, `edge@x,y,z`, `face@x,y,z` (the point given) or `<body>:face<n>`.",
          "type": "string"
        },
        "min_radius": {
          "description": "Its smallest radius of curvature (mm); `null` when straight, flat or refused (see `note`).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "note": {
          "description": "Why the exact reading was refused, naming the body and face, for picks and listings.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "item",
        "min_radius"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.minimum_radius` returns.",
  "properties": {
    "at": {
      "description": "Where that is; `null` with it.",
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
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "items": {
      "description": "Each curve, edge or face looked at.",
      "items": {
        "$ref": "#/$defs/RadiusItem"
      },
      "type": "array"
    },
    "joins": {
      "description": "Where two of the curves and edges meet end to end. Omitted when none do.",
      "items": {
        "$ref": "#/$defs/CurveJoin"
      },
      "type": "array"
    },
    "min_radius": {
      "description": "The smallest measured radius (mm); `null` when no finite radius was measured.\nRefused faces are excluded (see `unmeasured`).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "unmeasured": {
      "description": "How many of the faces could not be measured, so that `min_radius` leaves them out: a\ntighter bend may be on one. Their items carry a `note`. Absent when every face was read.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "items",
    "min_radius",
    "at"
  ],
  "title": "MinimumRadii",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
curves?: [sketch curve ids, flat or 3D] (sketch?) | edges?: [[x,y,z]…] | faces?: [[x,y,z]…] (default: every face of every shown body; hidden bodies are left out, and no pick finds them); the smallest radius of curvature of each and where it is; unmeasured: how many faces could not be read and are left out of min_radius; joins: where two of the curves and edges meet end to end, as inspect.curvature_comb gives them
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "min_radius",
  "id": "inspect.minimum_radius",
  "label": "Minimum Radius Analysis",
  "panel": "INSPECT",
  "params": "curves?: [sketch curve ids, flat or 3D] (sketch?) | edges?: [[x,y,z]…] | faces?: [[x,y,z]…] (default: every face of every shown body; hidden bodies are left out, and no pick finds them); the smallest radius of curvature of each and where it is; unmeasured: how many faces could not be read and are left out of min_radius; joins: where two of the curves and edges meet end to end, as inspect.curvature_comb gives them",
  "ribbon": [
    {
      "group": "Surface Quality",
      "in_menu": true,
      "label": "Minimum Radius Analysis",
      "tab": "Inspect"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | input: modified, output: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
