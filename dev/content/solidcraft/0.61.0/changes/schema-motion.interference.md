{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "motion.interference — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-motion.interference.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/motion.interference.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/occurrences/description ` | `` "The parts checked against each other (two or more, or one with `against`). Default:\nevery occurrence." `` | `` "The parts checked against each other (two or more, or one with `against`). A body whose\nshape follows the joints (a cable's, `route.body`) is rebuilt at every sample. Default:\nevery occurrence." `` |

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/UnbuiltCable ` | See value pair 1 | See value pair 1 |
| ` /properties/clear/description ` | `` "Every sample was checked and no two parts collide. Never true when `truncated`." `` | `` "Every sample was checked and no two parts collide. Never true when `truncated`, or\nwhen a cable could not be built at a sample (`unbuilt`)." `` |
| ` /properties/samples/description ` | ` "How many samples were checked." ` | `` "How many samples were checked: a sample where a cable could not be built (`unbuilt`)\nis not." `` |
| ` /properties/unbuilt ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /$defs/UnbuiltCable `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "A Cable feature that could not be built at some of a study's samples.",
  "properties": {
    "cable": {
      "description": "The feature's name.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "first_step": {
      "description": "The first step where it could not be built.",
      "format": "double",
      "type": "number"
    },
    "reason": {
      "description": "Why, at the first of them.",
      "type": "string"
    },
    "steps": {
      "description": "The ranges of steps where it could not be built, `[from, to]`.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    }
  },
  "required": [
    "cable",
    "first_step",
    "steps",
    "reason"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /properties/unbuilt `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "The Cable features (`route.body`) that could not be built at some samples, where the\nparts put their anchors: their cable was not checked there. Absent when none.",
  "items": {
    "$ref": "#/$defs/UnbuiltCable"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
