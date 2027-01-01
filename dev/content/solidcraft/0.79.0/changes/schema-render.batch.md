{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "render.batch — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-render.batch.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/render.batch.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/request/description ` | ` "Optional render.start request. Its setup is shared, with each saved shot's camera.\nWithout a request, use the first saved shot's setup (name order)." ` | ` "Optional render.start request. Its setup is shared, with each saved shot's camera.\nWithout either option, use the first saved shot's setup (name order)." ` |
| ` /properties/saved_settings ` | **Not present** | ` {"default": false, "description": "Use each shot's own saved GPU path setup on Penumbra. Cannot be combined with request.", "type": "boolean"} ` |

Native metadata comparison only; runtime compatibility is not verified.
