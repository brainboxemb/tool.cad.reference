{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.sheet.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.sheet.add.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.sheet.add.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/title_block/description ` | See value pair 1 | See value pair 1 |
| ` /properties/title_block_overrides/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /properties/title_block/description `

**0.74.0**

```json
"Its title block: a definition (`size_mm`, `outline_line_mm`, `cell_line_mm`, `cells`) that\nsits on the drawing border's lower-right corner and must fit inside it, `\"built-in\"` for the\nbuilt-in block, `\"compact\"` for its 49 mm form without the ISO 7200 row, or `null` for none."
```

**0.75.0**

```json
"Its title block: a definition (`size_mm`, `outline_line_mm`, `cell_line_mm`, `cells`) that\nsits on the drawing border's lower-right corner and must fit inside it, `\"built-in\"` for the\nbuilt-in block (170 x 45 mm), `\"iso-7200\"` for the 180 x 61 mm one with every ISO 7200 cell,\n`\"compact\"` for its lower 49 mm alone, or `null` for none."
```

#### Value pair 2: ` /properties/title_block_overrides/description `

**0.74.0**

```json
"Text shown in place of its title block cells' values, by cell name (each a text cell of\nits block; the built-in block's are `title`, `identification_number`, `created_by`,\n`approved_by`, `date_of_issue`, `sheet`, `material`, `finish`, `mass`, `legal_owner`,\n`general_tolerances`, and ISO 7200's `scale`, `document_type`, `document_status`,\n`language`, `revision`, `units` and `department`): `{cell: text}`, merged into the ones it has; `null` for a cell drops its\noverride, `null` for all of them drops them all. The values are still worked out, and\n`drawing.inspect` shows them beside."
```

**0.75.0**

```json
"Text shown in place of its title block cells' values, by cell name (each a text cell of\nits block; the built-in block's are `title`, `reference`, `created_by`, `approved_by`,\n`document_type`, `date_of_issue`, `language`, `sheet`, `material`, `finish`, `mass`, `scale`,\n`units`, `legal_owner` and `general_tolerances`; the ISO 7200 block has no `reference`, and has\n`identification_number`, `document_status`, `revision` and `department`):\n`{cell: text}`, merged into the ones it has, a text also as the `{\"message\": id}` `drawing.inspect` gives for a built-in template's\nwords; `null` for a cell drops its override, `null` for all of them drops them all. The values\nare still worked out, and `drawing.inspect` shows them beside."
```

Native metadata comparison only; runtime compatibility is not verified.
