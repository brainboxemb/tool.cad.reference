{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "timeline.suppress — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-timeline.suppress.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/timeline.suppress.md)

[Current command](../commands/timeline.suppress.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/failing ` | **Not present** | ` {"description": "Features that worked before the change and now fail. Absent when there are none.", "items": {"$ref": "#/$defs/FailingFeature"}, "type": "array"} ` |

#### Value pair 1: ` /$defs `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "FailingFeature": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
