{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "component.update_links — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-component.update_links.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.update_links.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/keep_units ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/keep_units `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "A STEP part saved by a version that read an inch as 1 mm where the file writes it as a\ncomplex instance (up to 0.73.0) keeps the size it was saved with, also where its file\nchanged. Default `false`: it gets its real size, with a warning.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
