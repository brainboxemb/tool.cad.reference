{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "file.insert_gerber — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-file.insert_gerber.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/file.insert_gerber.md)

[Current command](../commands/file.insert_gerber.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/color ` | **Not present** | `` {"default": null, "description": "A KiCad board only: the substrate's colour, `#rrggbb` or [r, g, b] with values 0-255."} `` |
| ` /properties/components ` | **Not present** | ` {"default": null, "description": "A KiCad board only (ignored for a set of fabrication files): the components' 3D models.\nDefault: true.", "type": ["boolean", "null"]} ` |
| ` /properties/copper ` | **Not present** | `` {"default": null, "description": "A KiCad board only: `none`, `overlay` (the default: flat copper just above the board) or\n`mesh` (modelled with thickness); true means mesh, false none."} `` |
| ` /properties/holes ` | **Not present** | `` {"default": null, "description": "A KiCad board only: which drilled holes come in: `mounting` (the default), `pads`, `all`\nor `none`.", "type": ["string", "null"]} `` |
| ` /properties/representation ` | **Not present** | `` {"default": null, "description": "A KiCad board only: `brep` (the default: a solid board) or `mesh`.", "type": ["string", "null"]} `` |
| ` /properties/silkscreen ` | **Not present** | ` {"default": null, "description": "A KiCad board only: the silkscreen shapes and text. Default: true.", "type": ["boolean", "null"]} ` |
| ` /properties/thickness/description ` | ` "The board's thickness, in mm: more than 0, at most 20. Default: 1.6." ` | `` "The board's thickness, in mm: more than 0. A KiCad board takes what `doc.open` takes, at\nmost 1000; a board built from its files takes at most 20. Default: 1.6, or the board's own." `` |
| ` /properties/thickness/maximum ` | ` 20 ` | ` 1000.0 ` |

#### Value pair 1: ` /description `

**0.56.0**

```json
"Insert a printed circuit board from its fabrication files into a new component named after\nthe board, in the active component: the board outline layer (Gerber, RS-274X) and any drill\nfiles (Excellon) become a sketch `Outline` on XY with the outline and every drilled hole and\nrouted slot, and one extrude of the board by its thickness as the body `Board`. Closed loops\ninside the outline are cut-outs. A hole or slot that is not wholly inside the board is skipped\nwith a warning; holes may overlap. The component's properties say which file was which layer\n(`pcb.outline`, `pcb.drills`, `pcb.<layer>`) and the thickness (`pcb.thickness`).\n\nCopper, solder-mask and silkscreen layers (Gerber files) are optional. Each is read exactly into\nhidden sketches in the component (`Top copper`, `Bottom mask`...: the area the layer covers,\ntop layers on the top face, bottom ones on the bottom face, as seen from above), kept for later\nwork such as machining. The board is also given each side's printed look, as an image on the\nface (`Top print`, `Bottom print`): solder mask, copper under it, bare copper in the chosen\nfinish and the print. One undo step."
```

**0.57.0**

```json
"Insert a printed circuit board into a new component named after the board, in the active\ncomponent: either from its fabrication files, or a KiCad board, which is read as `doc.open`\nreads it and linked to the board file (a `.kicad_pcb`, or a `.kicad_pro` standing for its\nboard).\n\nFrom a board's fabrication files: the board outline layer (Gerber, RS-274X) and any drill\nfiles (Excellon) become a sketch `Outline` on XY with the outline and every drilled hole and\nrouted slot, and one extrude of the board by its thickness as the body `Board`. Closed loops\ninside the outline are cut-outs. A hole or slot that is not wholly inside the board is skipped\nwith a warning; holes may overlap. The component's properties say which file was which layer\n(`pcb.outline`, `pcb.drills`, `pcb.<layer>`) and the thickness (`pcb.thickness`).\n\nCopper, solder-mask and silkscreen layers (Gerber files) are optional. Each is read exactly into\nhidden sketches in the component (`Top copper`, `Bottom mask`...: the area the layer covers,\ntop layers on the top face, bottom ones on the bottom face, as seen from above), kept for later\nwork such as machining. The board is also given each side's printed look, as an image on the\nface (`Top print`, `Bottom print`): solder mask, copper under it, bare copper in the chosen\nfinish and the print. One undo step."
```

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /anyOf ` | See value pair 2 | See value pair 2 |
| ` /description ` | `` "What `file.insert_gerber` returns." `` | `` "What `file.insert_gerber` returns: a board built from its fabrication files, or a KiCad board." `` |
| ` /properties ` | See value pair 4 | See value pair 4 |
| ` /required ` | ` ["component", "component_name", "sketch", "feature", "body", "bodies", "holes", "vias", "slots", "skipped", "thickness", "offset", "warnings"] ` | **Not present** |
| ` /title ` | ` "BoardImportResult" ` | ` "PcbInserted" ` |
| ` /type ` | ` "object" ` | **Not present** |

#### Value pair 1: ` /$defs `

**0.56.0**

Not present.

**0.57.0**

```json
{
  "BoardImportResult": {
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
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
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
    "type": "object"
  },
  "KicadInserted": {
    "description": "What `file.insert_gerber` returns for a KiCad board: the component the board was read into, and\nits link to the board file (as `doc.open` makes it when the board is opened as a design of its\nown).",
    "properties": {
      "board_path": {
        "description": "The `.kicad_pcb` the board was read from: the file itself, or the board a `.kicad_pro`\nstands for.",
        "type": "string"
      },
      "board_solid": {
        "description": "Whether the board's substrate is a solid of its own (a second feature), as it is by\ndefault. Only when it has one.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "bodies": {
        "description": "The bodies the import made, by name.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "component": {
        "description": "The new component's id: the board's feature and its bodies are in it.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "component_name": {
        "description": "The new component's name: the board's, or `name`.",
        "type": "string"
      },
      "created_bodies": {
        "description": "The same names as `bodies`.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "feature": {
        "description": "The board import feature's id: its copper, silkscreen and models.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "description": "The feature's name.",
        "type": "string"
      },
      "occurrence": {
        "description": "The component's occurrence in the active component; null when it has none.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "path": {
        "description": "The board file read: the path the import was given.",
        "type": "string"
      },
      "rigid_members": {
        "description": "How many occurrences its rigid group holds together. Only when `subcomponents` is given.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "subcomponents": {
        "description": "How many components were made below it. Only when there are some.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "warnings": {
        "description": "What the board reader and the import noticed, worded for a person (a model that could not\nbe read, a folder an agent may not use...).",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "path",
      "board_path",
      "component",
      "component_name",
      "feature",
      "name",
      "bodies",
      "created_bodies",
      "warnings",
      "occurrence"
    ],
    "type": "object"
  }
}
```

#### Value pair 2: ` /anyOf `

**0.56.0**

Not present.

**0.57.0**

```json
[
  {
    "$ref": "#/$defs/BoardImportResult",
    "description": "A board built from its fabrication files: its sketch, the extrude and the layers' images."
  },
  {
    "$ref": "#/$defs/KicadInserted",
    "description": "A KiCad board, read and linked to its file."
  }
]
```

#### Value pair 4: ` /properties `

**0.56.0**

```json
{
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
  "finished_sketch": {
    "description": "Name of the sketch finished before this edit started.",
    "type": "string"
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
}
```

**0.57.0**

Not present.

Native metadata comparison only; runtime compatibility is not verified.
