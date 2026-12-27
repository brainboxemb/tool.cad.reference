{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.74.0",
  "title": "drawing.gdt.frame.edit",
  "type": "reference",
  "url": "/solidcraft/0.74.0/commands/drawing.gdt.frame.edit.html"
}

[Registry JSON](../../../../solidcraft/0.74.0/commands/drawing.gdt.frame.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.74.0/describe/drawing.gdt.frame.edit.json)

Edit Feature Control Frame

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` frame ` | [` DrawingFeatureFrameId `](#input-json-schema-type-drawingfeatureframeid) | Yes |  |  |
| ` set ` | [` FrameSet `](#input-json-schema-type-frameset) | Yes |  |  |
| ` dry_run ` | ` boolean ` | No |  | default: ` false ` |


### Referenced types

#### Input JSON Schema type ControlsParam

` object ` \| ` object ` \| ` object `

What a frame controls, or what a datum feature is: \`\{edge\}\` a model edge of the view (a face seen edge-on shows as one), \`\{face, end\}\` a curved face by its outline with the leader's end on paper from the view's centre, or \`\{dimension\}\` a size dimension of the same view. Runout goes on a cylinder's or a circular edge's diameter dimension: it controls the surface the diameter measures. For a position or concentricity frame, a rim or the wall of a whole round hole or boss controls its axis: the record then shows \`\{"axis": \{"edge": …\}\}\` or \`\{"axis": \{"face": \{"face": …, "end": \[…\]\}\}\}\`. \`drawing.gdt.choices\` with \`pick: surface\` doesn't know a pick is such a rim or wall.

- ` oneOf 1 ` — ` object `
    - ` edge ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)
- ` oneOf 2 ` — ` object `
    - ` face ` — ` object ` (required in this object)
        - ` end ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: format: ` "double" `
        - ` face ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object)
- ` oneOf 3 ` — ` object `
    - ` dimension ` — [` DrawingDimensionId `](#input-json-schema-type-drawingdimensionid) (required in this object)

#### Input JSON Schema type DatumRefParam

` object `

One datum compartment: its letters and an optional modifier on the datum.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` letters ` | ` string ` | Yes |  |  |
| ` material ` | [` MaterialParam `](#input-json-schema-type-materialparam) \| ` null ` | No |  |  |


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

#### Input JSON Schema type DrawingDimensionId

` string `

A dimension's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type DrawingFeatureFrameId

` string `

feature control frame id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type FrameSet

` object `

A frame's changes: each given field replaces the frame's.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| null ` | No |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` characteristic ` | [` GdtCharacteristic `](#input-json-schema-type-gdtcharacteristic) \| ` null ` | No |  |  |
| ` controls ` | [` ControlsParam `](#input-json-schema-type-controlsparam) \| ` null ` | No |  |  |
| ` datums ` | ` array \| null ` | No |  |  |
| ` diameter ` | ` boolean \| null ` | No |  |  |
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

### Exact Input JSON Schema

```json
{
  "$defs": {
    "ControlsParam": {
      "description": "What a frame controls, or what a datum feature is: `{edge}` a model edge of the view (a face seen\nedge-on shows as one), `{face, end}` a curved face by its outline with the leader's end on paper\nfrom the view's centre, or `{dimension}` a size dimension of the same view. Runout goes on a\ncylinder's or a circular edge's diameter dimension: it controls the surface the diameter measures.\nFor a position or concentricity frame, a rim or the wall of a whole round hole or boss controls its\naxis: the record then shows `{\"axis\": {\"edge\": …}}` or `{\"axis\": {\"face\": {\"face\": …, \"end\": […]}}}`.\n`drawing.gdt.choices` with `pick: surface` doesn't know a pick is such a rim or wall.",
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "edge": {
              "$ref": "#/$defs/DrawingDimensionEdge"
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
            "face": {
              "additionalProperties": false,
              "properties": {
                "end": {
                  "items": {
                    "format": "double",
                    "type": "number"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "face": {
                  "$ref": "#/$defs/DrawingDimensionFace"
                }
              },
              "required": [
                "face",
                "end"
              ],
              "type": "object"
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
            "dimension": {
              "$ref": "#/$defs/DrawingDimensionId"
            }
          },
          "required": [
            "dimension"
          ],
          "type": "object"
        }
      ]
    },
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
          ]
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
    "DrawingDimensionId": {
      "description": "A dimension's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "DrawingFeatureFrameId": {
      "description": "feature control frame id, in lowercase Crockford base32",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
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
              "$ref": "#/$defs/ControlsParam"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "dry_run": {
      "default": false,
      "type": "boolean"
    },
    "frame": {
      "$ref": "#/$defs/DrawingFeatureFrameId"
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

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes |  |  |
| ` id ` | ` string ` | Yes | The frame or datum feature changed or removed. |  |
| ` dry_run ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` needs_attention ` | ` array ` of (` string `) | No | Frames that now need attention because of the change: a datum letter they name is gone, or the standard refuses their grammar. |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` needs_attention `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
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
      "description": "The frame or datum feature changed or removed.",
      "type": "string"
    },
    "needs_attention": {
      "description": "Frames that now need attention because of the change: a datum letter they name is gone, or\nthe standard refuses their grammar.",
      "items": {
        "type": "string"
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
frame: id; set: {controls?, at?, characteristic?, tolerance_mm?, diameter?, material?, projected_height_mm? (0 removes it), datums?}; dry_run? → what changed. The frame after the change keeps the add rules: a changed characteristic reads the pick again (a hole's axis for position or concentricity, else the surface it was picked by). One undo step if changed.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.gdt.frame.edit",
  "label": "Edit Feature Control Frame",
  "panel": "",
  "params": "frame: id; set: {controls?, at?, characteristic?, tolerance_mm?, diameter?, material?, projected_height_mm? (0 removes it), datums?}; dry_run? → what changed. The frame after the change keeps the add rules: a changed characteristic reads the pick again (a hole's axis for position or concentricity, else the surface it was picked by). One undo step if changed.",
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
| 0.74.0 (current) | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
