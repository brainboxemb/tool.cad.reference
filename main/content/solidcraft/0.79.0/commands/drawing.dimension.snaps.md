{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.dimension.snaps",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.dimension.snaps.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.dimension.snaps.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.dimension.snaps.json)

## Input JSON Schema

What \`drawing.dimension.snaps\` takes: the dimension being dragged.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimension ` | [` DrawingDimensionId `](#input-json-schema-type-drawingdimensionid) | Yes |  |  |
| ` by_mm ` | ` array \| null ` | No | How far, \`\[x, y\]\` in millimetres of paper, a drag has taken its text without moving it yet (a drag the sheet shows where it goes): the snaps are those it has once \`drawing.object.move\` moves it that far. Left out, or \`\[0, 0\]\`: where it is. | default: ` null `; minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` by_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Input JSON Schema type DrawingDimensionId

` string `

A dimension's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingDimensionId": {
      "description": "A dimension's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.dimension.snaps` takes: the dimension being dragged.",
  "properties": {
    "by_mm": {
      "default": null,
      "description": "How far, `[x, y]` in millimetres of paper, a drag has taken its text without moving it yet (a\ndrag the sheet shows where it goes): the snaps are those it has once `drawing.object.move`\nmoves it that far. Left out, or `[0, 0]`: where it is.",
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
    "dimension": {
      "$ref": "#/$defs/DrawingDimensionId"
    }
  },
  "required": [
    "dimension"
  ],
  "title": "SnapsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.dimension.snaps\` answers: where a dimension's text snaps while it is dragged.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` across ` | ` array ` of ([` SnapResult `](#output-json-schema-type-snapresult)) | Yes | The places across its line, in order. |  |
| ` along ` | ` array ` of ([` SnapResult `](#output-json-schema-type-snapresult)) | Yes | The places along its line: the middle between its extension lines. |  |
| ` dimension ` | ` string ` | Yes |  |  |
| ` extensions_mm ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Its extension lines on the sheet now, each its two ends. |  |
| ` lines_mm ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Its dimension line on the sheet now, each piece its two ends (two when its text breaks it). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reach_mm ` | ` number \| null ` | No | The outermost point it measures on its line's side, across the line (along \`unit\` turned a quarter anticlockwise), in paper mm: the places are for that side. None without extension lines. | format: ` "double" ` |
| ` text_mm ` | ` array \| null ` | No | Its text's centre on the sheet now, which the places are for; none when it has no snaps. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` unit ` | ` array \| null ` | No | The unit direction of its line on the sheet; none when it has no snaps. | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` across `

- ` Array item ` — [` SnapResult `](#output-json-schema-type-snapresult)

### Structure: ` along `

- ` Array item ` — [` SnapResult `](#output-json-schema-type-snapresult)

### Structure: ` extensions_mm `

- ` Array item ` — ` array ` of (` array ` of (` number `)): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` lines_mm `

- ` Array item ` — ` array ` of (` array ` of (` number `)): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` text_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` unit `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Output JSON Schema type SnapResult

` object `

One place a dragged dimension's text snaps to (#29986).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at_mm ` | ` number ` | Yes | How far across its line (along \`unit\` turned a quarter left), or along it, from the sheet's lower-left corner, in paper mm, for its text's centre. | format: ` "double" ` |
| ` kind ` | ` string ` | Yes | \`part\_offset\`, \`spacing\`, \`fraction\` or \`centre\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fraction ` | ` array \| null ` | No | A fraction's numerator and denominator, of the gap between two parallel dimensions. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` steps ` | ` integer \| null ` | No | A spacing's count of spacings from the parallel dimension beside it. | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SnapResult": {
      "description": "One place a dragged dimension's text snaps to (#29986).",
      "properties": {
        "at_mm": {
          "description": "How far across its line (along `unit` turned a quarter left), or along it, from the sheet's\nlower-left corner, in paper mm, for its text's centre.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "A fraction's numerator and denominator, of the gap between two parallel dimensions.",
          "items": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "kind": {
          "description": "`part_offset`, `spacing`, `fraction` or `centre`.",
          "type": "string"
        },
        "steps": {
          "description": "A spacing's count of spacings from the parallel dimension beside it.",
          "format": "uint8",
          "maximum": 255,
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "at_mm",
        "kind"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.dimension.snaps` answers: where a dimension's text snaps while it is dragged.",
  "properties": {
    "across": {
      "description": "The places across its line, in order.",
      "items": {
        "$ref": "#/$defs/SnapResult"
      },
      "type": "array"
    },
    "along": {
      "description": "The places along its line: the middle between its extension lines.",
      "items": {
        "$ref": "#/$defs/SnapResult"
      },
      "type": "array"
    },
    "dimension": {
      "type": "string"
    },
    "extensions_mm": {
      "description": "Its extension lines on the sheet now, each its two ends.",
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
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "lines_mm": {
      "description": "Its dimension line on the sheet now, each piece its two ends (two when its text breaks it).",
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
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "reach_mm": {
      "description": "The outermost point it measures on its line's side, across the line (along `unit` turned a\nquarter anticlockwise), in paper mm: the places are for that side. None without extension lines.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "text_mm": {
      "description": "Its text's centre on the sheet now, which the places are for; none when it has no snaps.",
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
    "unit": {
      "description": "The unit direction of its line on the sheet; none when it has no snaps.",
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
    }
  },
  "required": [
    "dimension",
    "across",
    "along",
    "lines_mm",
    "extensions_mm"
  ],
  "title": "SnapsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
dimension: its id → {dimension, unit?: its line's unit direction on the sheet, across: [{at_mm, kind, steps?, fraction?}], along: [{at_mm, kind: centre}]}: where its text's centre snaps while it is dragged, in paper mm from the sheet's lower-left corner, across its line (along unit turned a quarter left) and along it. Across: part_offset, the drawing's dimension spacing (10 mm unless drawing.dimension_spacing.set changes it) past the outermost point it measures; spacing (steps 1 to 3), whole 7 mm spacings either side of each parallel dimension line beside it on the sheet; fraction ([num, den]: 1/2, 1/3, 2/3, 1/4, 3/4) of the gap between two of them next to each other. Along: centre, the middle between its extension lines. Only a linear, length, cylinder, silhouettes, faces, flat distance or flat length dimension's text is dragged along a line: the others have none. Put its text there with drawing.dimension.edit's text_to_mm. Read-only; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "dimension",
  "id": "drawing.dimension.snaps",
  "label": "Drawing Dimension Snaps",
  "panel": "",
  "params": "dimension: its id → {dimension, unit?: its line's unit direction on the sheet, across: [{at_mm, kind, steps?, fraction?}], along: [{at_mm, kind: centre}]}: where its text's centre snaps while it is dragged, in paper mm from the sheet's lower-left corner, across its line (along unit turned a quarter left) and along it. Across: part_offset, the drawing's dimension spacing (10 mm unless drawing.dimension_spacing.set changes it) past the outermost point it measures; spacing (steps 1 to 3), whole 7 mm spacings either side of each parallel dimension line beside it on the sheet; fraction ([num, den]: 1/2, 1/3, 2/3, 1/4, 3/4) of the gap between two of them next to each other. Along: centre, the middle between its extension lines. Only a linear, length, cylinder, silhouettes, faces, flat distance or flat length dimension's text is dragged along a line: the others have none. Put its text there with drawing.dimension.edit's text_to_mm. Read-only; no model is evaluated.",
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
