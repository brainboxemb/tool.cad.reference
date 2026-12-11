{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.sheet.set",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.sheet.set.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.sheet.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.sheet.set.json)

## Input JSON Schema

Change a sheet's settings, the rest kept: one undo step, none when nothing changes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sheet ` | ` string ` | Yes | The sheet, by id or name. |  |
| ` documents ` | ` not specified ` | No | The component it documents, \`\{"source": id, "component": id\}\` (component 0, the default, is the design itself), or \`null\` for none. |  |
| ` dpi ` | ` number ` | No | The resolution its pictures are rendered at: 25 to 2400 dots per inch. | format: ` "double" ` |
| ` excluded ` | ` object ` | No | What it leaves out, \`\{"count"?: true\|false, "print"?: true\|false\}\`: from the bill of materials' counts, from printing. A flag not given is kept. |  |
| ` line_group ` | [` LineGroup `](#input-json-schema-type-linegroup) \| ` null ` | No | The ISO 128 line group its views are drawn in, by its wide line: \`"0.25"\`, \`"0.35"\`, \`"0.5"\`, \`"0.7"\`, \`"1"\`, \`"1.4"\` or \`"2"\`; \`null\` for the drawing's. A view may choose another. |  |
| ` name ` | ` string ` | No | Its name: 1 to 256 bytes, not only spaces. Names may repeat (a sheet is then named by id). |  |
| ` orientation ` | ` string ` | No | \`landscape\` or \`portrait\`. |  |
| ` size ` | ` not specified ` | No | Its paper: \`\{"standard": "a3"\}\` (A0 to A5, GOST elongated formats such as \`a2x3\`, or a supported US size) or \`\{"custom": \{"sides\_mm": \[w, h\]\}\}\`, each side above 0 and at most 5000 mm. Its border must lay out on it. |  |
| ` title_block ` | ` not specified ` | No | Its title block: a definition (\`size\_mm\`, \`outline\_line\_mm\`, \`cell\_line\_mm\`, \`cells\`) that sits on the drawing border's lower-right corner and must fit inside it, \`"built-in"\` for the built-in block, \`"compact"\` for its 49 mm form without the ISO 7200 row, or \`null\` for none. |  |
| ` title_block_overrides ` | ` not specified ` | No | Text shown in place of its title block cells' values, by cell name (each a text cell of its block; the built-in block's are \`title\`, \`identification\_number\`, \`created\_by\`, \`approved\_by\`, \`date\_of\_issue\`, \`sheet\`, \`material\`, \`finish\`, \`mass\`, \`legal\_owner\`, \`general\_tolerances\`, and ISO 7200's \`scale\`, \`document\_type\`, \`document\_status\`, \`language\`, \`revision\`, \`units\` and \`department\`): \`\{cell: text\}\`, merged into the ones it has; \`null\` for a cell drops its override, \`null\` for all of them drops them all. The values are still worked out, and \`drawing.inspect\` shows them beside. |  |


### Structure: ` line_group `

- ` anyOf 1 ` — [` LineGroup `](#input-json-schema-type-linegroup)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type LineGroup

` string `

An ISO 128 line group, by its wide line in millimetres. enum: ` ["0.25", "0.35", "0.5", "0.7", "1", "1.4", "2"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "LineGroup": {
      "description": "An ISO 128 line group, by its wide line in millimetres.",
      "enum": [
        "0.25",
        "0.35",
        "0.5",
        "0.7",
        "1",
        "1.4",
        "2"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change a sheet's settings, the rest kept: one undo step, none when nothing changes.",
  "properties": {
    "documents": {
      "description": "The component it documents, `{\"source\": id, \"component\": id}` (component 0, the\ndefault, is the design itself), or `null` for none."
    },
    "dpi": {
      "description": "The resolution its pictures are rendered at: 25 to 2400 dots per inch.",
      "format": "double",
      "type": "number"
    },
    "excluded": {
      "additionalProperties": true,
      "description": "What it leaves out, `{\"count\"?: true|false, \"print\"?: true|false}`: from the bill of\nmaterials' counts, from printing. A flag not given is kept.",
      "type": "object"
    },
    "line_group": {
      "anyOf": [
        {
          "$ref": "#/$defs/LineGroup"
        },
        {
          "type": "null"
        }
      ],
      "description": "The ISO 128 line group its views are drawn in, by its wide line: `\"0.25\"`, `\"0.35\"`,\n`\"0.5\"`, `\"0.7\"`, `\"1\"`, `\"1.4\"` or `\"2\"`; `null` for the drawing's. A view may choose another."
    },
    "name": {
      "description": "Its name: 1 to 256 bytes, not only spaces. Names may repeat (a sheet is then named by id).",
      "type": "string"
    },
    "orientation": {
      "description": "`landscape` or `portrait`.",
      "type": "string"
    },
    "sheet": {
      "description": "The sheet, by id or name.",
      "type": "string"
    },
    "size": {
      "description": "Its paper: `{\"standard\": \"a3\"}` (A0 to A5, GOST elongated formats such as `a2x3`, or a supported US size) or\n`{\"custom\": {\"sides_mm\": [w, h]}}`, each side above 0 and at most 5000 mm. Its border\nmust lay out on it."
    },
    "title_block": {
      "description": "Its title block: a definition (`size_mm`, `outline_line_mm`, `cell_line_mm`, `cells`) that\nsits on the drawing border's lower-right corner and must fit inside it, `\"built-in\"` for the\nbuilt-in block, `\"compact\"` for its 49 mm form without the ISO 7200 row, or `null` for none."
    },
    "title_block_overrides": {
      "description": "Text shown in place of its title block cells' values, by cell name (each a text cell of\nits block; the built-in block's are `title`, `identification_number`, `created_by`,\n`approved_by`, `date_of_issue`, `sheet`, `material`, `finish`, `mass`, `legal_owner`,\n`general_tolerances`, and ISO 7200's `scale`, `document_type`, `document_status`,\n`language`, `revision`, `units` and `department`): `{cell: text}`, merged into the ones it has; `null` for a cell drops its\noverride, `null` for all of them drops them all. The values are still worked out, and\n`drawing.inspect` shows them beside."
    }
  },
  "required": [
    "sheet"
  ],
  "title": "SheetSetParams",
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
sheet: id or name; name?, size?, orientation?, title_block?: a definition, "built-in" or "compact" (the built-in block's older 49 mm form, without scale, type, status, language, revision, units and department; its general tolerances empty) or null (a new block keeps the overrides of the text cells it still has), dpi?, line_group?: the ISO 128 line group its views are drawn in (0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2), or null for the drawing's; documents?: {source: id, component: id (0 the design)} or null; excluded?: {count?, print?}; title_block_overrides?: {cell: text, shown in place of its value, or null to drop it} or null to drop them all → the drawing's sheets, and after a change of paper or title block `outside`: the sheet's views whose boundary leaves its drawing space or lies over its title block (none is moved), and after a new title block `lost`: the cells whose typed text it drops. One undo step, none when nothing changes.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "settings",
  "id": "drawing.sheet.set",
  "label": "Sheet Settings",
  "panel": "",
  "params": "sheet: id or name; name?, size?, orientation?, title_block?: a definition, \"built-in\" or \"compact\" (the built-in block's older 49 mm form, without scale, type, status, language, revision, units and department; its general tolerances empty) or null (a new block keeps the overrides of the text cells it still has), dpi?, line_group?: the ISO 128 line group its views are drawn in (0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2), or null for the drawing's; documents?: {source: id, component: id (0 the design)} or null; excluded?: {count?, print?}; title_block_overrides?: {cell: text, shown in place of its value, or null to drop it} or null to drop them all → the drawing's sheets, and after a change of paper or title block `outside`: the sheet's views whose boundary leaves its drawing space or lies over its title block (none is moved), and after a new title block `lost`: the cells whose typed text it drops. One undo step, none when nothing changes.",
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
| 0.61.0 (current) | metadata changed | input: modified |
| [0.57.0](../../0.57.0/commands/drawing.sheet.set.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.sheet.set.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.sheet.set.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.sheet.set.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.sheet.set.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.sheet.set.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.sheet.set.md) | metadata changed | input: modified |
| [0.48.1](../../0.48.1/commands/drawing.sheet.set.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.sheet.set.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
