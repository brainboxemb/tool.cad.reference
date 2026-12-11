{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "note.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-note.add.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/note.add.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/component ` | **Not present** | ` {"default": null, "description": "The component it belongs to (default: the plane's, else 0, the root).", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /properties/plane ` | **Not present** | ` {"default": null, "description": "The annotation plane it lies on (RFC 0025): listed under the plane, hidden with it and\nremoved with it.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
