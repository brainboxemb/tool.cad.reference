{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "browser.move — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-browser.move.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/browser.move.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/BrowserFolder/description ` | ` "A browser folder: bodies, sketches or construction." ` | ` "A browser folder: bodies, sketches, construction, welds (the Welds folder), weld_symbols (the Annotations folder's weld symbols) or components (the placed sub-components)." ` |
| ` /$defs/BrowserFolder/enum ` | ` ["bodies", "sketches", "construction"] ` | ` ["bodies", "sketches", "construction", "welds", "weld_symbols", "components"] ` |

Native metadata comparison only; runtime compatibility is not verified.
