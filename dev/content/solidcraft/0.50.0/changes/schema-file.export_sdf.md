{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "file.export_sdf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-file.export_sdf.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/file.export_sdf.md)

[Current command](../commands/file.export_sdf.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/chord ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/chord `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "default": null,
  "description": "Instead of `quality`: one chord tolerance for every body, in mm, from 0.001 to 1000 (the\nfarthest a facet may stand off a curved face; coarser gives fewer triangles). Refused with\n`quality`. Default: none, `quality` decides.",
  "maximum": 1000.0,
  "minimum": 0.001,
  "type": [
    "number",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
