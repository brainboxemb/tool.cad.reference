{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "component.relink — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-component.relink.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/component.relink.md)

[Current command](../commands/component.relink.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/parameters ` | **Not present** | `` {"additionalProperties": true, "description": "Values to build the design with, as `component.insert_design` takes them. Omitted keeps\nthe link's for the same source file; null clears them.", "type": ["object", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
