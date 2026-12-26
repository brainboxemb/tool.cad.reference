{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "motion.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-motion.export.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/motion.export.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/UnmovedJoint ` | See value pair 1 | See value pair 1 |
| ` /properties/unmoved ` | **Not present** | `` {"description": "The keyed joints that can move nothing (a picked face gone, a suppressed joint), as\n`motion.play` lists them: the parts they move stand still in every sample.", "items": {"$ref": "#/$defs/UnmovedJoint"}, "type": "array"} `` |
| ` /properties/warnings ` | **Not present** | ` {"description": "Rows the export could not give, and why.", "items": {"type": "string"}, "type": "array"} ` |

#### Value pair 1: ` /$defs/UnmovedJoint `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A keyed joint that can move nothing, and why.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joint": {
      "description": "The joint's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "Its name, or `null` when the joint is gone.",
      "type": [
        "string",
        "null"
      ]
    },
    "reason": {
      "type": "string"
    }
  },
  "required": [
    "joint",
    "name",
    "reason"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
