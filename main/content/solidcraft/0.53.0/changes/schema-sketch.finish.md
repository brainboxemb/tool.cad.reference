{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.finish — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-sketch.finish.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/sketch.finish.md)

[Current command](../commands/sketch.finish.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/FailingFeature ` | See value pair 1 | See value pair 1 |
| ` /$defs/FinishResult/properties/failing ` | **Not present** | ` {"description": "Features that worked when the sketch was opened and fail after finishing the edit.", "items": {"$ref": "#/$defs/FailingFeature"}, "type": "array"} ` |

#### Value pair 1: ` /$defs/FailingFeature `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "A feature that worked before a change and now fails to build.",
  "properties": {
    "error": {
      "description": "Why it fails.",
      "type": "string"
    },
    "feature": {
      "description": "The feature's name.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "feature",
    "error"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
