{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.frame.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.frame.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.frame.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.frame.edit.json)

## Input JSON Schema

What \`annotation.frame.edit\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` frame ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` set ` | [` FrameSet `](#input-json-schema-type-frameset) | Yes |  |  |
| ` dry_run ` | ` boolean ` | No |  | default: ` false ` |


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

#### Input JSON Schema type FrameSet

` object `

A frame's changes: each given field replaces the frame's.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| null ` | No |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` characteristic ` | [` GdtCharacteristic `](#input-json-schema-type-gdtcharacteristic) \| ` null ` | No |  |  |
| ` controls ` | [` ModelControlsParam `](#input-json-schema-type-modelcontrolsparam) \| ` null ` | No |  |  |
| ` datums ` | ` array \| null ` | No |  |  |
| ` diameter ` | ` boolean \| null ` | No |  |  |
| ` filters ` | ` array ` of (` object `) | No | Replace the filter declarations. An empty list clears them. | default: ` null `; maxItems: ` 2 ` |
| ` material ` | [` MaterialParam `](#input-json-schema-type-materialparam) \| ` null ` | No |  |  |
| ` projected_height_mm ` | ` number \| null ` | No | A height, or 0 to take the projected zone away. | format: ` "double" ` |
| ` tolerance_mm ` | ` number \| null ` | No |  | format: ` "double" ` |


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
    "FrameSet": {
      "additionalProperties": false,
      "description": "A frame's changes: each given field replaces the frame's.",
      "properties": {
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "characteristic": {
          "anyOf": [
            {
              "$ref": "#/$defs/GdtCharacteristic"
            },
            {
              "type": "null"
            }
          ]
        },
        "controls": {
          "anyOf": [
            {
              "$ref": "#/$defs/ModelControlsParam"
            },
            {
              "type": "null"
            }
          ]
        },
        "datums": {
          "items": {
            "$ref": "#/$defs/DatumRefParam"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "diameter": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "filters": {
          "default": null,
          "description": "Replace the filter declarations. An empty list clears them.",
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
          ]
        },
        "projected_height_mm": {
          "description": "A height, or 0 to take the projected zone away.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "tolerance_mm": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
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
  "description": "What `annotation.frame.edit` takes.",
  "properties": {
    "dry_run": {
      "default": false,
      "type": "boolean"
    },
    "frame": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "set": {
      "$ref": "#/$defs/FrameSet"
    }
  },
  "required": [
    "frame",
    "set"
  ],
  "title": "FrameEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What edit and delete return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes |  |  |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` dry_run ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` needs_attention ` | ` array ` of (` integer `) | No | Frames that now name a letter no datum of their component has: kept, and they need attention. |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` needs_attention `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What edit and delete return.",
  "properties": {
    "changed": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "dry_run": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "needs_attention": {
      "description": "Frames that now name a letter no datum of their component has: kept, and they need\nattention.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "id",
    "changed"
  ],
  "title": "ChangeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
frame: id; set: {controls?, at?, characteristic?, tolerance_mm?, diameter?, material?, projected_height_mm? (0 removes it), datums?, filters? ([] removes them)}; dry_run? → what changed. The frame after the change keeps the add rules. One undo step if changed.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "annotation.frame.edit",
  "label": "Edit Model Feature Control Frame",
  "panel": "",
  "params": "frame: id; set: {controls?, at?, characteristic?, tolerance_mm?, diameter?, material?, projected_height_mm? (0 removes it), datums?, filters? ([] removes them)}; dry_run? → what changed. The frame after the change keeps the add rules. One undo step if changed.",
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
