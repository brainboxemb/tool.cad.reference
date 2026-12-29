{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "weld.to_bodies — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-weld.to_bodies.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/weld.to_bodies.md)

## Output: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /$defs/WeldBodyMade/properties/material ` | **Not present** | ` {"description": "The design material the body is made of, which has the weld's density. Left out for a weld\nwith no density: its bodies are given no material.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
