{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "sketch.pattern.rectangular — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-sketch.pattern.rectangular.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.pattern.rectangular.md)

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/LostWithCopy ` | See value pair 1 | See value pair 1 |
| ` /properties/lost_with_copies ` | **Not present** | ` {"description": "The constraints and dimensions that were on copies the edited pattern no longer makes: they\nwent with those copies. Left out when there is none.", "items": {"$ref": "#/$defs/LostWithCopy"}, "type": "array"} ` |

#### Value pair 1: ` /$defs/LostWithCopy `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "description": "A constraint or dimension that went with a sketch pattern's copy.",
  "properties": {
    "constraint": {
      "description": "Its id.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "sketch": {
      "description": "The name of the sketch it was in; left out for the sketch being edited.",
      "type": [
        "string",
        "null"
      ]
    },
    "type": {
      "description": "What it was, such as `Coincident` or `LinearDimension`.",
      "type": "string"
    }
  },
  "required": [
    "constraint",
    "type"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
