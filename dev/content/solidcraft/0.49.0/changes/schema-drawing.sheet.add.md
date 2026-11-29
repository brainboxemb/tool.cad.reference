{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "drawing.sheet.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-drawing.sheet.add.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/drawing.sheet.add.md)

[Current command](../commands/drawing.sheet.add.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/title_block/description ` | See value pair 1 | See value pair 1 |
| ` /properties/title_block_overrides/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /properties/title_block/description `

**0.48.1**

```json
"Its title block: a definition (`size_mm`, `outline_line_mm`, `cell_line_mm`, `cells`) that\nsits on the drawing border's lower-right corner and must fit inside it, `\"built-in\"` for the\nbuilt-in block, or `null` for none."
```

**0.49.0**

```json
"Its title block: a definition (`size_mm`, `outline_line_mm`, `cell_line_mm`, `cells`) that\nsits on the drawing border's lower-right corner and must fit inside it, `\"built-in\"` for the\nbuilt-in block, `\"compact\"` for its 49 mm form without the ISO 7200 row, or `null` for none."
```

#### Value pair 2: ` /properties/title_block_overrides/description `

**0.48.1**

```json
"Text shown in place of its title block cells' values, by cell name (each a text cell of\nits block): `{cell: text}`, merged into the ones it has; `null` for a cell drops its\noverride, `null` for all of them drops them all. The values are still worked out, and\n`drawing.inspect` shows them beside."
```

**0.49.0**

```json
"Text shown in place of its title block cells' values, by cell name (each a text cell of\nits block; the built-in block's are `title`, `identification_number`, `created_by`,\n`approved_by`, `date_of_issue`, `sheet`, `material`, `finish`, `mass`, `legal_owner`,\n`general_tolerances`, and ISO 7200's `scale`, `document_type`, `document_status`,\n`language`, `revision` and `department`): `{cell: text}`, merged into the ones it has; `null` for a cell drops its\noverride, `null` for all of them drops them all. The values are still worked out, and\n`drawing.inspect` shows them beside."
```

Native metadata comparison only; runtime compatibility is not verified.
