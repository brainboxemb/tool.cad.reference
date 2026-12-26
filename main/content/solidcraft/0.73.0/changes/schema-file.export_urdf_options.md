{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "file.export_urdf_options — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-file.export_urdf_options.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export_urdf_options.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/modelled_threads ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/modelled_threads `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "`file.export` with `model_threads`: how many thread features were modelled in the copy the\nfiles are written from (the same count as the other formats' replies).",
  "format": "uint",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
