{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sketch.delete.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/sketch.delete.md)

[Current command](../commands/sketch.delete.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/preserve_projection_link ` | **Not present** | ` {"default": false, "description": "Keep identifiable surviving projection edges linked. Default: false, break the remaining link.", "type": "boolean"} ` |

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/BrokenLink ` | See value pair 1 | See value pair 1 |
| ` /properties/broken_links ` | **Not present** | ` {"description": "Projections part of which was deleted and whose deleted members could not be recorded:\nwhat remained of each is normal geometry now.", "items": {"$ref": "#/$defs/BrokenLink"}, "type": "array"} ` |

#### Value pair 1: ` /$defs/BrokenLink `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "description": "A projection `sketch.delete` broke off.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "link": {
      "description": "The projection's id.",
      "type": "string"
    },
    "why": {
      "description": "Why its deleted members could not be recorded.",
      "type": "string"
    }
  },
  "required": [
    "link",
    "why"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
