{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "motion.study — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-motion.study.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/motion.study.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/remove_joint_track ` | **Not present** | `` {"$ref": "#/$defs/MotionStudyJointTrack", "description": "Remove exactly one saved (joint, degree of freedom) track; cannot be combined with `keys`."} `` |

#### Value pair 1: ` /$defs `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "MotionStudyJointTrack": {
    "additionalProperties": false,
    "description": "Stable identity of a joint track, not its order or display label.",
    "properties": {
      "index": {
        "description": "Zero-based degree of freedom on that joint.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "joint": {
        "description": "Saved joint ID from motion.list.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "joint",
      "index"
    ],
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
