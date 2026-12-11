{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "body.rename — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-body.rename.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/body.rename.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/name/description ` | ` "The new name, 1 to 128 characters once surrounding spaces are cut; no other body may have it." ` | ` "The new name, 1 to 128 characters once surrounding spaces are cut, without control\ncharacters; no other body may have it." ` |

Native metadata comparison only; runtime compatibility is not verified.
