{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "face.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-face.delete.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/face.delete.md)

[Current command](../commands/face.delete.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/grow ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/grow `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "default": null,
  "description": "True: where the faces around cannot close the gap the picked faces leave, the faces a\nlarger pick needs go too (a blind hole's floor with its wall). False: such a pick is\nrefused. Default: true.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/note ` | **Not present** | ` {"description": "An informational message when a hole's start moved to the first face.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
