{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.gdt.datum.inspect",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.gdt.datum.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.gdt.datum.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.gdt.datum.inspect.json)

Inspect Datum Feature

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` datum ` | [` DrawingDatumFeatureId `](#input-json-schema-type-drawingdatumfeatureid) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingDatumFeatureId

` string `

datum feature id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingDatumFeatureId": {
      "description": "datum feature id, in lowercase Crockford base32",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "datum": {
      "$ref": "#/$defs/DrawingDatumFeatureId"
    }
  },
  "required": [
    "datum"
  ],
  "title": "DatumParams",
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
| ` layout ` | [` GdtLayoutResult `](#output-json-schema-type-gdtlayoutresult) \| ` null ` | No | Where it sits on its sheet now, the model read as it is now; none when it isn't drawn. |  |
| ` layout_why ` | ` string \| null ` | No | Why it has no layout, or no triangle on the dimension it is on. |  |


### Structure: ` attention `

- ` Array item ` — ` string `

### Structure: ` frames `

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
      "description": "Why it has no layout, or no triangle on the dimension it is on.",
      "type": [
        "string",
        "null"
      ]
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
datum: id → the saved record, its reference's status, the frames that name its letters, and where its sheet draws it now, layout: {text_box: [4 corners], its box in paper mm from the sheet's lower-left corner: start and end along its foot, then end and start along its top; leaders: [[[x, y], [x, y]]], from what it is on to its box; triangle?: [3 corners], its base's ends either side of its apex; arrows: []}, or layout_why: why it isn't drawn, or has no triangle. Read-only.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.gdt.datum.inspect",
  "label": "Inspect Datum Feature",
  "panel": "",
  "params": "datum: id → the saved record, its reference's status, the frames that name its letters, and where its sheet draws it now, layout: {text_box: [4 corners], its box in paper mm from the sheet's lower-left corner: start and end along its foot, then end and start along its top; leaders: [[[x, y], [x, y]]], from what it is on to its box; triangle?: [3 corners], its base's ends either side of its apex; arrows: []}, or layout_why: why it isn't drawn, or has no triangle. Read-only.",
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
| 0.75.0 | metadata changed | output: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
