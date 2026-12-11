{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "browser.find — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-browser.find.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/browser.find.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/Found/properties/groups ` | **Not present** | ` {"description": "The browser groups it is listed inside, outermost first (omitted when in none).", "items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
