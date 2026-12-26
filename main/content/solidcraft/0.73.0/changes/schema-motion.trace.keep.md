{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "motion.trace.keep — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-motion.trace.keep.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/motion.trace.keep.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/UnmovedJoint ` | See value pair 1 | See value pair 1 |
| ` /properties/unmoved ` | See value pair 2 | See value pair 2 |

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

#### Value pair 2: ` /properties/unmoved `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "When the point never moves: the driven joints that can move nothing, and why, as\n`motion.play` lists them (a joint whose picked face is gone, a suppressed joint).",
  "items": {
    "$ref": "#/$defs/UnmovedJoint"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
