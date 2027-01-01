{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.create",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.create.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.create.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.create.json)

**Typed schema status:** Input — Available; Output — Native null.

[Recorded upstream source (5aa5a232)](https://github.com/tangency-labs/solidcraft/tree/5aa5a2321c2b3c37799ce69174d7ccbf438618ff)

## Input JSON Schema

Make a drawing of the design from a template, with ids of its own, and open it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` first_sheet_name ` | ` string ` | No | The first sheet's name, overriding the template's name when supplied. |  |
| ` first_sheet_paper ` | [` SnapshotSheet `](#input-json-schema-type-snapshotsheet) | No | The first sheet's paper size, orientation and DPI when supplied. |  |
| ` font ` | ` string ` | No | The font family its text is set in, by name, never a file ("": the built-in font). |  |
| ` language ` | ` string ` | No | Its content language, a BCP 47 tag (the template's when not given). |  |
| ` line_group ` | [` LineGroup `](#input-json-schema-type-linegroup) | No | The ISO 128 line group its lines are drawn in (the template's when not given). |  |
| ` line_weights ` | ` not specified ` | No | Line weights by layer (\`visible\`, \`hidden\`, \`tangent\`, \`centre\`, \`dimension\`, \`section\_line\`, \`hatching\`, \`section\_outline\`, \`sketch\`): each a width in millimetres from 0.05 to 2.11, or text with \`mm\`, \`in\` or \`"\`; \`null\` for a layer follows the line group. |  |
| ` name ` | ` string ` | No | The drawing's name (the design's when not given). |  |
| ` omit_first_sheet_title_block ` | ` boolean ` | No | Starts the first sheet without a title block when true. | default: ` false ` |
| ` projection ` | ` string ` | No | First or third angle projection. | enum: ` ["first", "third"] ` |
| ` reply ` | [` DrawingReplyKind `](#input-json-schema-type-drawingreplykind) | No | What to return: \`full\`, as \`drawing.inspect\`, or \`short\`, the drawing's id and name and each sheet's id, name and view count. Default: full. |  |
| ` source ` | ` string ` | No | Another design file to draw instead of this design, which may then be empty: a design file's path, at most 4096 bytes. A template with a parts list requires the current design. |  |
| ` standard_views ` | ` boolean ` | No | Place front, top, right and isometric views on the first sheet at a fitted scale. | default: ` false ` |
| ` tangent_edges ` | [` TangentEdges `](#input-json-schema-type-tangentedges) | No | Whether its views draw tangent edges unless a view chooses: hide or show (the template's when not given; hide for the built-ins). |  |
| ` template ` | ` string ` | No | A built-in's name (\`drawing.template.list\`) or a .scdwgt template file (\`drawing.template.save\`; a .scdwg drawing file or a .json template file is read too): the design's kind's built-in when not given. |  |
| ` text_height ` | ` number ` | No | The height its dimension texts are set at, in millimetres (the template's when not given). | format: ` "double" ` |
| ` units ` | ` string ` | No | "follow\_model" (the model's unit), or one length unit such as "mm". |  |


### Referenced types

#### Input JSON Schema type DrawingReplyKind

` "full" ` \| ` "short" `

How creating or opening a drawing replies.

- ` oneOf 1 ` — ` "full" `: The whole drawing inspection.
- ` oneOf 2 ` — ` "short" `: The drawing and sheet identities, with view counts.

#### Input JSON Schema type LineGroup

` string `

An ISO 128 line group, by its wide line in millimetres. enum: ` ["0.25", "0.35", "0.5", "0.7", "1", "1.4", "2"] `


#### Input JSON Schema type SnapshotSheet

` object `

The page the view fits and centres on (A3 landscape at 300 dpi when not given).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dpi ` | ` number ` | No |  | minimum: ` 25.0 `; maximum: ` 2400.0 ` |
| ` orientation ` | ` string ` | No |  | enum: ` ["landscape", "portrait"] ` |
| ` size ` | ` object ` \| ` object ` | No |  |  |


#### Input JSON Schema type TangentEdges

` string `

Edges where faces meet smoothly: hide (the default) or show. enum: ` ["hide", "show"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingReplyKind": {
      "description": "How creating or opening a drawing replies.",
      "oneOf": [
        {
          "const": "full",
          "description": "The whole drawing inspection.",
          "type": "string"
        },
        {
          "const": "short",
          "description": "The drawing and sheet identities, with view counts.",
          "type": "string"
        }
      ]
    },
    "LineGroup": {
      "description": "An ISO 128 line group, by its wide line in millimetres.",
      "enum": [
        "0.25",
        "0.35",
        "0.5",
        "0.7",
        "1",
        "1.4",
        "2"
      ],
      "type": "string"
    },
    "SnapshotSheet": {
      "additionalProperties": false,
      "description": "The page the view fits and centres on (A3 landscape at 300 dpi when not given).",
      "properties": {
        "dpi": {
          "maximum": 2400.0,
          "minimum": 25.0,
          "type": "number"
        },
        "orientation": {
          "enum": [
            "landscape",
            "portrait"
          ],
          "type": "string"
        },
        "size": {
          "anyOf": [
            {
              "additionalProperties": false,
              "properties": {
                "standard": {
                  "enum": [
                    "a0",
                    "a1",
                    "a2",
                    "a3",
                    "a4",
                    "a5",
                    "letter",
                    "legal",
                    "ansi_a",
                    "ansi_b",
                    "ansi_c",
                    "ansi_d",
                    "ansi_e",
                    "ansi_f",
                    "arch_a",
                    "arch_b",
                    "arch_c",
                    "arch_d",
                    "arch_e",
                    "arch_e1",
                    "a0x2",
                    "a0x3",
                    "a1x3",
                    "a1x4",
                    "a2x3",
                    "a2x4",
                    "a2x5",
                    "a3x3",
                    "a3x4",
                    "a3x5",
                    "a3x6",
                    "a3x7",
                    "a4x3",
                    "a4x4",
                    "a4x5",
                    "a4x6",
                    "a4x7",
                    "a4x8",
                    "a4x9"
                  ],
                  "type": "string"
                }
              },
              "required": [
                "standard"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "custom": {
                  "additionalProperties": false,
                  "properties": {
                    "sides_mm": {
                      "items": {
                        "exclusiveMinimum": 0,
                        "type": "number"
                      },
                      "maxItems": 2,
                      "minItems": 2,
                      "type": "array"
                    }
                  },
                  "required": [
                    "sides_mm"
                  ],
                  "type": "object"
                }
              },
              "required": [
                "custom"
              ],
              "type": "object"
            }
          ]
        }
      },
      "type": "object"
    },
    "TangentEdges": {
      "description": "Edges where faces meet smoothly: hide (the default) or show.",
      "enum": [
        "hide",
        "show"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make a drawing of the design from a template, with ids of its own, and open it.",
  "properties": {
    "first_sheet_name": {
      "description": "The first sheet's name, overriding the template's name when supplied.",
      "type": "string"
    },
    "first_sheet_paper": {
      "$ref": "#/$defs/SnapshotSheet",
      "description": "The first sheet's paper size, orientation and DPI when supplied."
    },
    "font": {
      "description": "The font family its text is set in, by name, never a file (\"\": the built-in font).",
      "type": "string"
    },
    "language": {
      "description": "Its content language, a BCP 47 tag (the template's when not given).",
      "type": "string"
    },
    "line_group": {
      "$ref": "#/$defs/LineGroup",
      "description": "The ISO 128 line group its lines are drawn in (the template's when not given)."
    },
    "line_weights": {
      "description": "Line weights by layer (`visible`, `hidden`, `tangent`, `centre`, `dimension`,\n`section_line`, `hatching`, `section_outline`, `sketch`): each a width in millimetres from 0.05 to 2.11, or text\nwith `mm`, `in` or `\"`; `null` for a layer follows the line group."
    },
    "name": {
      "description": "The drawing's name (the design's when not given).",
      "type": "string"
    },
    "omit_first_sheet_title_block": {
      "default": false,
      "description": "Starts the first sheet without a title block when true.",
      "type": "boolean"
    },
    "projection": {
      "description": "First or third angle projection.",
      "enum": [
        "first",
        "third"
      ],
      "type": "string"
    },
    "reply": {
      "$ref": "#/$defs/DrawingReplyKind",
      "description": "What to return: `full`, as `drawing.inspect`, or `short`, the drawing's id and name and\neach sheet's id, name and view count. Default: full."
    },
    "source": {
      "description": "Another design file to draw instead of this design, which may then be empty: a design\nfile's path, at most 4096 bytes. A template with a parts list requires the current design.",
      "type": "string"
    },
    "standard_views": {
      "default": false,
      "description": "Place front, top, right and isometric views on the first sheet at a fitted scale.",
      "type": "boolean"
    },
    "tangent_edges": {
      "$ref": "#/$defs/TangentEdges",
      "description": "Whether its views draw tangent edges unless a view chooses: hide or show (the template's when\nnot given; hide for the built-ins)."
    },
    "template": {
      "description": "A built-in's name (`drawing.template.list`) or a .scdwgt template file (`drawing.template.save`;\na .scdwg drawing file or a .json template file is read too): the design's kind's built-in when\nnot given.",
      "type": "string"
    },
    "text_height": {
      "description": "The height its dimension texts are set at, in millimetres (the template's when not given).",
      "format": "double",
      "type": "number"
    },
    "units": {
      "description": "\"follow_model\" (the model's unit), or one length unit such as \"mm\".",
      "type": "string"
    }
  },
  "title": "DrawingCreateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
name?: the drawing's name (default: the design's); template?: a built-in's name (drawing.template.list; default iso-a3-part for a part, iso-a2-assembly for an assembly, a design that places components) or a .scdwgt template file (drawing.template.save; a .scdwg drawing file or a .json template file is read too); first_sheet_name?: override the first sheet's name; first_sheet_paper?: override its {size, orientation, dpi}; omit_first_sheet_title_block?: true to start the first sheet without its template title block; standard_views?: true to place the front, top, right and isometric views at a fitted scale on the first sheet; language?: the drawing's content language, a BCP 47 tag (default: the template's, en for the built-ins); units?: "follow_model" or one length unit such as "mm" (default: the template's); projection?: first or third (angle) (default: the template's, third for the built-ins); font?: the font family its text is set in, by name (default: the template's, the built-in font for the built-ins); text_height?: the height its dimension texts are set at, in millimetres, 1 to 50 (default: the template's, 3.5 for the built-ins); line_group?: the ISO 128 line group its lines are drawn in, by its wide line, one of 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2 (default: the template's, 0.5 for the built-ins); line_weights?: {layer: width}, a width for any of its layers of lines (visible, hidden, tangent, centre, dimension, section_line, hatching, section_outline: the outline of the material a section cuts, drawn only with a weight of its own, sketch) drawn instead of the line group's: a number of millimetres from 0.05 to 2.11, or text such as "0.014 in" (default: the template's); tangent_edges?: hide or show, whether its views draw edges where faces meet smoothly unless a view chooses (default: the template's, hide for the built-ins); source?: another design file to draw instead of this design, which may then be empty: a design file's path of at most 4096 bytes, kept relative to this design's folder when saved. A template with a parts list requires the current design. Adds a drawing of this design (or of the file) made from the template, with ids of its own, and opens it (one undo step of the model). reply?: full (default, as drawing.inspect) or short ({id, name, sheets: [{id, name, views (count)}]})
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "new",
  "id": "drawing.create",
  "label": "Create Drawing",
  "panel": "",
  "params": "name?: the drawing's name (default: the design's); template?: a built-in's name (drawing.template.list; default iso-a3-part for a part, iso-a2-assembly for an assembly, a design that places components) or a .scdwgt template file (drawing.template.save; a .scdwg drawing file or a .json template file is read too); first_sheet_name?: override the first sheet's name; first_sheet_paper?: override its {size, orientation, dpi}; omit_first_sheet_title_block?: true to start the first sheet without its template title block; standard_views?: true to place the front, top, right and isometric views at a fitted scale on the first sheet; language?: the drawing's content language, a BCP 47 tag (default: the template's, en for the built-ins); units?: \"follow_model\" or one length unit such as \"mm\" (default: the template's); projection?: first or third (angle) (default: the template's, third for the built-ins); font?: the font family its text is set in, by name (default: the template's, the built-in font for the built-ins); text_height?: the height its dimension texts are set at, in millimetres, 1 to 50 (default: the template's, 3.5 for the built-ins); line_group?: the ISO 128 line group its lines are drawn in, by its wide line, one of 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2 (default: the template's, 0.5 for the built-ins); line_weights?: {layer: width}, a width for any of its layers of lines (visible, hidden, tangent, centre, dimension, section_line, hatching, section_outline: the outline of the material a section cuts, drawn only with a weight of its own, sketch) drawn instead of the line group's: a number of millimetres from 0.05 to 2.11, or text such as \"0.014 in\" (default: the template's); tangent_edges?: hide or show, whether its views draw edges where faces meet smoothly unless a view chooses (default: the template's, hide for the built-ins); source?: another design file to draw instead of this design, which may then be empty: a design file's path of at most 4096 bytes, kept relative to this design's folder when saved. A template with a parts list requires the current design. Adds a drawing of this design (or of the file) made from the template, with ids of its own, and opens it (one undo step of the model). reply?: full (default, as drawing.inspect) or short ({id, name, sheets: [{id, name, views (count)}]})",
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
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | input: modified |
| 0.57.0 | metadata changed | input: modified |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
