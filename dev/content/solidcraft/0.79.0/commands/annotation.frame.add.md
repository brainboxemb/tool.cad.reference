{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.frame.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.frame.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.frame.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.frame.add.json)

## Input JSON Schema

What \`annotation.frame.add\` takes: \`drawing.gdt.frame.add\`'s parameters on a plane.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The frame's lower-left corner, in mm on the plane. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` characteristic ` | [` GdtCharacteristic `](#input-json-schema-type-gdtcharacteristic) | Yes |  |  |
| ` controls ` | [` ModelControlsParam `](#input-json-schema-type-modelcontrolsparam) | Yes |  |  |
| ` plane ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` tolerance_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` datums ` | ` array ` of ([` DatumRefParam `](#input-json-schema-type-datumrefparam)) | No | Primary, secondary and tertiary, as many as it has: letters of datum features of the plane's component. |  |
| ` diameter ` | ` boolean ` | No | A diameter (⌀) zone. | default: ` false ` |
| ` dry_run ` | ` boolean ` | No | Check and answer without adding. | default: ` false ` |
| ` filters ` | ` array ` of (` object `) | No | Filter declarations for flatness on a face. Omitted means no filter. | default: ` [] `; maxItems: ` 2 ` |
| ` material ` | [` MaterialParam `](#input-json-schema-type-materialparam) \| ` null ` | No |  | default: ` null ` |
| ` projected_height_mm ` | ` number \| null ` | No | A projected tolerance zone's height (Ⓟ). | default: ` null `; format: ` "double" ` |


### Structure: ` at `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` datums `

- ` Array item ` — [` DatumRefParam `](#input-json-schema-type-datumrefparam)

### Structure: ` filters `

- ` Array item ` — ` object `
    - ` kind ` — ` string ` (required in this object): enum: ` ["gaussian"] `
    - ` owner ` — ` string ` (required in this object): enum: ` ["feature", "tolerance"] `
    - ` parameters ` — ` array ` of (` object `) (required in this object): Cut-off length first. Keep subsequent length and count parameters in order. minItems: ` 1 `; maxItems: ` 8 `
        - ` Array item ` — ` object `
            - ` count ` — ` integer `: minimum: ` 1 `; maximum: ` 4294967295 `
            - ` mm ` — ` number `: exclusiveMinimum: ` 0 `
            - ` um ` — ` number `: exclusiveMinimum: ` 0 `

### Structure: ` material `

- ` anyOf 1 ` — [` MaterialParam `](#input-json-schema-type-materialparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type DatumRefParam

` object `

One datum compartment: its letters and an optional modifier on the datum.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` letters ` | ` string ` | Yes |  |  |
| ` material ` | [` MaterialParam `](#input-json-schema-type-materialparam) \| ` null ` | No |  | default: ` null ` |


#### Input JSON Schema type DrawingDimensionEdge

` array ` of (` number `) \| ` object `

An edge: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingDimensionFace

` array ` of (` number `) \| ` object `

A face: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's faces as the model lists them), with path? as an edge's.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type GdtCharacteristic

` string `

The geometric characteristic a frame controls; enum: ` ["straightness", "flatness", "roundness", "cylindricity", "line_profile", "surface_profile", "parallelism", "perpendicularity", "angularity", "position", "concentricity", "symmetry", "circular_runout", "total_runout"] `


#### Input JSON Schema type MaterialParam

` "none" ` \| ` "maximum" ` \| ` "least" `

A material modifier, or none.

- ` oneOf 1 ` — ` "none" `: No modifier: the standard's default.
- ` oneOf 2 ` — ` "maximum" `: Maximum material (Ⓜ).
- ` oneOf 3 ` — ` "least" `: Least material (Ⓛ).

#### Input JSON Schema type ModelControlsParam

` object ` \| ` object ` \| ` object `

What a frame controls, or what a datum feature is, on the model: \`\{face\}\` a face (the leader ends where it is picked), \`\{edge, along?\}\` an edge (the leader ends \`along\` it, 0 to 1 from its start; default its middle), or \`\{dimension\}\` a size dimension on the same plane (its constraint id).

- ` oneOf 1 ` — ` object `
    - ` face ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object)
- ` oneOf 2 ` — ` object `
    - ` edge ` — ` object ` (required in this object)
        - ` along ` — ` number \| null `: default: ` null `; format: ` "double" `
        - ` edge ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)
- ` oneOf 3 ` — ` object `
    - ` dimension ` — ` string ` (required in this object)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "DatumRefParam": {
      "additionalProperties": false,
      "description": "One datum compartment: its letters and an optional modifier on the datum.",
      "properties": {
        "letters": {
          "type": "string"
        },
        "material": {
          "anyOf": [
            {
              "$ref": "#/$defs/MaterialParam"
            },
            {
              "type": "null"
            }
          ],
          "default": null
        }
      },
      "required": [
        "letters"
      ],
      "type": "object"
    },
    "DrawingDimensionEdge": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "object"
        }
      ],
      "description": "An edge: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top."
    },
    "DrawingDimensionFace": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "object"
        }
      ],
      "description": "A face: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's faces as the model lists them), with path? as an edge's."
    },
    "GdtCharacteristic": {
      "description": "The geometric characteristic a frame controls",
      "enum": [
        "straightness",
        "flatness",
        "roundness",
        "cylindricity",
        "line_profile",
        "surface_profile",
        "parallelism",
        "perpendicularity",
        "angularity",
        "position",
        "concentricity",
        "symmetry",
        "circular_runout",
        "total_runout"
      ],
      "type": "string"
    },
    "MaterialParam": {
      "description": "A material modifier, or none.",
      "oneOf": [
        {
          "const": "none",
          "description": "No modifier: the standard's default.",
          "type": "string"
        },
        {
          "const": "maximum",
          "description": "Maximum material (Ⓜ).",
          "type": "string"
        },
        {
          "const": "least",
          "description": "Least material (Ⓛ).",
          "type": "string"
        }
      ]
    },
    "ModelControlsParam": {
      "description": "What a frame controls, or what a datum feature is, on the model: `{face}` a face (the leader\nends where it is picked), `{edge, along?}` an edge (the leader ends `along` it, 0 to 1 from its\nstart; default its middle), or `{dimension}` a size dimension on the same plane (its constraint\nid).",
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "face": {
              "$ref": "#/$defs/DrawingDimensionFace"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "edge": {
              "additionalProperties": false,
              "properties": {
                "along": {
                  "default": null,
                  "format": "double",
                  "type": [
                    "number",
                    "null"
                  ]
                },
                "edge": {
                  "$ref": "#/$defs/DrawingDimensionEdge"
                }
              },
              "required": [
                "edge"
              ],
              "type": "object"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "dimension": {
              "type": "string"
            }
          },
          "required": [
            "dimension"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `annotation.frame.add` takes: `drawing.gdt.frame.add`'s parameters on a plane.",
  "properties": {
    "at": {
      "description": "The frame's lower-left corner, in mm on the plane.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "characteristic": {
      "$ref": "#/$defs/GdtCharacteristic"
    },
    "controls": {
      "$ref": "#/$defs/ModelControlsParam"
    },
    "datums": {
      "description": "Primary, secondary and tertiary, as many as it has: letters of datum features of the\nplane's component.",
      "items": {
        "$ref": "#/$defs/DatumRefParam"
      },
      "type": "array"
    },
    "diameter": {
      "default": false,
      "description": "A diameter (⌀) zone.",
      "type": "boolean"
    },
    "dry_run": {
      "default": false,
      "description": "Check and answer without adding.",
      "type": "boolean"
    },
    "filters": {
      "default": [],
      "description": "Filter declarations for flatness on a face. Omitted means no filter.",
      "items": {
        "additionalProperties": false,
        "properties": {
          "kind": {
            "enum": [
              "gaussian"
            ],
            "type": "string"
          },
          "owner": {
            "enum": [
              "feature",
              "tolerance"
            ],
            "type": "string"
          },
          "parameters": {
            "description": "Cut-off length first. Keep subsequent length and count parameters in order.",
            "items": {
              "additionalProperties": false,
              "maxProperties": 1,
              "minProperties": 1,
              "properties": {
                "count": {
                  "maximum": 4294967295,
                  "minimum": 1,
                  "type": "integer"
                },
                "mm": {
                  "exclusiveMinimum": 0,
                  "type": "number"
                },
                "um": {
                  "exclusiveMinimum": 0,
                  "type": "number"
                }
              },
              "type": "object"
            },
            "maxItems": 8,
            "minItems": 1,
            "type": "array"
          }
        },
        "required": [
          "kind",
          "owner",
          "parameters"
        ],
        "type": "object"
      },
      "maxItems": 2,
      "type": "array"
    },
    "material": {
      "anyOf": [
        {
          "$ref": "#/$defs/MaterialParam"
        },
        {
          "type": "null"
        }
      ],
      "default": null
    },
    "plane": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "projected_height_mm": {
      "default": null,
      "description": "A projected tolerance zone's height (Ⓟ).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "tolerance_mm": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "plane",
    "controls",
    "at",
    "characteristic",
    "tolerance_mm"
  ],
  "title": "FrameAddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A frame or a datum, as add, inspect and the list give it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` id ` | ` not specified ` | Yes | Its id; a dimension's constraint id. |  |
| ` kind ` | ` string ` | Yes | \`frame\`, \`datum\` or \`dimension\`. |  |
| ` record ` | ` not specified ` | Yes | The record as saved. |  |
| ` references ` | ` array ` of ([` ReferenceResult `](#output-json-schema-type-referenceresult)) | Yes | The persistent names of the faces and edges it references, as \`model.faces\` gives them. |  |
| ` status ` | ` string ` | Yes | \`ok\`, \`ambiguous\`, \`suppressed\`, \`failed\` or \`lost\`: lost annotations are kept. |  |
| ` attention ` | ` array ` of (` string `) | No | Why it needs attention: a lost reference, a datum letter no datum has, a grammar the standard or pick refuses, a repeated letter. |  |
| ` dry_run ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` frames ` | ` array ` of (` integer `) | No | A datum's: the frames that name its letters. |  |
| ` inspection ` | [` FlatnessInspection `](#output-json-schema-type-flatnessinspection) \| ` null ` | No |  |  |
| ` plane ` | ` integer \| null ` | No | The annotation plane it is on. | minimum: ` 0 `; format: ` "uint64" ` |
| ` sketch ` | ` integer \| null ` | No | The sketch it is in, for a dimension of an ordinary sketch. | minimum: ` 0 `; format: ` "uint64" ` |
| ` text ` | ` string \| null ` | No | A frame's text (\`⌖ ⌀0.1 Ⓜ \| A \| B \| C\`, its tolerance in mm), a datum's letters, a dimension's value and tolerance (\`Ø12 ±0.05\`, in the design's length unit). |  |


### Structure: ` attention `

- ` Array item ` — ` string `

### Structure: ` frames `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` inspection `

- ` anyOf 1 ` — [` FlatnessInspection `](#output-json-schema-type-flatnessinspection)
- ` anyOf 2 ` — ` null `

### Structure: ` references `

- ` Array item ` — [` ReferenceResult `](#output-json-schema-type-referenceresult)

### Referenced types

#### Output JSON Schema type CheckApplicability

` string `

enum: ` ["matches_requirement", "historical"] `


#### Output JSON Schema type FlatnessInspection

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` checks ` | ` array ` of ([` CheckApplicability `](#output-json-schema-type-checkapplicability)) | Yes | In record.checks order. A match compares the requirement, not the condition of a manufactured part. |  |
| ` standard ` | ` string ` | Yes | The component's current standard including its edition. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ReferenceResult

` object `

One face or edge an annotation references.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` kind ` | ` string ` | Yes | \`face\` or \`edge\`. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` path ` | ` array ` of (` integer `) | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CheckApplicability": {
      "enum": [
        "matches_requirement",
        "historical"
      ],
      "type": "string"
    },
    "FlatnessInspection": {
      "properties": {
        "checks": {
          "description": "In record.checks order. A match compares the requirement, not the condition of a manufactured part.",
          "items": {
            "$ref": "#/$defs/CheckApplicability"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "standard": {
          "description": "The component's current standard including its edition.",
          "type": "string"
        }
      },
      "required": [
        "standard",
        "checks"
      ],
      "type": "object"
    },
    "ReferenceResult": {
      "description": "One face or edge an annotation references.",
      "properties": {
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "`face` or `edge`.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "path": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "kind",
        "body",
        "name"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A frame or a datum, as add, inspect and the list give it.",
  "properties": {
    "attention": {
      "description": "Why it needs attention: a lost reference, a datum letter no datum has, a grammar the standard\nor pick refuses, a repeated letter.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "component": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "dry_run": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frames": {
      "description": "A datum's: the frames that name its letters.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "id": {
      "description": "Its id; a dimension's constraint id."
    },
    "inspection": {
      "anyOf": [
        {
          "$ref": "#/$defs/FlatnessInspection"
        },
        {
          "type": "null"
        }
      ]
    },
    "kind": {
      "description": "`frame`, `datum` or `dimension`.",
      "type": "string"
    },
    "plane": {
      "description": "The annotation plane it is on.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "record": {
      "description": "The record as saved."
    },
    "references": {
      "description": "The persistent names of the faces and edges it references, as `model.faces` gives them.",
      "items": {
        "$ref": "#/$defs/ReferenceResult"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch it is in, for a dimension of an ordinary sketch.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "status": {
      "description": "`ok`, `ambiguous`, `suppressed`, `failed` or `lost`: lost annotations are kept.",
      "type": "string"
    },
    "text": {
      "description": "A frame's text (`⌖ ⌀0.1 Ⓜ | A | B | C`, its tolerance in mm), a datum's letters, a dimension's\nvalue and tolerance (`Ø12 ±0.05`, in the design's length unit).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "kind",
    "id",
    "component",
    "record",
    "references",
    "status"
  ],
  "title": "ItemResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
plane: id; controls: {face: a face} | {edge: an edge, along?: 0..1} | {dimension: a size dimension's constraint id on the plane}; at: [x, y] the frame's lower-left corner, mm on the plane; characteristic; tolerance_mm; diameter?; material?: none|maximum|least; projected_height_mm?; datums?: [{letters, material?}] letters of the component's datum features; filters?: [{kind: gaussian, owner: feature|tolerance, parameters: [{mm: length}|{um: length}|{count: integer}]}] cut-off length first, for flatness on a face; dry_run? → the frame, its text, references and status. As drawing.gdt.frame.add: the component's standard (annotation.standard) and the pick decide what is allowed (annotation.choices). One undo step.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "drawing_gdt",
  "id": "annotation.frame.add",
  "label": "Add Model Feature Control Frame",
  "panel": "INSPECT",
  "params": "plane: id; controls: {face: a face} | {edge: an edge, along?: 0..1} | {dimension: a size dimension's constraint id on the plane}; at: [x, y] the frame's lower-left corner, mm on the plane; characteristic; tolerance_mm; diameter?; material?: none|maximum|least; projected_height_mm?; datums?: [{letters, material?}] letters of the component's datum features; filters?: [{kind: gaussian, owner: feature|tolerance, parameters: [{mm: length}|{um: length}|{count: integer}]}] cut-off length first, for flatness on a face; dry_run? → the frame, its text, references and status. As drawing.gdt.frame.add: the component's standard (annotation.standard) and the pick decide what is allowed (annotation.choices). One undo step.",
  "ribbon": [
    {
      "group": "Gd&t",
      "in_menu": false,
      "label": "GD&T",
      "tab": "Annotate"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | output: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
