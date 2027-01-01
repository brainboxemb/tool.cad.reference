{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.insert_dxf",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.insert_dxf.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.insert_dxf.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.insert_dxf.json)

## Input JSON Schema

Insert a DXF drawing into a sketch as curves: the active sketch, or a new one when none is being edited. Give the drawing as \`path\` (an ASCII or a binary DXF file) or as \`text\` (ASCII DXF). Blocks are expanded. It can be sized, turned and placed. Text in the drawing becomes sketch text. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` align ` | [` DrawingAlign `](#input-json-schema-type-drawingalign) \| ` null ` | No | What \`at\` places: the file's origin ("origin") or the drawing's middle ("center", which it then also turns and scales about). Default: origin. |  |
| ` angle ` | [` AngleDegrees `](#input-json-schema-type-angledegrees) | No | A turn in degrees, about the drawing's origin (with \`align\` "center": about its middle). Default: 0. |  |
| ` at ` | [` Point2 `](#input-json-schema-type-point2) \| ` null ` | No | An offset, in mm, \[x, y\]. Default: \[0, 0\]. With \`align\` "origin" it is where the file's origin goes; with "center", where the drawing's middle goes. |  |
| ` at_z ` | ` number \| null ` | No | DXF 3D import only (\`three\_d\`), mm. Moves the placed drawing up or down, as \`at\` moves it across. It shifts the file's own heights (after \`scale\`) for both \`align\` choices, which leave the heights as they are. A value that is not finite is read as 0. Default: 0. | format: ` "double" ` |
| ` by_layer ` | ` boolean \| null ` | No | DXF 3D import only. \`true\` puts each layer in a 3D sketch of its own, named after the layer, when no sketch is being edited; \`false\` puts everything in one sketch. An edited sketch always takes everything. Default: true. | default: ` null ` |
| ` dpi ` | ` number \| null ` | No | The dots per inch an SVG's pixels (its user units, and lengths without a unit) are read at, 1 to 10000: a file drawn at 72 dpi comes in at the size it was drawn at with 72. Lengths with their own unit (\`mm\`, \`in\`, \`pt\`) keep it. Default: 96, as CSS has it. For SVG drawings; a DXF has no pixels. | default: ` null `; format: ` "double" ` |
| ` fixed ` | ` boolean \| null ` | No | \`true\` puts a Fix constraint on every point the drawing adds (as \`sketch.constraint.fix\` does), so it stays where it is put; a circle's or ellipse's radius stays free, and text and the points the sketch already had are not touched. With \`group\`, only the group's two axis ends are fixed (and any point no curve holds), which holds the whole group; Ungroup Group then leaves its curves free and only the axis line fixed. Default: false. | default: ` null ` |
| ` flatten ` | ` number \| null ` | No | DXF 3D import only. A closed polyline whose corners lie within this many mm of one plane, measured after the drawing is placed, is snapped onto that plane (loops that share corners are flattened together and stay joined), so it is found as a planar 3D loop; one further off is left as measured. Default: none (0): nothing is moved. | default: ` null `; format: ` "double" ` |
| ` flip_x ` | ` boolean \| null ` | No | SVG only. \`true\` mirrors the drawing left to right about the anchor (the file's origin with \`align\` "origin", or the drawing's or sheet's middle with \`align\` "center"), before \`angle\` turns it. Text keeps readable letters at its mirrored position, with a warning. Default: false. | default: ` null ` |
| ` flip_y ` | ` boolean \| null ` | No | SVG only. \`true\` mirrors the drawing top to bottom about the anchor (the file's origin with \`align\` "origin", or the drawing's or sheet's middle with \`align\` "center"), before \`angle\` turns it. Text keeps readable letters at its mirrored position, with a warning. With \`flip\_x\` too, the drawing turns 180 degrees (including its text). Default: false. | default: ` null ` |
| ` group ` | ` boolean \| null ` | No | \`true\` makes the curves the drawing adds one group, as \`sketch.group.make\` makes one, with Fixed scale: they keep their shape and move and turn as one. The group's origin goes where \`at\` puts the file's origin (with \`align\` "center", the drawing's middle; with \`size\_from\` "viewbox" as well, the sheet's middle) and its axis runs along \`angle\`, about as long as the drawing is large. Text in the drawing joins the group too. The reply's \`group\` gives the group. Default: false. | default: ` null ` |
| ` height ` | ` not specified ` | No | The drawing's height in mm after sizing, before rotation; the aspect ratio is kept. Wins over \`scale\`; ignored when \`width\` is given. The drawing must have a height. |  |
| ` layers ` | ` array \| null ` | No | DXF with \`three\_d\` only. The layers to read, by name (any case): only the entities on them come in. A name the file has no layer for is refused, and the message lists the layers it does have. Default: every layer. | default: ` null ` |
| ` name ` | ` not specified ` | No | Read only when no sketch is being edited: the new sketch's name. Ignored (and not checked) while a sketch is being edited. |  |
| ` path ` | ` not specified ` | No | The drawing file to read (not blank, fewer than 4096 UTF-8 bytes). Used when \`text\` is not given; ignored when it is. |  |
| ` plane ` | ` not specified ` | No | Read only when no sketch is being edited: the plane of the new sketch, as \`sketch.create\` takes it. Default: XY. Ignored (and not checked) while a sketch is being edited. |  |
| ` scale ` | ` not specified ` | No | A size factor, 1e-9 to 1e6 (a value outside is read as 1). Default: 1. Used only when neither \`width\` nor \`height\` is given. |  |
| ` simplify ` | ` number \| null ` | No | How far in mm a removed vertex may lie from the outline kept, measured on the drawing as it is drawn (the same at any \`scale\`), 0 to 100 (a value outside is brought inside, and never more than a hundredth of the drawing). Runs of consecutive lines that meet end to end are replaced by fewer lines that follow them within it, so a dense drawing comes in with fewer curves; arcs, circles, ellipses, splines, conics and text stay as drawn. Default: 0, every edge as drawn. | default: ` null `; format: ` "double" ` |
| ` size_from ` | [` DrawingSizeFrom `](#input-json-schema-type-drawingsizefrom) \| ` null ` | No | What \`width\`, \`height\` and the middle of \`align\` "center" refer to: the bounds of the drawn geometry ("geometry") or the SVG sheet ("viewbox": its viewBox, else its width and height). Default: geometry. "viewbox" is for SVG drawings that have a sheet; a DXF has none. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch to insert into: its feature id or its name. Default: the one being edited (a new one when none is). |  |
| ` text ` | [` DrawingText `](#input-json-schema-type-drawingtext) \| ` null ` | No | The drawing itself, as text. Wins over \`path\`. At most 64 MiB (\`MAX\_DRAWING\_BYTES\`). |  |
| ` text_sketch ` | ` boolean \| null ` | No | DXF only. \`true\` puts the drawing's text in a sketch of its own named "Text", on the same plane, when no sketch is being edited (an edited sketch keeps its text as before). With \`three\_d\` this is also the only way text comes in: flat, at each label's X and Y, placed like the rest, from the \`layers\` read and not from inside blocks. That sketch lies at the mean height of the file's points, else the middle of the placed heights. Both sketches are finished. Default: false. |  |
| ` three_d ` | ` boolean \| null ` | No | DXF only. \`true\` reads the drawing in 3D: LINE, POINT, POLYLINE (3D vertices) and LWPOLYLINE keep their Z and come in as 3D lines and points in a 3D sketch (turned on for the sketch). Arcs, circles, splines, text and blocks are left out. The file's \`$INSUNITS\` apply, and \`scale\`, \`width\`, \`height\`, \`angle\` (about Z), \`align\` and \`at\` (\[x, y\]) place the drawing as they do in 2D. \`group\` and \`simplify\` are refused with it. Default: false, which flattens onto the sketch plane as before. | default: ` null ` |
| ` tolerance ` | ` number \| null ` | No | The distance in mm within which ends join into one point, 1e-9 to 10 (a value outside is brought inside; one that is not above 0 reads as the default). Default: 0.0001. | default: ` null `; format: ` "double" ` |
| ` width ` | [` PositiveMm `](#input-json-schema-type-positivemm) | No | The drawing's width in mm after sizing, before rotation; the aspect ratio is kept. Wins over \`height\` and \`scale\`. The drawing must have a width. |  |


### Structure: ` align `

- ` anyOf 1 ` — [` DrawingAlign `](#input-json-schema-type-drawingalign)
- ` anyOf 2 ` — ` null `

### Structure: ` at `

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` null `

### Structure: ` layers `

- ` Array item ` — ` string `

### Structure: ` size_from `

- ` anyOf 1 ` — [` DrawingSizeFrom `](#input-json-schema-type-drawingsizefrom)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Structure: ` text `

- ` anyOf 1 ` — [` DrawingText `](#input-json-schema-type-drawingtext)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleDegrees

` number `

An angle in degrees.


#### Input JSON Schema type DrawingAlign

` string `

What \`at\` places: "origin" (the file's origin goes there) or "center" (the drawing's middle goes there, and it turns and scales about it). Lower case only. enum: ` ["origin", "center"] `


#### Input JSON Schema type DrawingSizeFrom

` string `

What \`width\` and \`height\` size: "geometry" (the bounds of the drawn geometry) or "viewbox" (the SVG sheet: its viewBox, else its width and height). Lower case only. enum: ` ["geometry", "viewbox"] `


#### Input JSON Schema type DrawingText

` string `




#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type PositiveMm

` number `

A size in mm, above 0. exclusiveMinimum: ` 0 `


#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AngleDegrees": {
      "description": "An angle in degrees.",
      "type": "number"
    },
    "DrawingAlign": {
      "description": "What `at` places: \"origin\" (the file's origin goes there) or \"center\" (the drawing's middle goes there, and it turns and scales about it). Lower case only.",
      "enum": [
        "origin",
        "center"
      ],
      "type": "string"
    },
    "DrawingSizeFrom": {
      "description": "What `width` and `height` size: \"geometry\" (the bounds of the drawn geometry) or \"viewbox\" (the SVG sheet: its viewBox, else its width and height). Lower case only.",
      "enum": [
        "geometry",
        "viewbox"
      ],
      "type": "string"
    },
    "DrawingText": {
      "type": "string"
    },
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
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
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
    },
    "PositiveMm": {
      "description": "A size in mm, above 0.",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "SketchTarget": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "The sketch: its feature id or its name (default: the one being edited)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "allOf": [
    {
      "anyOf": [
        {
          "required": [
            "width"
          ]
        },
        {
          "properties": {
            "height": {
              "$ref": "#/$defs/PositiveMm",
              "description": "The drawing's height in mm after sizing, before rotation; the aspect ratio is kept. Wins\nover `scale`; ignored when `width` is given. The drawing must have a height."
            }
          }
        }
      ]
    },
    {
      "anyOf": [
        {
          "required": [
            "width"
          ]
        },
        {
          "required": [
            "height"
          ]
        },
        {
          "properties": {
            "scale": {
              "default": null,
              "description": "A size factor, 1e-9 to 1e6 (a value outside is read as 1). Default: 1. Used only when\nneither `width` nor `height` is given.",
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            }
          }
        }
      ]
    }
  ],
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
  "description": "Insert a DXF drawing into a sketch as curves: the active sketch, or a new one when none is being edited. Give the drawing as `path` (an ASCII or a binary DXF file) or as `text` (ASCII DXF). Blocks are expanded. It can be sized, turned and placed. Text in the drawing becomes sketch text. One undo step.",
  "properties": {
    "align": {
      "anyOf": [
        {
          "$ref": "#/$defs/DrawingAlign"
        },
        {
          "type": "null"
        }
      ],
      "description": "What `at` places: the file's origin (\"origin\") or the drawing's middle (\"center\", which it\nthen also turns and scales about). Default: origin."
    },
    "angle": {
      "$ref": "#/$defs/AngleDegrees",
      "description": "A turn in degrees, about the drawing's origin (with `align` \"center\": about its middle).\nDefault: 0."
    },
    "at": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "type": "null"
        }
      ],
      "description": "An offset, in mm, [x, y]. Default: [0, 0]. With `align` \"origin\" it is where the file's\norigin goes; with \"center\", where the drawing's middle goes."
    },
    "at_z": {
      "description": "DXF 3D import only (`three_d`), mm. Moves the placed drawing up or down, as `at` moves it\nacross. It shifts the file's own heights (after `scale`) for both `align` choices, which\nleave the heights as they are. A value that is not finite is read as 0. Default: 0.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "by_layer": {
      "default": null,
      "description": "DXF 3D import only. `true` puts each layer in a 3D sketch of its own, named after the layer,\nwhen no sketch is being edited; `false` puts everything in one sketch. An edited sketch\nalways takes everything. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "dpi": {
      "default": null,
      "description": "The dots per inch an SVG's pixels (its user units, and lengths without a unit) are read at,\n1 to 10000: a file drawn at 72 dpi comes in at the size it was drawn at with 72. Lengths\nwith their own unit (`mm`, `in`, `pt`) keep it. Default: 96, as CSS has it. For SVG\ndrawings; a DXF has no pixels.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "fixed": {
      "default": null,
      "description": "`true` puts a Fix constraint on every point the drawing adds (as `sketch.constraint.fix`\ndoes), so it stays where it is put; a circle's or ellipse's radius stays free, and text and\nthe points the sketch already had are not touched. With `group`, only the group's two\naxis ends are fixed (and any point no curve holds), which holds the whole group; Ungroup\nGroup then leaves its curves free and only the axis line fixed. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "flatten": {
      "default": null,
      "description": "DXF 3D import only. A closed polyline whose corners lie within this many mm of one plane,\nmeasured after the drawing is placed, is snapped onto that plane (loops that share corners are flattened together and stay joined),\nso it is found as a planar 3D loop; one further off is left as measured. Default: none (0):\nnothing is moved.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "flip_x": {
      "default": null,
      "description": "SVG only. `true` mirrors the drawing left to right about the anchor (the file's origin\nwith `align` \"origin\", or the drawing's or sheet's middle with `align` \"center\"), before\n`angle` turns it. Text keeps readable letters at its mirrored position, with a warning.\nDefault: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "flip_y": {
      "default": null,
      "description": "SVG only. `true` mirrors the drawing top to bottom about the anchor (the file's origin\nwith `align` \"origin\", or the drawing's or sheet's middle with `align` \"center\"), before\n`angle` turns it. Text keeps readable letters at its mirrored position, with a warning.\nWith `flip_x` too, the drawing turns 180 degrees (including its text). Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "group": {
      "default": null,
      "description": "`true` makes the curves the drawing adds one group, as `sketch.group.make` makes one, with Fixed\nscale: they keep their shape and move and turn as one. The group's origin goes where `at`\nputs the file's origin (with `align` \"center\", the drawing's middle; with `size_from`\n\"viewbox\" as well, the sheet's middle) and its axis runs along `angle`, about as long as\nthe drawing is large. Text in the drawing joins the group too.\nThe reply's `group` gives the group. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "height": {
      "description": "The drawing's height in mm after sizing, before rotation; the aspect ratio is kept. Wins\nover `scale`; ignored when `width` is given. The drawing must have a height."
    },
    "layers": {
      "default": null,
      "description": "DXF with `three_d` only. The layers to read, by name (any case): only the entities on them\ncome in. A name the file has no layer for is refused, and the message lists the layers it\ndoes have. Default: every layer.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "name": {
      "description": "Read only when no sketch is being edited: the new sketch's name. Ignored (and not checked)\nwhile a sketch is being edited."
    },
    "path": {
      "description": "The drawing file to read (not blank, fewer than 4096 UTF-8 bytes). Used when `text` is\nnot given; ignored when it is."
    },
    "plane": {
      "description": "Read only when no sketch is being edited: the plane of the new sketch, as `sketch.create`\ntakes it. Default: XY. Ignored (and not checked) while a sketch is being edited."
    },
    "scale": {
      "description": "A size factor, 1e-9 to 1e6 (a value outside is read as 1). Default: 1. Used only when\nneither `width` nor `height` is given."
    },
    "simplify": {
      "default": null,
      "description": "How far in mm a removed vertex may lie from the outline kept, measured on the drawing as\nit is drawn (the same at any `scale`), 0 to 100 (a value outside is brought inside, and\nnever more than a hundredth of the drawing). Runs of consecutive lines that meet end to\nend are replaced by fewer lines that follow them within it, so a dense drawing comes in\nwith fewer curves; arcs, circles, ellipses, splines, conics and text stay as drawn.\nDefault: 0, every edge as drawn.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "size_from": {
      "anyOf": [
        {
          "$ref": "#/$defs/DrawingSizeFrom"
        },
        {
          "type": "null"
        }
      ],
      "description": "What `width`, `height` and the middle of `align` \"center\" refer to: the bounds of the\ndrawn geometry (\"geometry\") or the SVG sheet (\"viewbox\": its viewBox, else its width and\nheight). Default: geometry. \"viewbox\" is for SVG drawings that have a sheet; a DXF has none."
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch to insert into: its feature id or its name. Default: the one being edited (a\nnew one when none is)."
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
      "description": "The drawing itself, as text. Wins over `path`. At most 64 MiB (`MAX_DRAWING_BYTES`)."
    },
    "text_sketch": {
      "description": "DXF only. `true` puts the drawing's text in a sketch of its own named \"Text\", on the same\nplane, when no sketch is being edited (an edited sketch keeps its text as before). With\n`three_d` this is also the only way text comes in: flat, at each label's X and Y, placed\nlike the rest, from the `layers` read and not from inside blocks. That sketch lies at the\nmean height of the file's points, else the middle of the placed heights. Both sketches are finished. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "three_d": {
      "default": null,
      "description": "DXF only. `true` reads the drawing in 3D: LINE, POINT, POLYLINE (3D vertices) and LWPOLYLINE\nkeep their Z and come in as 3D lines and points in a 3D sketch (turned on for the sketch).\nArcs, circles, splines, text and blocks are left out. The file's `$INSUNITS` apply, and\n`scale`, `width`, `height`, `angle` (about Z), `align` and `at` ([x, y]) place the drawing\nas they do in 2D. `group` and `simplify` are refused with it. Default: false, which\nflattens onto the sketch plane as before.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "tolerance": {
      "default": null,
      "description": "The distance in mm within which ends join into one point, 1e-9 to 10 (a value outside is\nbrought inside; one that is not above 0 reads as the default). Default: 0.0001.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "width": {
      "$ref": "#/$defs/PositiveMm",
      "description": "The drawing's width in mm after sizing, before rotation; the aspect ratio is kept. Wins\nover `height` and `scale`. The drawing must have a width."
    }
  },
  "title": "InsertDxfParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.insert\_dxf\` and \`sketch.insert\_svg\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` created_sketch ` | ` integer \| null ` | Yes | The new sketch's id when no sketch was being edited and one was made; else null. | minimum: ` 0 `; format: ` "uint64" ` |
| ` curves ` | ` integer ` | Yes | How many curves were added. | minimum: ` 0 `; format: ` "uint" ` |
| ` info ` | [` SketchSolve `](#output-json-schema-type-sketchsolve) \| ` null ` | Yes | The sketch's solve afterwards; null when it was not solved. |  |
| ` sketch ` | ` integer ` | Yes | The sketch the drawing went into, by feature id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` texts ` | ` integer ` | Yes | How many sketch texts were added. | minimum: ` 0 `; format: ` "uint" ` |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fixed ` | ` integer \| null ` | No | With \`fixed: true\`: how many points got a Fix constraint. Left out otherwise. | minimum: ` 0 `; format: ` "uint" ` |
| ` group ` | [` InsertedGroup `](#output-json-schema-type-insertedgroup) \| ` null ` | No | With \`group: true\`: the group the drawing's curves became. Left out otherwise, and when the drawing added no curves. |  |
| ` layers ` | ` array ` of ([` InsertedLayer `](#output-json-schema-type-insertedlayer)) | No | With a 3D DXF import into one sketch per layer: each layer, its sketch and how many curves and points it holds. Left out otherwise. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` text_sketch ` | ` integer \| null ` | No | With \`text\_sketch\`: the sketch the drawing's text went into. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` warnings ` | ` array ` of (` string `) | No | What the reading kept as drawn but warns about: each SVG curve SolidCraft's curve check refuses, by its number in the drawing and its ends, so a body made from it would fail. Left out when there is none. |  |


### Structure: ` created `

- ` anyOf 1 ` — [` Created `](#output-json-schema-type-created)
- ` anyOf 2 ` — ` null `

### Structure: ` group `

- ` anyOf 1 ` — [` InsertedGroup `](#output-json-schema-type-insertedgroup)
- ` anyOf 2 ` — ` null `

### Structure: ` info `

- ` anyOf 1 ` — [` SketchSolve `](#output-json-schema-type-sketchsolve)
- ` anyOf 2 ` — ` null `

### Structure: ` layers `

- ` Array item ` — [` InsertedLayer `](#output-json-schema-type-insertedlayer)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Created

` object `

What a command added to its sketch: the ids that the sketch has now and did not before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | Constraint ids, dimensions not among them. |  |
| ` curves ` | ` array ` of (` string `) | Yes | Curve ids. |  |
| ` dimensions ` | ` array ` of (` string `) | Yes | Dimension ids. |  |
| ` points ` | ` array ` of (` string `) | Yes | Point ids. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` wires ` | ` array ` of (` string `) | No | The ids of 3D curves, when the command made any. |  |


#### Output JSON Schema type InsertedGroup

` object `

The group an insert with \`group: true\` made: its id, with the axis and origin \`sketch.group.make\` also replies with.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` string ` | Yes | The group's axis, a construction line from its origin along the insert angle: constrain it to turn the group. |  |
| ` id ` | ` string ` | Yes | The group's id. |  |
| ` origin ` | ` string ` | Yes | The group's origin, the axis start: constrain it to place the group. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InsertedLayer

` object `

One DXF layer of a per-layer 3D import.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` integer ` | Yes | How many curves and points it holds. | minimum: ` 0 `; format: ` "uint" ` |
| ` layer ` | ` string ` | Yes | The layer's name in the file. |  |
| ` sketch ` | ` integer ` | Yes | The 3D sketch it went into, by feature id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SketchSolve

` object `

A sketch's solve, as the sketch commands report it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | The degrees of freedom left (0 = fully constrained). | minimum: ` 0 `; format: ` "uint" ` |
| ` solved ` | ` boolean ` | Yes | Whether the solve kept the sketch's orientation. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Created": {
      "description": "What a command added to its sketch: the ids that the sketch has now and did not before.",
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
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
    "InsertedGroup": {
      "description": "The group an insert with `group: true` made: its id, with the axis and origin `sketch.group.make`\nalso replies with.",
      "properties": {
        "axis": {
          "description": "The group's axis, a construction line from its origin along the insert angle: constrain\nit to turn the group.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The group's id.",
          "type": "string"
        },
        "origin": {
          "description": "The group's origin, the axis start: constrain it to place the group.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "axis",
        "origin"
      ],
      "type": "object"
    },
    "InsertedLayer": {
      "description": "One DXF layer of a per-layer 3D import.",
      "properties": {
        "curves": {
          "description": "How many curves and points it holds.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "layer": {
          "description": "The layer's name in the file.",
          "type": "string"
        },
        "sketch": {
          "description": "The 3D sketch it went into, by feature id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "layer",
        "sketch",
        "curves"
      ],
      "type": "object"
    },
    "SketchSolve": {
      "description": "A sketch's solve, as the sketch commands report it.",
      "properties": {
        "dof": {
          "description": "The degrees of freedom left (0 = fully constrained).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "solved": {
          "description": "Whether the solve kept the sketch's orientation.",
          "type": "boolean"
        }
      },
      "required": [
        "solved",
        "dof"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.insert_dxf` and `sketch.insert_svg` return.",
  "properties": {
    "created": {
      "anyOf": [
        {
          "$ref": "#/$defs/Created"
        },
        {
          "type": "null"
        }
      ],
      "description": "Everything the call added to the sketch: `{points, curves, constraints, dimensions}`."
    },
    "created_sketch": {
      "description": "The new sketch's id when no sketch was being edited and one was made; else null.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "curves": {
      "description": "How many curves were added.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fixed": {
      "description": "With `fixed: true`: how many points got a Fix constraint. Left out otherwise.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "group": {
      "anyOf": [
        {
          "$ref": "#/$defs/InsertedGroup"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `group: true`: the group the drawing's curves became. Left out otherwise, and when\nthe drawing added no curves."
    },
    "info": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchSolve"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch's solve afterwards; null when it was not solved."
    },
    "layers": {
      "description": "With a 3D DXF import into one sketch per layer: each layer, its sketch and how many curves\nand points it holds. Left out otherwise.",
      "items": {
        "$ref": "#/$defs/InsertedLayer"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch the drawing went into, by feature id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "text_sketch": {
      "description": "With `text_sketch`: the sketch the drawing's text went into. Left out otherwise.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "texts": {
      "description": "How many sketch texts were added.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "warnings": {
      "description": "What the reading kept as drawn but warns about: each SVG curve SolidCraft's curve check\nrefuses, by its number in the drawing and its ends, so a body made from it would fail.\nLeft out when there is none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "sketch",
    "created_sketch",
    "curves",
    "texts",
    "info"
  ],
  "title": "DrawingInserted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path | text: DXF, ASCII or (by `path`) binary (blocks expanded); at?: [x,y] offset, scale? | width? | height?: mm, the size of the drawn geometry's bounds before rotation, aspect kept (win over scale); angle?: degrees, about the drawing's origin (or its centre); align?: "origin" (default: `at` is where the file's origin goes) | "center" (`at` is where the drawing's middle goes and it turns and scales about it); tolerance?: mm within which ends join (default 0.0001); simplify?: mm on the drawing as it is drawn, at any scale, 0 to 100 (default 0: every edge as drawn) — runs of lines that meet end to end are replaced by fewer lines that follow them within this distance, so a dense drawing comes in with fewer curves (arcs, circles, splines and text stay as drawn); group?: bool (default false: the curves it adds become one group, as sketch.group.make makes one, with Fixed scale: its origin where `at` puts the file's origin (or the drawing's middle with align center), its axis along `angle` and about the drawing's size; imported text joins the group; the reply's `group` gives its id, axis and origin); fixed?: bool (a Fix constraint on every point the drawing adds, as sketch.constraint.fix puts one; a circle's or ellipse's radius stays free; with group, only the group's two axis ends and the points no curve holds, so Ungroup then leaves its curves free and only the axis line fixed; default false); plane?: (when no sketch is active, a new sketch on it; default XY). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sketch_dxf",
  "id": "sketch.insert_dxf",
  "label": "Insert DXF",
  "panel": "INSERT",
  "params": "path | text: DXF, ASCII or (by `path`) binary (blocks expanded); at?: [x,y] offset, scale? | width? | height?: mm, the size of the drawn geometry's bounds before rotation, aspect kept (win over scale); angle?: degrees, about the drawing's origin (or its centre); align?: \"origin\" (default: `at` is where the file's origin goes) | \"center\" (`at` is where the drawing's middle goes and it turns and scales about it); tolerance?: mm within which ends join (default 0.0001); simplify?: mm on the drawing as it is drawn, at any scale, 0 to 100 (default 0: every edge as drawn) — runs of lines that meet end to end are replaced by fewer lines that follow them within this distance, so a dense drawing comes in with fewer curves (arcs, circles, splines and text stay as drawn); group?: bool (default false: the curves it adds become one group, as sketch.group.make makes one, with Fixed scale: its origin where `at` puts the file's origin (or the drawing's middle with align center), its axis along `angle` and about the drawing's size; imported text joins the group; the reply's `group` gives its id, axis and origin); fixed?: bool (a Fix constraint on every point the drawing adds, as sketch.constraint.fix puts one; a circle's or ellipse's radius stays free; with group, only the group's two axis ends and the points no curve holds, so Ungroup then leaves its curves free and only the axis line fixed; default false); plane?: (when no sketch is active, a new sketch on it; default XY). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "2d",
      "in_menu": false,
      "label": "Insert DXF",
      "tab": "Insert"
    },
    {
      "group": "Reference",
      "in_menu": true,
      "label": "Insert DXF",
      "tab": "Sketch"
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
| 0.79.0 (current) | unchanged | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
