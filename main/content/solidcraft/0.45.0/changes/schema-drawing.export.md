{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.export.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.export.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "ExportColour": {
        "description": "How a sheet PNG stores its pixels.",
        "oneOf": [
          {
            "const": "grey",
            "description": "8-bit greyscale on white paper.",
            "type": "string"
          },
          {
            "const": "black_white",
            "description": "One bit a pixel, black or white, every line at least a pixel wide.",
            "type": "string"
          },
          {
            "const": "rgb",
            "description": "24-bit colour on white paper.",
            "type": "string"
          },
          {
            "const": "transparent",
            "description": "32-bit colour, the paper transparent.",
            "type": "string"
          }
        ]
      },
      "ExportFormat": {
        "description": "A sheet export's file format.",
        "enum": [
          "svg",
          "png",
          "dxf"
        ],
        "type": "string"
      },
      "ExportPaper": {
        "description": "The paper a sheet is exported on.",
        "oneOf": [
          {
            "const": "white",
            "description": "White, or in an SVG no background at all.",
            "type": "string"
          },
          {
            "const": "blueprint",
            "description": "Blue paper, `#123A76`, with `#E2EEFC` lines.",
            "type": "string"
          },
          {
            "const": "prussian_blue",
            "description": "Prussian blue paper, `#003153`, with `#E2EEFC` lines.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Write one sheet of the open drawing to a file, or return it.",
    "properties": {
      "colour": {
        "$ref": "#/$defs/ExportColour",
        "description": "PNG only: how it stores its pixels (grey when not given)."
      },
      "dpi": {
        "description": "PNG only: its resolution in dots per inch, 25 to 2400 (the sheet's own when not given).",
        "format": "double",
        "type": "number"
      },
      "format": {
        "$ref": "#/$defs/ExportFormat",
        "default": "svg",
        "description": "The file format (svg when not given). DXF is not supported yet."
      },
      "paper": {
        "$ref": "#/$defs/ExportPaper",
        "default": "white",
        "description": "The paper (white when not given), which the lines, dimensions and text suit. A blue paper's\nPNG is rgb."
      },
      "path": {
        "description": "The file to write, ending in the format's extension (the reply holds the document when\nnot given).",
        "type": "string"
      },
      "sheet": {
        "description": "The sheet, by id or name.",
        "type": "string"
      }
    },
    "required": [
      "sheet"
    ],
    "title": "ExportParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ExportFormat": {
        "description": "A sheet export's file format.",
        "enum": [
          "svg",
          "png",
          "dxf"
        ],
        "type": "string"
      },
      "ExportReport": {
        "description": "What a writer did that the scene didn't say.",
        "properties": {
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
      "data": {
        "description": "The document as base64 when no path was given and it is binary (PNG).",
        "type": [
          "string",
          "null"
        ]
      },
      "dimensions": {
        "description": "Each dimension of a view on the sheet, as `drawing.scene` reports it: one that isn't drawn\nleaves the file written, and says why here.",
        "items": {
          "$ref": "#/$defs/SheetSceneDimension"
        },
        "type": "array"
      },
      "fills": {
        "description": "Each fill and its boundary/expansion status, as drawing.scene reports it.",
        "items": {
          "$ref": "#/$defs/SheetSceneFill"
        },
        "type": "array"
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
