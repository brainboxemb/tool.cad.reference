{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.print — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-drawing.print.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.print.md)

[Current command](../commands/drawing.print.md)

## Input: introduced

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.45.0**

```json
null
```

**0.48.1**

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Print the whole open drawing: its PDF, written to a file or returned.",
  "properties": {
    "path": {
      "description": "The .pdf file to write. The app's own print takes the PDF's bytes in-process instead.",
      "type": "string"
    }
  },
  "title": "PrintParams",
  "type": "object"
}
```

## Output: introduced

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.45.0**

```json
null
```

**0.48.1**

```json
{
  "$defs": {
    "ExportFormat": {
      "description": "A sheet export's file format.",
      "oneOf": [
        {
          "enum": [
            "svg",
            "png"
          ],
          "type": "string"
        },
        {
          "const": "pdf",
          "description": "Vector, at the sheet's paper size, one page a sheet.",
          "type": "string"
        },
        {
          "const": "dxf",
          "description": "Lines in millimetres, a layer for each kind of line; pictures left out.",
          "type": "string"
        }
      ]
    },
    "ExportReport": {
      "description": "What a writer did that the scene didn't say.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "pictures_left_out": {
          "description": "A DXF's pictures (shaded views, images), left out: it holds only lines.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "pieces_merged": {
          "description": "Pieces too short for the nanometre grid, merged into the next.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "pixels": {
          "description": "A PNG's width and height in pixels.",
          "items": {
            "format": "uint32",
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
        "widths_snapped": {
          "description": "Stroke widths under half a nanometre, written as one nanometre.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "widths_snapped",
        "pieces_merged"
      ],
      "type": "object"
    },
    "LinesStatsResult": {
      "description": "What working out the lines cost, as the view DXF reports it.",
      "properties": {
        "bodies": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occlusion_ms": {
          "format": "double",
          "type": "number"
        },
        "prepare_ms": {
          "format": "double",
          "type": "number"
        },
        "projection_ms": {
          "format": "double",
          "type": "number"
        },
        "segments": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "shared_meshes": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "triangles": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "bodies",
        "shared_meshes",
        "triangles",
        "segments",
        "prepare_ms",
        "projection_ms",
        "occlusion_ms"
      ],
      "type": "object"
    },
    "SheetSceneBalloon": {
      "description": "One balloon of a view on the sheet: where the edge its arrow ends on stands with the model, in\n`drawing.dimension.inspect`'s words; what it reads of its parts list, in\n`drawing.balloon.inspect`'s words, and its number when it has one; and whether it is in the scene,\nwith why not, or what of it is left out.",
      "properties": {
        "balloon": {
          "type": "string"
        },
        "drawn": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "item": {
          "type": [
            "string",
            "null"
          ]
        },
        "row_status": {
          "description": "`ok`, `no_list`, `not_found`, `reference`, `no_row` or `unread` (its list's design can't be read).",
          "type": "string"
        },
        "status": {
          "type": "string"
        },
        "view": {
          "type": "string"
        },
        "why": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "balloon",
        "view",
        "status",
        "row_status",
        "drawn"
      ],
      "type": "object"
    },
    "SheetSceneDimension": {
      "description": "One dimension of a view on the sheet: where it stands with the model, in\n`drawing.dimension.inspect`'s words, and whether its lines are in the scene, with why not.",
      "properties": {
        "dimension": {
          "type": "string"
        },
        "drawn": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "status": {
          "type": "string"
        },
        "view": {
          "type": "string"
        },
        "why": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "dimension",
        "view",
        "status",
        "drawn"
      ],
      "type": "object"
    },
    "SheetSceneFill": {
      "additionalProperties": false,
      "description": "A fill retains its saved last region when its exact boundary is lost.\nFailed expansion draws nothing. Both conditions prevent export.",
      "properties": {
        "fill": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "type": [
            "string",
            "null"
          ]
        },
        "sketch": {
          "type": "string"
        },
        "status": {
          "enum": [
            "drawn",
            "lost_boundary",
            "failed"
          ],
          "type": "string"
        }
      },
      "required": [
        "fill",
        "sketch",
        "status"
      ],
      "type": "object"
    },
    "SheetSceneHatch": {
      "description": "One body's hatching in a section view: its lines' angle on paper (45 or 135 degrees) and\nspacing, or painted solid when its cut faces are too thin to hatch.",
      "properties": {
        "angle_deg": {
          "format": "double",
          "type": "number"
        },
        "body": {
          "type": "string"
        },
        "filled": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "spacing_mm": {
          "format": "double",
          "type": "number"
        },
        "strokes": {
          "description": "How many hatch lines it drew: none when it is filled.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "body",
        "angle_deg",
        "spacing_mm",
        "filled",
        "strokes"
      ],
      "type": "object"
    },
    "SheetSceneLabel": {
      "description": "A view's label on the sheet: whether it is in the scene, with why not, or why its text is left out.",
      "properties": {
        "drawn": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "why": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "drawn"
      ],
      "type": "object"
    },
    "SheetSceneNote": {
      "description": "One note of the sheet: on a view (or what it shows) or on the sheet itself; where what it points\nat stands with the model, in `drawing.dimension.inspect`'s words (ok when it points at nothing);\nand whether it is in the scene, with why not, or what of it is left out.",
      "properties": {
        "drawn": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "note": {
          "type": "string"
        },
        "status": {
          "type": "string"
        },
        "view": {
          "description": "The view it moves with; none for a note on the sheet.",
          "type": [
            "string",
            "null"
          ]
        },
        "why": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "note",
        "status",
        "drawn"
      ],
      "type": "object"
    },
    "SheetSceneSketch": {
      "additionalProperties": false,
      "description": "One sheet sketch, in id order. `drawn` admits exact scene geometry; a selected writer can\nstill refuse that geometry. A failed sketch draws nothing and reports why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "type": [
            "string",
            "null"
          ]
        },
        "sketch": {
          "type": "string"
        },
        "status": {
          "enum": [
            "drawn",
            "failed"
          ],
          "type": "string"
        }
      },
      "required": [
        "sketch",
        "status"
      ],
      "type": "object"
    },
    "SheetSceneTable": {
      "description": "One table on the sheet: `ok`, or `failed` when it can't be read or laid out, and whether its lines\nare in the scene, with why not. The rest of the sheet still draws.",
      "properties": {
        "drawn": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "status": {
          "type": "string"
        },
        "table": {
          "type": "string"
        },
        "why": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "table",
        "status",
        "drawn"
      ],
      "type": "object"
    },
    "SheetSceneView": {
      "description": "One view on the sheet: `drawn`, `placeholder` (nothing to measure, so no lines) or `failed`,\nwith why. A drawn view can say why too, as a note does: its position names joints that are gone.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hatches": {
          "description": "A section view's hatching, one entry per body it cut, in the order the view shows them.",
          "items": {
            "$ref": "#/$defs/SheetSceneHatch"
          },
          "type": "array"
        },
        "label": {
          "anyOf": [
            {
              "$ref": "#/$defs/SheetSceneLabel"
            },
            {
              "type": "null"
            }
          ],
          "description": "Its label, when it draws one (a view placed apart from its projection place)."
        },
        "reason": {
          "type": [
            "string",
            "null"
          ]
        },
        "stats": {
          "anyOf": [
            {
              "$ref": "#/$defs/LinesStatsResult"
            },
            {
              "type": "null"
            }
          ],
          "description": "What working out its lines cost, when they were."
        },
        "status": {
          "type": "string"
        },
        "view": {
          "type": "string"
        }
      },
      "required": [
        "view",
        "status"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.export` returns.",
  "properties": {
    "balloons": {
      "description": "Each balloon of a view on the sheet, as `drawing.scene` reports it.",
      "items": {
        "$ref": "#/$defs/SheetSceneBalloon"
      },
      "type": "array"
    },
    "bytes": {
      "description": "The document's size in bytes.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "dimensions": {
      "description": "Each dimension of a view on the sheet, as `drawing.scene` reports it: one that isn't drawn\nleaves the file written, and says why here.",
      "items": {
        "$ref": "#/$defs/SheetSceneDimension"
      },
      "type": "array"
    },
    "dxf": {
      "description": "The DXF's text when no path was given.",
      "type": [
        "string",
        "null"
      ]
    },
    "fills": {
      "description": "Each fill and its boundary/expansion status, as drawing.scene reports it.",
      "items": {
        "$ref": "#/$defs/SheetSceneFill"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "$ref": "#/$defs/ExportFormat"
    },
    "notes": {
      "description": "Each note on the sheet or its views, as `drawing.scene` reports it.",
      "items": {
        "$ref": "#/$defs/SheetSceneNote"
      },
      "type": "array"
    },
    "out_of_date": {
      "description": "What a deferred drawing wrote as it last was, as `drawing.scene` reports it.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "pages": {
      "description": "A PDF's sheets, one page each, in page order.",
      "items": {
        "type": "string"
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
    "path": {
      "description": "The file written, when a path was given.",
      "type": [
        "string",
        "null"
      ]
    },
    "report": {
      "$ref": "#/$defs/ExportReport"
    },
    "sheet": {
      "description": "The sheet, or a PDF's first page's.",
      "type": "string"
    },
    "sketches": {
      "description": "Each sheet sketch on the sheet, in id order, as `drawing.scene` reports it.",
      "items": {
        "$ref": "#/$defs/SheetSceneSketch"
      },
      "type": "array"
    },
    "svg": {
      "description": "The SVG's text when no path was given.",
      "type": [
        "string",
        "null"
      ]
    },
    "tables": {
      "description": "Each table on the sheet, as `drawing.scene` reports it: one that isn't drawn leaves the file\nwritten, and says why here.",
      "items": {
        "$ref": "#/$defs/SheetSceneTable"
      },
      "type": "array"
    },
    "views": {
      "description": "Each view on the sheet, in id order, as `drawing.scene` reports it.",
      "items": {
        "$ref": "#/$defs/SheetSceneView"
      },
      "type": "array"
    }
  },
  "required": [
    "sheet",
    "format",
    "bytes",
    "report",
    "views",
    "dimensions",
    "tables",
    "sketches",
    "fills"
  ],
  "title": "ExportResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
