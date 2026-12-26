{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "browser.order — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-browser.order.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/browser.order.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/OrderFolder/description ` | ` "A browser folder: bodies, sketches, construction or components." ` | ` "A browser folder: bodies, sketches, construction, welds, weld_symbols or components." ` |
| ` /$defs/OrderFolder/enum ` | ` ["bodies", "sketches", "construction", "components"] ` | ` ["bodies", "sketches", "construction", "welds", "weld_symbols", "components"] ` |

Native metadata comparison only; runtime compatibility is not verified.
