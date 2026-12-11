{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.sheet.delete",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.sheet.delete.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.sheet.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.sheet.delete.json)

## Input JSON Schema

Delete a sheet; a drawing keeps at least one. A sheet with anything on it is refused, naming what, unless \`contents\` is \`delete\`. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sheet ` | ` string ` | Yes | The sheet, by id or name. |  |
| ` contents ` | ` string ` | No | \`delete\`: the views on it and their dimensions go with it, in the same undo step. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete a sheet; a drawing keeps at least one. A sheet with anything on it is refused, naming\nwhat, unless `contents` is `delete`. One undo step.",
  "properties": {
    "contents": {
      "description": "`delete`: the views on it and their dimensions go with it, in the same undo step.",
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
  "title": "SheetDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the sheet commands return: the drawing's sheets in order, the new sheet's id from \`drawing.sheet.add\`, and the views a change of paper leaves outside from \`drawing.sheet.set\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sheets ` | ` array ` of ([` SheetName `](#output-json-schema-type-sheetname)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` lost ` | ` array ` of (` string `) | No | After a new title block from \`drawing.sheet.set\`, the cells whose typed text it drops: it has no text cell of that name. |  |
| ` outside ` | ` array ` of ([` OutsideResult `](#output-json-schema-type-outsideresult)) | No | After a change of paper or title block, the sheet's views whose boundary leaves its drawing space or lies over its title block. None is moved: what goes where stays the drawing's author's choice. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` sheet ` | ` string \| null ` | No |  |  |


### Structure: ` lost `

- ` Array item ` — ` string `

### Structure: ` outside `

- ` Array item ` — [` OutsideResult `](#output-json-schema-type-outsideresult)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sheets `

- ` Array item ` — [` SheetName `](#output-json-schema-type-sheetname)

### Referenced types

#### Output JSON Schema type BoxResult

` object `

A box on the sheet, in paper millimetres.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OutsideResult

` object `

A view whose boundary leaves its sheet's drawing space, and where it sits.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` boundary_mm ` | [` BoxResult `](#output-json-schema-type-boxresult) | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` unmeasured ` | ` string \| null ` | No | With nothing to measure, why its boundary is the placeholder's, as \`extents.provenance\` names it in \`drawing.view.inspect\`. |  |


#### Output JSON Schema type SheetName

` object `

One of the drawing's sheets.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BoxResult": {
      "description": "A box on the sheet, in paper millimetres.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "min": {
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
        "min",
        "max"
      ],
      "type": "object"
    },
    "OutsideResult": {
      "description": "A view whose boundary leaves its sheet's drawing space, and where it sits.",
      "properties": {
        "boundary_mm": {
          "$ref": "#/$defs/BoxResult"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "unmeasured": {
          "description": "With nothing to measure, why its boundary is the placeholder's, as `extents.provenance`\nnames it in `drawing.view.inspect`.",
          "type": [
            "string",
            "null"
          ]
        },
        "view": {
          "type": "string"
        }
      },
      "required": [
        "view",
        "boundary_mm"
      ],
      "type": "object"
    },
    "SheetName": {
      "description": "One of the drawing's sheets.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "name": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the sheet commands return: the drawing's sheets in order, the new sheet's id from\n`drawing.sheet.add`, and the views a change of paper leaves outside from `drawing.sheet.set`.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "lost": {
      "description": "After a new title block from `drawing.sheet.set`, the cells whose typed text it drops: it has\nno text cell of that name.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "outside": {
      "description": "After a change of paper or title block, the sheet's views whose boundary leaves its drawing\nspace or lies over its title block. None is moved: what goes where stays the drawing's\nauthor's choice.",
      "items": {
        "$ref": "#/$defs/OutsideResult"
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
    "sheet": {
      "type": [
        "string",
        "null"
      ]
    },
    "sheets": {
      "items": {
        "$ref": "#/$defs/SheetName"
      },
      "type": "array"
    }
  },
  "required": [
    "sheets"
  ],
  "title": "SheetsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sheet: id or name (a drawing keeps at least one); contents?: delete, to delete the views on it, their dimensions, notes, centre marks, centre lines and balloons, and the images and sheet sketches and fills on it, with it (without it a sheet with anything on it is refused, naming what) → the drawing's sheets. One undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "delete",
  "id": "drawing.sheet.delete",
  "label": "Delete Sheet",
  "panel": "",
  "params": "sheet: id or name (a drawing keeps at least one); contents?: delete, to delete the views on it, their dimensions, notes, centre marks, centre lines and balloons, and the images and sheet sketches and fills on it, with it (without it a sheet with anything on it is refused, naming what) → the drawing's sheets. One undo step.",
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
| [0.61.0](../../0.61.0/commands/drawing.sheet.delete.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.sheet.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.sheet.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.sheet.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.sheet.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.sheet.delete.md) | metadata changed | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.sheet.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.sheet.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.sheet.delete.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
