{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "motion.export_animation — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-motion.export_animation.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/motion.export_animation.md)

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/unmoved ` | **Not present** | `` {"description": "The driven joints that can move nothing, each with why, as `motion.play` names them: the\nframes show them standing still.", "items": {"$ref": "#/$defs/UnmovedJoint"}, "type": "array"} `` |

#### Value pair 1: ` /$defs `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "UnmovedJoint": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
