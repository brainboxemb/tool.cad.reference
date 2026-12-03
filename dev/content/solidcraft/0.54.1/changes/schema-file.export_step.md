{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "file.export_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-file.export_step.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/file.export_step.md)

[Current command](../commands/file.export_step.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/face_names ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/face_names `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "additionalProperties": {
    "additionalProperties": {
      "type": "string"
    },
    "type": "object"
  },
  "default": {},
  "description": "Per-export names by placed body and persistent face reference. Each name can appear on several faces.",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
