{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.update_references — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-sketch.update_references.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/sketch.update_references.md)

[Current command](../commands/sketch.update_references.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/reproject ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/reproject `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "default": null,
  "description": "Also read the frozen projections where their sources are now, once: a stale or partly\norphaned one gets its missing and moved edges back, its healthy curves keep their ids and\nthe constraints on them. They stay frozen afterwards. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
