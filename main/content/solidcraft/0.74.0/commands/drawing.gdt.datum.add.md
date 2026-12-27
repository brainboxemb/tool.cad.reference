{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.74.0",
  "title": "drawing.gdt.datum.add",
  "type": "reference",
  "url": "/solidcraft/0.74.0/commands/drawing.gdt.datum.add.html"
}

[Registry JSON](../../../../solidcraft/0.74.0/commands/drawing.gdt.datum.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.74.0/describe/drawing.gdt.datum.add.json)

Add Datum Feature

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The middle of the box's lower side, in millimetres of paper from the view's centre. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` controls ` | [` ControlsParam `](#input-json-schema-type-controlsparam) | Yes |  |  |
| ` view ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes | An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms. |  |
| ` dry_run ` | ` boolean ` | No |  | default: ` false ` |
| ` letters ` | ` string \| null ` | No | One or two capitals without I, O and Q; default: the next free letter. | default: ` null ` |


### Structure: ` at `

- ` Array item ` — ` number `: format: ` "double" `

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


#### Input JSON Schema type DrawingViewId

` string `

An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.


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
    "DrawingViewId": {
      "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "at": {
      "description": "The middle of the box's lower side, in millimetres of paper from the view's centre.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "controls": {
      "$ref": "#/$defs/ControlsParam"
    },
    "dry_run": {
      "default": false,
      "type": "boolean"
    },
    "letters": {
      "default": null,
      "description": "One or two capitals without I, O and Q; default: the next free letter.",
      "type": [
        "string",
        "null"
      ]
    },
    "view": {
      "$ref": "#/$defs/DrawingViewId",
      "description": "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms."
    }
  },
  "required": [
    "view",
    "controls",
    "at"
  ],
  "title": "DatumAddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` datum ` | ` string ` | Yes |  |  |
| ` letters ` | ` string ` | Yes |  |  |
| ` record ` | ` any ` | Yes |  |  |
| ` status ` | ` string ` | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` attention ` | ` array ` of (` string `) | No |  |  |
| ` dry_run ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` frames ` | ` array ` of (` string `) | No | The frames that name its letters. |  |


### Structure: ` attention `

- ` Array item ` — ` string `

### Structure: ` frames `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "attention": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "datum": {
      "type": "string"
    },
    "dry_run": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frames": {
      "description": "The frames that name its letters.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "letters": {
      "type": "string"
    },
    "record": true,
    "status": {
      "type": "string"
    },
    "view": {
      "type": "string"
    }
  },
  "required": [
    "datum",
    "view",
    "record",
    "letters",
    "status"
  ],
  "title": "DatumResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); controls; at: [x, y] the middle of the box's lower side, paper mm from the view's centre; letters?: one or two capitals without I, O and Q, not already used (default: the next free letter); dry_run? → the datum feature. One undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.gdt.datum.add",
  "label": "Add Datum Feature",
  "panel": "",
  "params": "view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); controls; at: [x, y] the middle of the box's lower side, paper mm from the view's centre; letters?: one or two capitals without I, O and Q, not already used (default: the next free letter); dry_run? → the datum feature. One undo step.",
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
