{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.sheet.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-drawing.sheet.set.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.sheet.set.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/size/description ` | `` "Its paper: `{\"standard\": \"a3\"}` (ISO A0 to A4, B and C sizes, US letter and the like) or\n`{\"custom\": {\"sides_mm\": [w, h]}}`, each side above 0 and at most 5000 mm. Its border\nmust lay out on it." `` | `` "Its paper: `{\"standard\": \"a3\"}` (A0 to A5, GOST elongated formats such as `a2x3`, or a supported US size) or\n`{\"custom\": {\"sides_mm\": [w, h]}}`, each side above 0 and at most 5000 mm. Its border\nmust lay out on it." `` |
| ` /properties/title_block_overrides/description ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/title_block_overrides/description `

**0.57.0**

```json
"Text shown in place of its title block cells' values, by cell name (each a text cell of\nits block; the built-in block's are `title`, `identification_number`, `created_by`,\n`approved_by`, `date_of_issue`, `sheet`, `material`, `finish`, `mass`, `legal_owner`,\n`general_tolerances`, and ISO 7200's `scale`, `document_type`, `document_status`,\n`language`, `revision` and `department`): `{cell: text}`, merged into the ones it has; `null` for a cell drops its\noverride, `null` for all of them drops them all. The values are still worked out, and\n`drawing.inspect` shows them beside."
```

**0.61.0**

```json
"Text shown in place of its title block cells' values, by cell name (each a text cell of\nits block; the built-in block's are `title`, `identification_number`, `created_by`,\n`approved_by`, `date_of_issue`, `sheet`, `material`, `finish`, `mass`, `legal_owner`,\n`general_tolerances`, and ISO 7200's `scale`, `document_type`, `document_status`,\n`language`, `revision`, `units` and `department`): `{cell: text}`, merged into the ones it has; `null` for a cell drops its\noverride, `null` for all of them drops them all. The values are still worked out, and\n`drawing.inspect` shows them beside."
```

Native metadata comparison only; runtime compatibility is not verified.
