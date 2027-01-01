{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.drawing_bounds",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.drawing_bounds.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.drawing_bounds.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.drawing_bounds.json)

## Input JSON Schema

How big a drawing is in its own file, to size it before inserting it: the drawing is read as \`sketch.insert\_dxf\` and \`sketch.insert\_svg\` read it, and its bounds are the answer. Nothing is added to a sketch, so it needs no sketch and changes nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dpi ` | ` number \| null ` | No | The dots per inch an SVG's pixels are read at, 1 to 10000, as \`sketch.insert\_svg\`'s \`dpi\`. Default: 96. For SVG drawings; a DXF has no pixels. | format: ` "double" ` |
| ` fit ` | ` boolean \| null ` | No | Whether to also work out the smallest Simplify distance at which the insert fits a sketch, as \`auto\_simplify\`. Default: false. |  |
| ` format ` | ` string \| null ` | No | Which reader the drawing is read with, in any case: \`dxf\` reads a DXF, and so does any other text (\`format: "png"\` reads an SVG). Left out: a \`path\` ending in \`.dxf\` is a DXF, anything else an SVG. |  |
| ` path ` | ` not specified ` | No | The drawing file to read (not blank, fewer than 4096 UTF-8 bytes). Used when \`text\` is not given; ignored when it is. |  |
| ` text ` | [` DrawingText `](#input-json-schema-type-drawingtext) \| ` null ` | No | The drawing itself, as text. Wins over \`path\`. At most 16 MiB (\`MAX\_DRAWING\_BYTES\`). |  |


### Structure: ` text `

- ` anyOf 1 ` — [` DrawingText `](#input-json-schema-type-drawingtext)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type DrawingText

` string `




### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingText": {
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "text"
      ]
    },
    {
      "properties": {
        "path": {
          "maxLength": 4095,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      },
      "required": [
        "path"
      ]
    }
  ],
  "description": "How big a drawing is in its own file, to size it before inserting it: the drawing is read as\n`sketch.insert_dxf` and `sketch.insert_svg` read it, and its bounds are the answer. Nothing is\nadded to a sketch, so it needs no sketch and changes nothing.",
  "properties": {
    "dpi": {
      "description": "The dots per inch an SVG's pixels are read at, 1 to 10000, as `sketch.insert_svg`'s\n`dpi`. Default: 96. For SVG drawings; a DXF has no pixels.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "fit": {
      "description": "Whether to also work out the smallest Simplify distance at which the insert fits a\nsketch, as `auto_simplify`. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "format": {
      "description": "Which reader the drawing is read with, in any case: `dxf` reads a DXF, and so does any\nother text (`format: \"png\"` reads an SVG). Left out: a `path` ending in `.dxf` is a DXF,\nanything else an SVG.",
      "type": [
        "string",
        "null"
      ]
    },
    "path": {
      "description": "The drawing file to read (not blank, fewer than 4096 UTF-8 bytes). Used when `text` is\nnot given; ignored when it is."
    },
    "text": {
      "anyOf": [
        {
          "$ref": "#/$defs/DrawingText"
        },
        {
          "type": "null"
        }
      ],
      "description": "The drawing itself, as text. Wins over `path`. At most 16 MiB (`MAX_DRAWING_BYTES`)."
    }
  },
  "title": "DrawingBoundsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.drawing\_bounds\` returns: the box around the drawing's geometry, and the SVG sheet's box when the file has a sheet.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edges ` | ` integer ` | Yes | How many drawn entities the file has (lines, arcs, circles, ellipses, splines, conics and texts): about what the insert adds curves for, so a window can tell whether the sketch takes the drawing as drawn. This includes text and points, which do not become curves, and short edges that insertion may collapse when it welds endpoints. Placement, scale and the insertion tolerance can therefore change the number of curves actually added. | minimum: ` 0 `; format: ` "uint" ` |
| ` height ` | ` number ` | Yes | \`max\[1\] - min\[1\]\`: the box's height in mm. | format: ` "double" ` |
| ` max ` | ` array ` of (` number `) | Yes | The box's upper right corner, \`\[x, y\]\` in mm. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` min ` | ` array ` of (` number `) | Yes | The box's lower left corner, \`\[x, y\]\` in mm. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` width ` | ` number ` | Yes | \`max\[0\] - min\[0\]\`: the box's width in mm. | format: ` "double" ` |
| ` auto_simplify ` | ` number \| null ` | No | With \`fit\`: the smallest Simplify distance, mm on the drawing to 0.01, at which the insert adds it to a sketch without running out of points or curves: 0 when it fits as drawn. Left out when no distance up to the cap (a hundredth of the drawing's span, and 100 mm) does, and when \`fit\` is not given. | format: ` "double" ` |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` sheet ` | [` DrawingBox `](#output-json-schema-type-drawingbox) \| ` null ` | No | The SVG's sheet: its viewBox, else its width and height. Left out for a DXF, and for an SVG that names no sheet. |  |


### Structure: ` created `

- ` constraints ` — ` array ` of (` string `) (required in this object): Constraint ids, dimensions not among them.
    - ` Array item ` — ` string `
- ` curves ` — ` array ` of (` string `) (required in this object): Curve ids.
    - ` Array item ` — ` string `
- ` dimensions ` — ` array ` of (` string `) (required in this object): Dimension ids.
    - ` Array item ` — ` string `
- ` points ` — ` array ` of (` string `) (required in this object): Point ids.
    - ` Array item ` — ` string `
- ` wires ` — ` array ` of (` string `): The ids of 3D curves, when the command made any.
    - ` Array item ` — ` string `

### Structure: ` max `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` min `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sheet `

- ` anyOf 1 ` — [` DrawingBox `](#output-json-schema-type-drawingbox)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type DrawingBox

` object `

A box around drawn geometry, in millimetres: what \`sketch.insert\_dxf\` and \`sketch.insert\_svg\` size against when the caller gives a \`width\`. A DXF's coordinates are taken as they are; an SVG's user units are scaled by what its \`width\` and \`viewBox\` say, and a file that names no size is read at 96 dpi. The box is in SolidCraft's y-up coordinates, so a file whose y axis points down (an SVG) comes back turned over: a viewBox \`0 0 20 10\` at 1 mm per unit is \`min: \[0, -10\]\`, \`max: \[20, 0\]\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` height ` | ` number ` | Yes | \`max\[1\] - min\[1\]\`: the box's height in mm. | format: ` "double" ` |
| ` max ` | ` array ` of (` number `) | Yes | The box's upper right corner, \`\[x, y\]\` in mm. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` min ` | ` array ` of (` number `) | Yes | The box's lower left corner, \`\[x, y\]\` in mm. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` width ` | ` number ` | Yes | \`max\[0\] - min\[0\]\`: the box's width in mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "DrawingBox": {
      "description": "A box around drawn geometry, in millimetres: what `sketch.insert_dxf` and `sketch.insert_svg`\nsize against when the caller gives a `width`. A DXF's coordinates are taken as they are; an\nSVG's user units are scaled by what its `width` and `viewBox` say, and a file that names no\nsize is read at 96 dpi. The box is in SolidCraft's y-up coordinates, so a file whose y axis\npoints down (an SVG) comes back turned over: a viewBox `0 0 20 10` at 1 mm per unit is\n`min: [0, -10]`, `max: [20, 0]`.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "height": {
          "description": "`max[1] - min[1]`: the box's height in mm.",
          "format": "double",
          "type": "number"
        },
        "max": {
          "description": "The box's upper right corner, `[x, y]` in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "min": {
          "description": "The box's lower left corner, `[x, y]` in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "width": {
          "description": "`max[0] - min[0]`: the box's width in mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "min",
        "max",
        "width",
        "height"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.drawing_bounds` returns: the box around the drawing's geometry, and the SVG\nsheet's box when the file has a sheet.",
  "properties": {
    "auto_simplify": {
      "description": "With `fit`: the smallest Simplify distance, mm on the drawing to 0.01, at which the insert\nadds it to a sketch without running out of points or curves: 0 when it fits as drawn.\nLeft out when no distance up to the cap (a hundredth of the drawing's span, and 100 mm)\ndoes, and when `fit` is not given.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "created": {
      "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    },
    "edges": {
      "description": "How many drawn entities the file has (lines, arcs, circles, ellipses, splines, conics and\ntexts): about what the insert adds curves for, so a window can tell whether the sketch\ntakes the drawing as drawn. This includes text and points, which do not become curves,\nand short edges that insertion may collapse when it welds endpoints. Placement, scale\nand the insertion tolerance can therefore change the number of curves actually added.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "height": {
      "description": "`max[1] - min[1]`: the box's height in mm.",
      "format": "double",
      "type": "number"
    },
    "max": {
      "description": "The box's upper right corner, `[x, y]` in mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "min": {
      "description": "The box's lower left corner, `[x, y]` in mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sheet": {
      "anyOf": [
        {
          "$ref": "#/$defs/DrawingBox"
        },
        {
          "type": "null"
        }
      ],
      "description": "The SVG's sheet: its viewBox, else its width and height. Left out for a DXF, and for an\nSVG that names no sheet."
    },
    "width": {
      "description": "`max[0] - min[0]`: the box's width in mm.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "min",
    "max",
    "width",
    "height",
    "edges"
  ],
  "title": "DrawingBoundsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path | text: SVG or DXF (by `format`: "svg" | "dxf", default by the file name, else SVG); dpi?: SVG only, the dots per inch its pixels are read at, 1 to 10000 (default 96); fit?: bool (also work out the smallest Simplify distance, mm on the drawing to 0.01, at which `sketch.insert_svg`/`_dxf` would add it to a sketch without running out of points or curves — `auto_simplify`: 0 when it fits as drawn, left out when no distance up to the cap does; the window's Auto figures); returns min, max, width and height of the drawn geometry in the file's own size, how many drawn elements it has (`edges`, about what the insert adds curves for), and for an SVG with a viewBox (or width and height) its sheet: {min, max, width, height}
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "svg",
  "id": "sketch.drawing_bounds",
  "label": "Drawing Size",
  "panel": "",
  "params": "path | text: SVG or DXF (by `format`: \"svg\" | \"dxf\", default by the file name, else SVG); dpi?: SVG only, the dots per inch its pixels are read at, 1 to 10000 (default 96); fit?: bool (also work out the smallest Simplify distance, mm on the drawing to 0.01, at which `sketch.insert_svg`/`_dxf` would add it to a sketch without running out of points or curves — `auto_simplify`: 0 when it fits as drawn, left out when no distance up to the cap does; the window's Auto figures); returns min, max, width and height of the drawn geometry in the file's own size, how many drawn elements it has (`edges`, about what the insert adds curves for), and for an SVG with a viewBox (or width and height) its sheet: {min, max, width, height}",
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
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified, output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
