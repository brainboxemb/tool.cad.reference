{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "file.insert_gerber — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-file.insert_gerber.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/file.insert_gerber.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "Layers": {
        "additionalProperties": false,
        "description": "A board's image layers, each optional: a Gerber file's path (or text, in `layers_text`).",
        "properties": {
          "bottom_copper": {
            "default": null,
            "description": "The bottom copper layer.",
            "type": [
              "string",
              "null"
            ]
          },
          "bottom_mask": {
            "default": null,
            "description": "The bottom solder-mask layer.",
            "type": [
              "string",
              "null"
            ]
          },
          "bottom_silk": {
            "default": null,
            "description": "The bottom silkscreen layer.",
            "type": [
              "string",
              "null"
            ]
          },
          "top_copper": {
            "default": null,
            "description": "The top copper layer.",
            "type": [
              "string",
              "null"
            ]
          },
          "top_mask": {
            "default": null,
            "description": "The top solder-mask layer (what it draws is where the mask is left open).",
            "type": [
              "string",
              "null"
            ]
          },
          "top_silk": {
            "default": null,
            "description": "The top silkscreen (legend) layer.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "type": "object"
      },
      "StringList": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 10000,
            "type": "array"
          }
        ],
        "description": "A name, or a list of names."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Insert a printed circuit board from its fabrication files into a new component named after\nthe board, in the active component: the board outline layer (Gerber, RS-274X) and any drill\nfiles (Excellon) become a sketch `Outline` on XY with the outline and every drilled hole and\nrouted slot, and one extrude of the board by its thickness as the body `Board`. Closed loops\ninside the outline are cut-outs. A hole or slot that is not wholly inside the board is skipped\nwith a warning; holes may overlap. The component's properties say which file was which layer\n(`pcb.outline`, `pcb.drills`, `pcb.<layer>`) and the thickness (`pcb.thickness`).\n\nCopper, solder-mask and silkscreen layers (Gerber files) are optional. Each is read exactly into\nhidden sketches in the component (`Top copper`, `Bottom mask`...: the area the layer covers,\ntop layers on the top face, bottom ones on the bottom face, as seen from above), kept for later\nwork such as machining. The board is also given each side's printed look, as an image on the\nface (`Top print`, `Bottom print`): solder mask, copper under it, bare copper in the chosen\nfinish and the print. One undo step.",
    "properties": {
      "drills": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "Excellon drill files, by path: one or a list of up to 16 (plated and non-plated holes\noften come in separate files). Default: none."
      },
      "drills_text": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "Excellon drill files' text, instead of or as well as `drills`: one or a list of up to 16."
      },
      "finish": {
        "default": null,
        "description": "How copper the solder mask leaves bare looks: `hasl` (tin, silver-grey; the default) or\n`enig` (gold).",
        "enum": [
          "hasl",
          "enig",
          null
        ]
      },
      "layers": {
        "anyOf": [
          {
            "$ref": "#/$defs/Layers"
          },
          {
            "type": "null"
          }
        ],
        "description": "Copper, solder-mask and silkscreen Gerber files, by path. Default: none."
      },
      "layers_text": {
        "anyOf": [
          {
            "$ref": "#/$defs/Layers"
          },
          {
            "type": "null"
          }
        ],
        "description": "The same layers' Gerber text, instead of files; a layer is given once, here or in `layers`."
      },
      "name": {
        "default": null,
        "description": "The new component's name. Default: the outline file's name without its extension, or\n`Board` for `outline_text`.",
        "type": [
          "string",
          "null"
        ]
      },
      "origin": {
        "default": null,
        "description": "Where the board goes: `file` (the default) keeps the coordinates the files give; `corner`\nmoves the board so the lower-left corner of the box around its outline is at the origin.",
        "enum": [
          "file",
          "corner",
          null
        ]
      },
      "outline": {
        "default": null,
        "description": "The board outline layer, a Gerber file: its path. Give this or `outline_text`.",
        "type": [
          "string",
          "null"
        ]
      },
      "outline_text": {
        "default": null,
        "description": "The board outline layer's Gerber text, instead of a file. Give this or `outline`.",
        "type": [
          "string",
          "null"
        ]
      },
      "set": {
        "default": null,
        "description": "A board's files as one: a zip, a folder, or any file in the board's folder. Each file's\nlayer is found from what it says (Gerber X2 attributes, an Excellon header), the job file\n(`.gbrjob`, which also gives the thickness and finish when they aren't given) and its name.\nWith a set, `outline`, `drills` and `layers` name files in it, to use instead of those found.",
        "type": [
          "string",
          "null"
        ]
      },
      "thickness": {
        "default": null,
        "description": "The board's thickness, in mm: more than 0, at most 20. Default: 1.6.",
        "exclusiveMinimum": 0,
        "maximum": 20,
        "type": [
          "number",
          "null"
        ]
      }
    },
    "title": "InsertGerberParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `file.insert_gerber` returns.",
    "properties": {
      "bodies": {
        "description": "Every body the extrude made: one per separate board in the outline, usually just one.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "body": {
        "description": "The board body's name.",
        "type": "string"
      },
      "component": {
        "description": "The new component's id: the board's sketch, extrude and body are in it.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "component_name": {
        "description": "The new component's name: the board's name.",
        "type": "string"
      },
      "feature": {
        "description": "The extrude's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "holes": {
        "description": "How many drilled holes the board has (vias not counted).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "layer_sketches": {
        "description": "The layers' hidden sketches, by id, in the order the layers were given (a large layer\nfills more than one).",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "offset": {
        "description": "What was added to the files' coordinates to place the board, [x, y] in mm: [0, 0] with\n`origin: file`.",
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
      "prints": {
        "description": "The images laid on the board for its look (`Top print`, `Bottom print`).",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "sketch": {
        "description": "The new sketch's id (`Outline`): the outline, holes and slots.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "skipped": {
        "description": "How many holes and slots were left out (outside the board, across its edge, or repeated).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "slots": {
        "description": "How many routed slots the board has.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "thickness": {
        "description": "The board's thickness, in mm.",
        "format": "double",
        "type": "number"
      },
      "vias": {
        "default": 0,
        "description": "How many vias (holes the drill file marks as vias, or unmarked plated ones of 0.5 mm or\nless). They are still holes to drill, each at its size, in the hidden sketch `Vias`; the body\nonly shows them on its look, not cut, so it stays quick to build.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "warnings": {
        "description": "What the readers and the import noticed, worded for a person (things skipped or guessed).",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "component",
      "component_name",
      "sketch",
      "feature",
      "body",
      "bodies",
      "holes",
      "vias",
      "slots",
      "skipped",
      "thickness",
      "offset",
      "warnings"
    ],
    "title": "BoardImportResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
