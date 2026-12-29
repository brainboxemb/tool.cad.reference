{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "drawing.view.section — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-drawing.view.section.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.section.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/CutOnly ` | **Not present** | ` {"description": "Where a section that shows its cut faces alone puts them: turned into its parent view at the cutting line, or at a place of its own.", "enum": ["revolved", "removed"], "type": "string"} ` |
| ` /properties/cut_only ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/cut_only `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "$ref": "#/$defs/CutOnly",
  "description": "Show only the hatched cut faces, with nothing of what lies behind them, for a line of kind\n`full` (when not given, the whole part behind the cut). `revolved` turns them into the parent\nview at the cutting line, and takes no `place`; `removed` puts them at `place`."
}
```

Native metadata comparison only; runtime compatibility is not verified.
