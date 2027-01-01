{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.sheet.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.sheet.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.sheet.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.sheet.add.json)

## Input JSON Schema

Add a sheet after another: it takes that sheet's paper, border, title block and resolution, unless told otherwise, and a name of its own; it documents nothing and leaves nothing out unless told. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` after ` | ` string ` | No | The sheet it follows, by id or name. Default: the last. |  |
| ` documents ` | ` not specified ` | No | The component it documents, \`\{"source": id, "component": id\}\` (component 0, the default, is the design itself), or \`null\` for none. |  |
| ` dpi ` | ` number ` | No | The resolution its pictures are rendered at: 25 to 2400 dots per inch. | format: ` "double" ` |
| ` excluded ` | ` object ` | No | What it leaves out, \`\{"count"?: true\|false, "print"?: true\|false\}\`: from the bill of materials' counts, from printing. A flag not given is kept. |  |
| ` line_group ` | [` LineGroup `](#input-json-schema-type-linegroup) \| ` null ` | No | The ISO 128 line group its views are drawn in, by its wide line: \`"0.25"\`, \`"0.35"\`, \`"0.5"\`, \`"0.7"\`, \`"1"\`, \`"1.4"\` or \`"2"\`; \`null\` for the drawing's. A view may choose another. |  |
| ` line_weights ` | ` not specified ` | No | Its own line weights by layer (\`visible\`, \`hidden\`, \`tangent\`, \`centre\`, \`dimension\`, \`section\_line\`, \`hatching\`, \`section\_outline\`, \`sketch\`), over the drawing's: each a width in millimetres from 0.05 to 2.11, text with \`mm\`, \`in\` or \`"\`, or \`null\` to follow the drawing's; \`null\` for all. |  |
| ` name ` | ` string ` | No | Its name: 1 to 256 bytes, not only spaces. Names may repeat (a sheet is then named by id). |  |
| ` orientation ` | ` string ` | No | \`landscape\` or \`portrait\`. |  |
| ` scale ` | [` DrawingScale `](#input-json-schema-type-drawingscale) \| ` null ` | No | The scale its views draw at, \`"paper:model"\` such as \`"1:2"\`; \`null\` for none. A view with a scale of its own keeps it. Not given: kept, or for a new sheet that of the sheet it follows. Taken away, each view that followed it keeps it as its own. |  |
| ` size ` | ` not specified ` | No | Its paper: \`\{"standard": "a3"\}\` (A0 to A5, GOST elongated formats such as \`a2x3\`, or a supported US size) or \`\{"custom": \{"sides\_mm": \[w, h\]\}\}\`, each side above 0 and at most 5000 mm. Its border must lay out on it. |  |
| ` terminator ` | [` EndStyle `](#input-json-schema-type-endstyle) \| ` null ` | No | How its dimension lines and leaders end: \`"filled\_arrow"\` (what \`null\` reads as), \`"closed\_arrow"\`, \`"open\_arrow"\`, \`"oblique"\`, \`"dot"\`, \`"open\_circle"\` or \`"none"\`. A dimension may choose another. |  |
| ` title_block ` | ` not specified ` | No | Its title block: a definition (\`size\_mm\`, \`outline\_line\_mm\`, \`cell\_line\_mm\`, \`cells\`) that sits on the drawing border's lower-right corner and must fit inside it, \`"built-in"\` for the built-in block (170 x 45 mm), \`"iso-7200"\` for the 180 x 61 mm one with every ISO 7200 cell, \`"compact"\` for its lower 49 mm alone, or \`null\` for none. |  |
| ` title_block_overrides ` | ` not specified ` | No | Text shown in place of its title block cells' values, by cell name (each a text cell of its block; the built-in block's are \`title\`, \`reference\`, \`created\_by\`, \`approved\_by\`, \`document\_type\`, \`date\_of\_issue\`, \`language\`, \`sheet\`, \`material\`, \`finish\`, \`mass\`, \`scale\`, \`units\`, \`legal\_owner\` and \`general\_tolerances\`; the ISO 7200 block has no \`reference\`, and has \`identification\_number\`, \`document\_status\`, \`revision\` and \`department\`): \`\{cell: text\}\`, merged into the ones it has, a text also as the \`\{"message": id\}\` \`drawing.inspect\` gives for a built-in template's words; \`null\` for a cell drops its override, \`null\` for all of them drops them all. The values are still worked out, and \`drawing.inspect\` shows them beside. |  |


### Structure: ` line_group `

- ` anyOf 1 ` — [` LineGroup `](#input-json-schema-type-linegroup)
- ` anyOf 2 ` — ` null `

### Structure: ` scale `

- ` anyOf 1 ` — [` DrawingScale `](#input-json-schema-type-drawingscale)
- ` anyOf 2 ` — ` null `

### Structure: ` terminator `

- ` anyOf 1 ` — [` EndStyle `](#input-json-schema-type-endstyle)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type DrawingScale

` string `

The scale as paper:model text, such as "1:2" or "5:1", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block. pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


#### Input JSON Schema type EndStyle

` string `

How dimension lines and leaders end: a filled, closed or open arrowhead, an oblique stroke, a dot, an open circle or none. enum: ` ["filled_arrow", "closed_arrow", "open_arrow", "oblique", "dot", "open_circle", "none"] `


#### Input JSON Schema type LineGroup

` string `

An ISO 128 line group, by its wide line in millimetres. enum: ` ["0.25", "0.35", "0.5", "0.7", "1", "1.4", "2"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingScale": {
      "description": "The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "EndStyle": {
      "description": "How dimension lines and leaders end: a filled, closed or open arrowhead, an oblique stroke, a dot, an open circle or none.",
      "enum": [
        "filled_arrow",
        "closed_arrow",
        "open_arrow",
        "oblique",
        "dot",
        "open_circle",
        "none"
      ],
      "type": "string"
    },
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
  "description": "Add a sheet after another: it takes that sheet's paper, border, title block and resolution,\nunless told otherwise, and a name of its own; it documents nothing and leaves nothing out unless\ntold.\nOne undo step.",
  "properties": {
    "after": {
      "description": "The sheet it follows, by id or name. Default: the last.",
      "type": "string"
    },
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
    "line_weights": {
      "description": "Its own line weights by layer (`visible`, `hidden`, `tangent`, `centre`, `dimension`,\n`section_line`, `hatching`, `section_outline`, `sketch`), over the drawing's: each a width in millimetres from\n0.05 to 2.11, text with `mm`, `in` or `\"`, or `null` to follow the drawing's; `null` for all."
    },
    "name": {
      "description": "Its name: 1 to 256 bytes, not only spaces. Names may repeat (a sheet is then named by id).",
      "type": "string"
    },
    "orientation": {
      "description": "`landscape` or `portrait`.",
      "type": "string"
    },
    "scale": {
      "anyOf": [
        {
          "$ref": "#/$defs/DrawingScale"
        },
        {
          "type": "null"
        }
      ],
      "description": "The scale its views draw at, `\"paper:model\"` such as `\"1:2\"`; `null` for none. A view with a\nscale of its own keeps it. Not given: kept, or for a new sheet that of the sheet it follows.\nTaken away, each view that followed it keeps it as its own."
    },
    "size": {
      "description": "Its paper: `{\"standard\": \"a3\"}` (A0 to A5, GOST elongated formats such as `a2x3`, or a supported US size) or\n`{\"custom\": {\"sides_mm\": [w, h]}}`, each side above 0 and at most 5000 mm. Its border\nmust lay out on it."
    },
    "terminator": {
      "anyOf": [
        {
          "$ref": "#/$defs/EndStyle"
        },
        {
          "type": "null"
        }
      ],
      "description": "How its dimension lines and leaders end: `\"filled_arrow\"` (what `null` reads as),\n`\"closed_arrow\"`, `\"open_arrow\"`, `\"oblique\"`, `\"dot\"`, `\"open_circle\"` or `\"none\"`. A dimension may\nchoose another."
    },
    "title_block": {
      "description": "Its title block: a definition (`size_mm`, `outline_line_mm`, `cell_line_mm`, `cells`) that\nsits on the drawing border's lower-right corner and must fit inside it, `\"built-in\"` for the\nbuilt-in block (170 x 45 mm), `\"iso-7200\"` for the 180 x 61 mm one with every ISO 7200 cell,\n`\"compact\"` for its lower 49 mm alone, or `null` for none."
    },
    "title_block_overrides": {
      "description": "Text shown in place of its title block cells' values, by cell name (each a text cell of\nits block; the built-in block's are `title`, `reference`, `created_by`, `approved_by`,\n`document_type`, `date_of_issue`, `language`, `sheet`, `material`, `finish`, `mass`, `scale`,\n`units`, `legal_owner` and `general_tolerances`; the ISO 7200 block has no `reference`, and has\n`identification_number`, `document_status`, `revision` and `department`):\n`{cell: text}`, merged into the ones it has, a text also as the `{\"message\": id}` `drawing.inspect` gives for a built-in template's\nwords; `null` for a cell drops its override, `null` for all of them drops them all. The values\nare still worked out, and `drawing.inspect` shows them beside."
    }
  },
  "title": "SheetAddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the sheet commands return: the drawing's sheets in order, the new sheet's id from \`drawing.sheet.add\`, and the views a change of paper or scale leaves outside from \`drawing.sheet.set\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sheets ` | ` array ` of ([` SheetName `](#output-json-schema-type-sheetname)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` lost ` | ` array ` of (` string `) | No | After a new title block from \`drawing.sheet.set\`, the cells whose typed text it drops: it has no text cell of that name. |  |
| ` outside ` | ` array ` of ([` OutsideResult `](#output-json-schema-type-outsideresult)) | No | After a change of paper, title block or scale, the sheet's views whose boundary leaves its drawing space or lies over its title block. None is moved: what goes where stays the drawing's author's choice. |  |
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
  "description": "What the sheet commands return: the drawing's sheets in order, the new sheet's id from\n`drawing.sheet.add`, and the views a change of paper or scale leaves outside from\n`drawing.sheet.set`.",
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
      "description": "After a change of paper, title block or scale, the sheet's views whose boundary leaves its\ndrawing space or lies over its title block. None is moved: what goes where stays the drawing's\nauthor's choice.",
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
after?: a sheet (id or name; default the last); name?; size?: {standard: a3} or {custom: {sides_mm: [w, h]}}; orientation?: landscape|portrait; title_block?: a definition, "built-in" or null; dpi?: 25..2400; scale?: "paper:model" its views follow, or null for none; line_group?: 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2, or null for the drawing's; line_weights?: {layer: width or null}, its own over the drawing's; terminator?: how its dimension lines and leaders end, filled_arrow, closed_arrow, open_arrow, oblique, dot, open_circle or none, or null for filled_arrow (each defaulting to the sheet it follows); documents?: {source: id, component: id (0 the design)}; excluded?: {count?, print?}; title_block_overrides?: {cell: text} (none of these unless given) → sheet: the new sheet's id, sheets. One undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.sheet.add",
  "label": "Add Sheet",
  "panel": "",
  "params": "after?: a sheet (id or name; default the last); name?; size?: {standard: a3} or {custom: {sides_mm: [w, h]}}; orientation?: landscape|portrait; title_block?: a definition, \"built-in\" or null; dpi?: 25..2400; scale?: \"paper:model\" its views follow, or null for none; line_group?: 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2, or null for the drawing's; line_weights?: {layer: width or null}, its own over the drawing's; terminator?: how its dimension lines and leaders end, filled_arrow, closed_arrow, open_arrow, oblique, dot, open_circle or none, or null for filled_arrow (each defaulting to the sheet it follows); documents?: {source: id, component: id (0 the design)}; excluded?: {count?, print?}; title_block_overrides?: {cell: text} (none of these unless given) → sheet: the new sheet's id, sheets. One undo step.",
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | input: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | input: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
