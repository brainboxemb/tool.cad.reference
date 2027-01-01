{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.gdt.frame.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.gdt.frame.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.gdt.frame.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.gdt.frame.add.json)

Add Feature Control Frame

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The frame's lower-left corner, in millimetres of paper from the view's centre. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` characteristic ` | [` GdtCharacteristic `](#input-json-schema-type-gdtcharacteristic) | Yes |  |  |
| ` controls ` | [` ControlsParam `](#input-json-schema-type-controlsparam) | Yes |  |  |
| ` tolerance_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` view ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes | An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms. |  |
| ` datums ` | ` array ` of ([` DatumRefParam `](#input-json-schema-type-datumrefparam)) | No | Primary, secondary and tertiary, as many as it has. |  |
| ` diameter ` | ` boolean ` | No | A diameter (⌀) zone. | default: ` false ` |
| ` dry_run ` | ` boolean ` | No | Check and answer without adding. | default: ` false ` |
| ` material ` | [` MaterialParam `](#input-json-schema-type-materialparam) \| ` null ` | No |  | default: ` null ` |
| ` projected_height_mm ` | ` number \| null ` | No | A projected tolerance zone's height (Ⓟ), ASME position only. | default: ` null `; format: ` "double" ` |
| ` tolerance_text ` | ` string \| null ` | No | Words or a mark right after the number, such as TBD: at most 24 capital letters, digits, spaces and . , - / ( ) \*, starting with a letter, a bracket or \*. The standard's checks don't read it. | default: ` null ` |


### Structure: ` at `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` datums `

- ` Array item ` — [` DatumRefParam `](#input-json-schema-type-datumrefparam)

### Structure: ` material `

- ` anyOf 1 ` — [` MaterialParam `](#input-json-schema-type-materialparam)
- ` anyOf 2 ` — ` null `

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

#### Input JSON Schema type DrawingDimensionId

` string `

A dimension's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type DrawingViewId

` string `

An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.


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
    "DrawingDimensionId": {
      "description": "A dimension's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "DrawingViewId": {
      "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
      "type": "string"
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
    "at": {
      "description": "The frame's lower-left corner, in millimetres of paper from the view's centre.",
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
      "$ref": "#/$defs/ControlsParam"
    },
    "datums": {
      "description": "Primary, secondary and tertiary, as many as it has.",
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
    "projected_height_mm": {
      "default": null,
      "description": "A projected tolerance zone's height (Ⓟ), ASME position only.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "tolerance_mm": {
      "format": "double",
      "type": "number"
    },
    "tolerance_text": {
      "default": null,
      "description": "Words or a mark right after the number, such as TBD: at most 24 capital letters, digits,\nspaces and . , - / ( ) *, starting with a letter, a bracket or *. The standard's checks don't read it.",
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

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` frame ` | ` string ` | Yes |  |  |
| ` record ` | ` any ` | Yes |  |  |
| ` standard ` | ` string ` | Yes |  |  |
| ` status ` | ` string ` | Yes | Its reference's status: ok, lost, ambiguous, suppressed or failed; unmeasurable for an axis whose hole or boss is no longer whole. |  |
| ` view ` | ` string ` | Yes |  |  |
| ` attention ` | ` array ` of (` string `) | No | Why it needs attention, each in a sentence: its reference, a datum letter no datum feature has, or a grammar its standard or pick refuses. |  |
| ` dry_run ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` layout ` | [` GdtLayoutResult `](#output-json-schema-type-gdtlayoutresult) \| ` null ` | No | Where it sits on its sheet now, the model read as it is now; none when it isn't drawn. |  |
| ` layout_why ` | ` string \| null ` | No | Why it has no layout. |  |
| ` text ` | ` string \| null ` | No | \`⌖ \| ⌀0.1Ⓜ \| A \| B\`, when its grammar stands. |  |


### Structure: ` attention `

- ` Array item ` — ` string `

### Structure: ` layout `

- ` anyOf 1 ` — [` GdtLayoutResult `](#output-json-schema-type-gdtlayoutresult)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type ArrowResult

` object `

An arrowhead of a dimension on its sheet.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` points ` | ` array ` of (` number `) | Yes | The unit direction it points in. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` tip ` | ` array ` of (` number `) | Yes | Its tip: paper millimetres from the sheet's lower-left corner. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` end ` | [` LineEnd `](#output-json-schema-type-lineend) \| ` null ` | No | The end of its dimension line it is at, whose style is the dimension's \`first\_end\` or \`second\_end\`; none for a note's. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type GdtLayoutResult

` object `

Where a frame's or datum feature's parts sit on its sheet, in paper millimetres from the sheet's lower-left corner (the frame of \`drawing.scene\`), as the sheet draws them.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` arrows ` | ` array ` of ([` ArrowResult `](#output-json-schema-type-arrowresult)) | Yes | The leader's arrowhead, for a frame. |  |
| ` leaders ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Its leader, when it has one: from what it marks to its box, before the arrowhead or the triangle takes its part of the line. |  |
| ` text_box ` | ` array ` of (` array ` of (` number `)) | Yes | Its box along the middle of its lines, its corners in the order of a note's: start and end along its foot, then end and start along its top. | minItems: ` 4 `; maxItems: ` 4 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` triangle ` | ` array \| null ` | No | A datum feature's filled triangle, when it has one: one end of its base on what it marks, its apex, the other end. | minItems: ` 3 `; maxItems: ` 3 ` |


#### Output JSON Schema type LineEnd

` string `

Which end of a dimension line an arrow is at, by what the dimension measures and not by where it is drawn: the first is at the first thing it names (a baseline set's origin, the link's earlier point in a chain), and on a radius or a diameter at the rim nearest its text. enum: ` ["first", "second"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ArrowResult": {
      "description": "An arrowhead of a dimension on its sheet.",
      "properties": {
        "end": {
          "anyOf": [
            {
              "$ref": "#/$defs/LineEnd"
            },
            {
              "type": "null"
            }
          ],
          "description": "The end of its dimension line it is at, whose style is the dimension's `first_end` or\n`second_end`; none for a note's."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "points": {
          "description": "The unit direction it points in.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "tip": {
          "description": "Its tip: paper millimetres from the sheet's lower-left corner.",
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
        "tip",
        "points"
      ],
      "type": "object"
    },
    "GdtLayoutResult": {
      "description": "Where a frame's or datum feature's parts sit on its sheet, in paper millimetres from the sheet's\nlower-left corner (the frame of `drawing.scene`), as the sheet draws them.",
      "properties": {
        "arrows": {
          "description": "The leader's arrowhead, for a frame.",
          "items": {
            "$ref": "#/$defs/ArrowResult"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "leaders": {
          "description": "Its leader, when it has one: from what it marks to its box, before the arrowhead or the\ntriangle takes its part of the line.",
          "items": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "type": "array"
          },
          "type": "array"
        },
        "text_box": {
          "description": "Its box along the middle of its lines, its corners in the order of a note's: start and end along its foot, then\nend and start along its top.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "maxItems": 4,
          "minItems": 4,
          "type": "array"
        },
        "triangle": {
          "description": "A datum feature's filled triangle, when it has one: one end of its base on what it marks, its\napex, the other end.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "text_box",
        "leaders",
        "arrows"
      ],
      "type": "object"
    },
    "LineEnd": {
      "description": "Which end of a dimension line an arrow is at, by what the dimension measures and not by where it\nis drawn: the first is at the first thing it names (a baseline set's origin, the link's earlier\npoint in a chain), and on a radius or a diameter at the rim nearest its text.",
      "enum": [
        "first",
        "second"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "attention": {
      "description": "Why it needs attention, each in a sentence: its reference, a datum letter no datum feature\nhas, or a grammar its standard or pick refuses.",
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
    "frame": {
      "type": "string"
    },
    "layout": {
      "anyOf": [
        {
          "$ref": "#/$defs/GdtLayoutResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where it sits on its sheet now, the model read as it is now; none when it isn't drawn."
    },
    "layout_why": {
      "description": "Why it has no layout.",
      "type": [
        "string",
        "null"
      ]
    },
    "record": true,
    "standard": {
      "type": "string"
    },
    "status": {
      "description": "Its reference's status: ok, lost, ambiguous, suppressed or failed; unmeasurable for an\naxis whose hole or boss is no longer whole.",
      "type": "string"
    },
    "text": {
      "description": "`⌖ | ⌀0.1Ⓜ | A | B`, when its grammar stands.",
      "type": [
        "string",
        "null"
      ]
    },
    "view": {
      "type": "string"
    }
  },
  "required": [
    "frame",
    "view",
    "record",
    "standard",
    "status"
  ],
  "title": "FrameResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); controls; at: [x, y] the frame's lower-left corner, paper mm from the view's centre; characteristic: straightness|flatness|roundness|cylindricity|line_profile|surface_profile|parallelism|perpendicularity|angularity|position|concentricity|symmetry|circular_runout|total_runout; tolerance_mm; tolerance_text?: words or a mark right after the number, such as TBD (at most 24 capital letters, digits, spaces and . , - / ( ) *, starting with a letter, a bracket or *; the standard's checks don't read it); diameter?: bool; material?: none|maximum|least; projected_height_mm?; datums?: [{letters, material?}] primary to tertiary, letters of the drawing's datum features; dry_run? → what drawing.gdt.frame.inspect answers for it, its layout on the sheet included. The drawing's standard (drawing.gdt.standard) and the pick decide what is allowed (drawing.gdt.choices): an edge or a face is a surface, a size dimension a feature of size; for position or concentricity, a rim (edge) or the wall (face) of a whole round hole or boss is its axis, a feature of size too, saved as controls {axis: {edge|face}}. One undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.gdt.frame.add",
  "label": "Add Feature Control Frame",
  "panel": "",
  "params": "view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); controls; at: [x, y] the frame's lower-left corner, paper mm from the view's centre; characteristic: straightness|flatness|roundness|cylindricity|line_profile|surface_profile|parallelism|perpendicularity|angularity|position|concentricity|symmetry|circular_runout|total_runout; tolerance_mm; tolerance_text?: words or a mark right after the number, such as TBD (at most 24 capital letters, digits, spaces and . , - / ( ) *, starting with a letter, a bracket or *; the standard's checks don't read it); diameter?: bool; material?: none|maximum|least; projected_height_mm?; datums?: [{letters, material?}] primary to tertiary, letters of the drawing's datum features; dry_run? → what drawing.gdt.frame.inspect answers for it, its layout on the sheet included. The drawing's standard (drawing.gdt.standard) and the pick decide what is allowed (drawing.gdt.choices): an edge or a face is a surface, a size dimension a feature of size; for position or concentricity, a rim (edge) or the wall (face) of a whole round hole or boss is its axis, a feature of size too, saved as controls {axis: {edge|face}}. One undo step.",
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
| 0.75.0 | metadata changed | output: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
