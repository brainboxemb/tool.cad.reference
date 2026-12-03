{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "motion.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-motion.list.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/motion.list.md)

[Current command](../commands/motion.list.md)

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/MotionStudyInfo/properties/configs ` | **Not present** | ` {"description": "Step-keyed configuration row switches. Left out when empty.", "items": {"$ref": "#/$defs/StudyConfigKeyInfo"}, "type": "array"} ` |
| ` /$defs/MotionStudyInfo/properties/params ` | **Not present** | ` {"description": "Step-keyed parameter overrides. Left out when empty.", "items": {"$ref": "#/$defs/StudyParamKeyInfo"}, "type": "array"} ` |
| ` /$defs/MotionStudyKeyInfo/properties/curves ` | **Not present** | `` {"description": "Per-segment `step`/`t` formula expressions (`null` where easing is used). Left out when no\nsegment uses a curve formula.", "items": {"type": ["string", "null"]}, "type": "array"} `` |
| ` /$defs/MotionStudyKeyInfo/properties/easings ` | **Not present** | `` {"description": "Per-segment easing (`linear`, `ease_in`, `ease_out`, `ease_in_out`, `step`). Left out when\nevery segment is `linear`.", "items": {"enum": ["linear", "ease_in", "ease_out", "ease_in_out", "step"]}, "type": "array"} `` |
| ` /$defs/StudyConfigKeyInfo ` | See value pair 5 | See value pair 5 |
| ` /$defs/StudyParamKeyInfo ` | See value pair 6 | See value pair 6 |

#### Value pair 5: ` /$defs/StudyConfigKeyInfo `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "One step-keyed configuration switch of a motion study.",
  "properties": {
    "config": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "step": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "step",
    "config"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /$defs/StudyParamKeyInfo `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "One step-keyed parameter override of a motion study.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "step": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "value": {
      "type": "string"
    }
  },
  "required": [
    "step",
    "name",
    "value"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
