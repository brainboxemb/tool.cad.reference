{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "timeline.redefine — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-timeline.redefine.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/timeline.redefine.md)

[Current command](../commands/timeline.redefine.md)

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/left_out ` | **Not present** | `` {"description": "An Endplate Connector's picked ends that don't fit it (by their place in `faces`), and why.", "items": {"$ref": "#/$defs/LeftOut"}, "type": "array"} `` |

#### Value pair 1: ` /$defs `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "LeftOut": {
    "description": "An end the command left out, by its place in `faces`, and why.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "index": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "reason": {
        "type": "string"
      }
    },
    "required": [
      "index",
      "reason"
    ],
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
