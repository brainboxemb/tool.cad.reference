{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.hole_stacks — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.hole_stacks.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.hole_stacks.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/Unchecked ` | See value pair 1 | See value pair 1 |
| ` /properties/unchecked ` | **Not present** | ` {"description": "Bodies looked at whose holes could not be read, with why (a mesh body has no exact faces).", "items": {"$ref": "#/$defs/Unchecked"}, "type": "array"} ` |
| ` /required ` | ` ["stacks", "lone"] ` | ` ["stacks", "lone", "unchecked"] ` |

#### Value pair 1: ` /$defs/Unchecked `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A body that could not be inspected.",
  "properties": {
    "body": {
      "description": "The body's name.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "reason": {
      "description": "Why not.",
      "type": "string"
    }
  },
  "required": [
    "body",
    "reason"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
