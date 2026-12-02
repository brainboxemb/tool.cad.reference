{
  "referenceBackend": "mitcad",
  "referenceCategory": "tools",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "model_insert_board",
  "type": "reference",
  "url": "/mitcad/0.79.0/tools/model_insert_board.html"
}

Tools · headless MCP

[Native JSON](../../../../mitcad/0.79.0/tools/model_insert_board.json)

Insert a printed circuit board from its .kicad\_pcb file into the document, linked: the board's outline extruded by its thickness with the holes chosen, and each footprint of its parts list a read-only component where the file places it (on the bottom turned over), made of its 3D model's STEP file when that is in an allowed folder, else a box of its courtyard (the answer's messages say which and why). Its reference, value and part number are the component's properties (sets Board and Identity). One undo step. update\_link reads the file again keeping the placement and the options; set\_board\_options (model\_command) changes the options. model\_reference \{"section": "Circuit boards from .kicad\_pcb files"\}. Answer: document, path and result (component, occurrence, name, bodies, components with name, component and occurrence, boxes, holes, options, messages).

## MCP inputSchema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document ` | ` string ` | Yes | Explicit document handle returned by document\_create or document\_open | minLength: ` 1 `; maxLength: ` 256 ` |
| ` path ` | ` string ` | Yes | The board's .kicad\_pcb file within the configured workspace | minLength: ` 1 `; maxLength: ` 4096 ` |
| ` copper ` | ` boolean ` | No | The outer copper (pads, tracks, vias, zone fills) as thin bodies on the board's faces | default: ` false ` |
| ` holes ` | ` string ` | No | Which holes are drilled: all (pads and vias), mounting (holes without copper and those of mounting hole footprints) or none | default: ` "all" `; enum: ` ["all", "mounting", "none"] ` |
| ` name ` | ` string ` | No | The board component's name; the file's name by default | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` silkscreen ` | ` boolean ` | No | The silkscreen's drawn items as thin bodies (its texts are left out) | default: ` false ` |


### Exact MCP inputSchema

```json
{
  "additionalProperties": false,
  "properties": {
    "copper": {
      "default": false,
      "description": "The outer copper (pads, tracks, vias, zone fills) as thin bodies on the board's faces",
      "type": "boolean"
    },
    "document": {
      "description": "Explicit document handle returned by document_create or document_open",
      "maxLength": 256,
      "minLength": 1,
      "type": "string"
    },
    "holes": {
      "default": "all",
      "description": "Which holes are drilled: all (pads and vias), mounting (holes without copper and those of mounting hole footprints) or none",
      "enum": [
        "all",
        "mounting",
        "none"
      ],
      "type": "string"
    },
    "name": {
      "description": "The board component's name; the file's name by default",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    },
    "path": {
      "description": "The board's .kicad_pcb file within the configured workspace",
      "maxLength": 4096,
      "minLength": 1,
      "type": "string"
    },
    "silkscreen": {
      "default": false,
      "description": "The silkscreen's drawn items as thin bodies (its texts are left out)",
      "type": "boolean"
    }
  },
  "required": [
    "document",
    "path"
  ],
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.
