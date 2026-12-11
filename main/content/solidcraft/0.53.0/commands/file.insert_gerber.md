{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.53.0",
  "title": "file.insert_gerber",
  "type": "reference",
  "url": "/solidcraft/0.53.0/commands/file.insert_gerber.html"
}

[Registry JSON](../../../../solidcraft/0.53.0/commands/file.insert_gerber.json) · [Exact engine.describe JSON](../../../../solidcraft/0.53.0/describe/file.insert_gerber.json)

## Input JSON Schema

Insert a printed circuit board from its fabrication files into a new component named after the board, in the active component: the board outline layer (Gerber, RS-274X) and any drill files (Excellon) become a sketch \`Outline\` on XY with the outline and every drilled hole and routed slot, and one extrude of the board by its thickness as the body \`Board\`. Closed loops inside the outline are cut-outs. A hole or slot that is not wholly inside the board is skipped with a warning; holes may overlap. The component's properties say which file was which layer (\`pcb.outline\`, \`pcb.drills\`, \`pcb.\<layer\>\`) and the thickness (\`pcb.thickness\`). Copper, solder-mask and silkscreen layers (Gerber files) are optional. Each is read exactly into hidden sketches in the component (\`Top copper\`, \`Bottom mask\`...: the area the layer covers, top layers on the top face, bottom ones on the bottom face, as seen from above), kept for later work such as machining. The board is also given each side's printed look, as an image on the face (\`Top print\`, \`Bottom print\`): solder mask, copper under it, bare copper in the chosen finish and the print. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drills ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Excellon drill files, by path: one or a list of up to 16 (plated and non-plated holes often come in separate files). Default: none. |  |
| ` drills_text ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Excellon drill files' text, instead of or as well as \`drills\`: one or a list of up to 16. |  |
| ` finish ` | ` enum ` | No | How copper the solder mask leaves bare looks: \`hasl\` (tin, silver-grey; the default) or \`enig\` (gold). | default: ` null `; enum: ` ["hasl", "enig", null] ` |
| ` layers ` | [` Layers `](#input-json-schema-type-layers) \| ` null ` | No | Copper, solder-mask and silkscreen Gerber files, by path. Default: none. |  |
| ` layers_text ` | [` Layers `](#input-json-schema-type-layers) \| ` null ` | No | The same layers' Gerber text, instead of files; a layer is given once, here or in \`layers\`. |  |
| ` name ` | ` string \| null ` | No | The new component's name. Default: the outline file's name without its extension, or \`Board\` for \`outline\_text\`. | default: ` null ` |
| ` origin ` | ` enum ` | No | Where the board goes: \`file\` (the default) keeps the coordinates the files give; \`corner\` moves the board so the lower-left corner of the box around its outline is at the origin. | default: ` null `; enum: ` ["file", "corner", null] ` |
| ` outline ` | ` string \| null ` | No | The board outline layer, a Gerber file: its path. Give this or \`outline\_text\`. | default: ` null ` |
| ` outline_text ` | ` string \| null ` | No | The board outline layer's Gerber text, instead of a file. Give this or \`outline\`. | default: ` null ` |
| ` set ` | ` string \| null ` | No | A board's files as one: a zip, a folder, or any file in the board's folder. Each file's layer is found from what it says (Gerber X2 attributes, an Excellon header), the job file (\`.gbrjob\`, which also gives the thickness and finish when they aren't given) and its name. With a set, \`outline\`, \`drills\` and \`layers\` name files in it, to use instead of those found. | default: ` null ` |
| ` thickness ` | ` number \| null ` | No | The board's thickness, in mm: more than 0, at most 20. Default: 1.6. | default: ` null `; maximum: ` 20 `; exclusiveMinimum: ` 0 ` |


### Structure: ` drills `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` drills_text `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` layers `

- ` anyOf 1 ` — [` Layers `](#input-json-schema-type-layers)
- ` anyOf 2 ` — ` null `

### Structure: ` layers_text `

- ` anyOf 1 ` — [` Layers `](#input-json-schema-type-layers)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Layers

` object `

A board's image layers, each optional: a Gerber file's path (or text, in \`layers\_text\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bottom_copper ` | ` string \| null ` | No | The bottom copper layer. | default: ` null ` |
| ` bottom_mask ` | ` string \| null ` | No | The bottom solder-mask layer. | default: ` null ` |
| ` bottom_silk ` | ` string \| null ` | No | The bottom silkscreen layer. | default: ` null ` |
| ` top_copper ` | ` string \| null ` | No | The top copper layer. | default: ` null ` |
| ` top_mask ` | ` string \| null ` | No | The top solder-mask layer (what it draws is where the mask is left open). | default: ` null ` |
| ` top_silk ` | ` string \| null ` | No | The top silkscreen (legend) layer. | default: ` null ` |


#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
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
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.insert\_gerber\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body the extrude made: one per separate board in the outline, usually just one. |  |
| ` body ` | ` string ` | Yes | The board body's name. |  |
| ` component ` | ` integer ` | Yes | The new component's id: the board's sketch, extrude and body are in it. | minimum: ` 0 `; format: ` "uint64" ` |
| ` component_name ` | ` string ` | Yes | The new component's name: the board's name. |  |
| ` feature ` | ` integer ` | Yes | The extrude's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` holes ` | ` integer ` | Yes | How many drilled holes the board has (vias not counted). | minimum: ` 0 `; format: ` "uint" ` |
| ` offset ` | ` array ` of (` number `) | Yes | What was added to the files' coordinates to place the board, \[x, y\] in mm: \[0, 0\] with \`origin: file\`. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` sketch ` | ` integer ` | Yes | The new sketch's id (\`Outline\`): the outline, holes and slots. | minimum: ` 0 `; format: ` "uint64" ` |
| ` skipped ` | ` integer ` | Yes | How many holes and slots were left out (outside the board, across its edge, or repeated). | minimum: ` 0 `; format: ` "uint" ` |
| ` slots ` | ` integer ` | Yes | How many routed slots the board has. | minimum: ` 0 `; format: ` "uint" ` |
| ` thickness ` | ` number ` | Yes | The board's thickness, in mm. | format: ` "double" ` |
| ` vias ` | ` integer ` | Yes | How many vias (holes the drill file marks as vias, or unmarked plated ones of 0.5 mm or less). They are still holes to drill, each at its size, in the hidden sketch \`Vias\`; the body only shows them on its look, not cut, so it stays quick to build. | default: ` 0 `; minimum: ` 0 `; format: ` "uint" ` |
| ` warnings ` | ` array ` of (` string `) | Yes | What the readers and the import noticed, worded for a person (things skipped or guessed). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` layer_sketches ` | ` array ` of (` integer `) | No | The layers' hidden sketches, by id, in the order the layers were given (a large layer fills more than one). |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` prints ` | ` array ` of (` string `) | No | The images laid on the board for its look (\`Top print\`, \`Bottom print\`). |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` layer_sketches `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` offset `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` prints `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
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
  "title": "BoardImportResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
set?: a board's files as one: a zip, a folder, or any file in the board's folder; each file's layer is found from what it says (Gerber X2, Excellon), the job file (.gbrjob, which also gives thickness and finish) and its name, and outline, drills and layers then name files in the set to use instead; outline: path of the board outline Gerber (RS-274X) layer | outline_text: its text; drills?: path or [paths] of Excellon drill files (up to 16) and/or drills_text?: text or [texts]; thickness?: mm (default 1.6, more than 0, at most 20); name?: the new component's (default: the outline file's name without its extension, or Board); origin?: file (default: keep the files' coordinates) | corner (the lower-left corner of the box around the outline at the origin); layers?: {top_copper?, bottom_copper?, top_mask?, bottom_mask?, top_silk?, bottom_silk?: path of that Gerber layer} and/or layers_text?: the same keys with the layers' text; finish?: hasl (default) | enig, how bare copper looks → {component, component_name, sketch, feature, body, bodies, holes, slots, skipped, thickness, offset: [x, y] added to the files' coordinates, layer_sketches?: ids, prints?: names, warnings}: a new component in the active one, named after the board, holding a sketch Outline on XY with the outline (closed loops inside it are cut-outs) and every hole and slot wholly inside the board, and one extrude of the board by its thickness as the body Board; its properties pcb.outline, pcb.drills and pcb.thickness name the files and the thickness; a hole or slot outside the board or across its edge is skipped with a warning; gaps in the outline up to 0.05 mm are closed with a line and a warning, a wider gap is refused, naming it; each layer given is kept exactly as hidden sketches in the component (Top copper, Bottom mask...) and the board gets each side's printed look (solder mask, copper, finish, silkscreen) as an image on its face, Top print and Bottom print; component properties pcb.<layer> name the layer files. A sketch being edited is finished first. One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "file.insert_gerber",
  "label": "Insert PCB (Gerber)",
  "panel": "INSERT",
  "params": "set?: a board's files as one: a zip, a folder, or any file in the board's folder; each file's layer is found from what it says (Gerber X2, Excellon), the job file (.gbrjob, which also gives thickness and finish) and its name, and outline, drills and layers then name files in the set to use instead; outline: path of the board outline Gerber (RS-274X) layer | outline_text: its text; drills?: path or [paths] of Excellon drill files (up to 16) and/or drills_text?: text or [texts]; thickness?: mm (default 1.6, more than 0, at most 20); name?: the new component's (default: the outline file's name without its extension, or Board); origin?: file (default: keep the files' coordinates) | corner (the lower-left corner of the box around the outline at the origin); layers?: {top_copper?, bottom_copper?, top_mask?, bottom_mask?, top_silk?, bottom_silk?: path of that Gerber layer} and/or layers_text?: the same keys with the layers' text; finish?: hasl (default) | enig, how bare copper looks → {component, component_name, sketch, feature, body, bodies, holes, slots, skipped, thickness, offset: [x, y] added to the files' coordinates, layer_sketches?: ids, prints?: names, warnings}: a new component in the active one, named after the board, holding a sketch Outline on XY with the outline (closed loops inside it are cut-outs) and every hole and slot wholly inside the board, and one extrude of the board by its thickness as the body Board; its properties pcb.outline, pcb.drills and pcb.thickness name the files and the thickness; a hole or slot outside the board or across its edge is skipped with a warning; gaps in the outline up to 0.05 mm are closed with a line and a warning, a wider gap is refused, naming it; each layer given is kept exactly as hidden sketches in the component (Top copper, Bottom mask...) and the board gets each side's printed look (solder mask, copper, finish, silkscreen) as an image on its face, Top print and Bottom print; component properties pcb.<layer> name the layer files. A sketch being edited is finished first. One undo step",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/file.insert_gerber.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/file.insert_gerber.md) | metadata changed | input: modified, output: modified |
| [0.56.0](../../0.56.0/commands/file.insert_gerber.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/file.insert_gerber.md) | unchanged | unchanged |
| 0.53.0 (current) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.insert_gerber.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.insert_gerber.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.insert_gerber.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.insert_gerber.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/file.insert_gerber.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
