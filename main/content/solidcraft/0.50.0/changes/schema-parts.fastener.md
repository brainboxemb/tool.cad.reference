{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "parts.fastener — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-parts.fastener.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/parts.fastener.md)

[Current command](../commands/parts.fastener.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/thread ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/thread `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "default": null,
  "description": "For a part with a metric thread: `cosmetic` (default: recorded on the face, the body\nunchanged) or `modeled` (cut into the body over the standard's thread length from the tip,\nthe start chamfered; slower, and refused past 80 turns).",
  "type": [
    "string",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/thread ` | **Not present** | `` {"description": "How its thread was made (`cosmetic` or `modeled`), for a part with a metric thread.", "type": ["string", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
