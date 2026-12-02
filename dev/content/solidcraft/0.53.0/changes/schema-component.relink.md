{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "component.relink — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-component.relink.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/component.relink.md)

[Current command](../commands/component.relink.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/flexible ` | **Not present** | `` {"default": null, "description": "Whether its occurrences are flexible (see `component.insert_design`). Default: each as\nit is.", "type": ["boolean", "null"]} `` |
| ` /properties/structure ` | **Not present** | `` {"default": null, "description": "Whether the link keeps the design's own components as components inside the linked one\n(see `component.insert_design`). Default: as the link is.", "type": ["boolean", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
