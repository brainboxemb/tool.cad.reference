{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "joint.find_limits — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-joint.find_limits.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/joint.find_limits.md)

[Current command](../commands/joint.find_limits.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FoundLimits/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Overlap/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/PartPlace/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Stop/anyOf ` | See value pair 4 | See value pair 4 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 4: ` /$defs/Stop/anyOf `

**0.45.0**

```json
[
  {
    "description": "Two parts touch.",
    "properties": {
      "a": {
        "type": "string"
      },
      "a_part": {
        "$ref": "#/$defs/PartPlace",
        "description": "Where `a`'s touching body sits in the assembly."
      },
      "at": {
        "description": "Where they touch (world, mm).",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "b": {
        "type": "string"
      },
      "b_part": {
        "$ref": "#/$defs/PartPlace",
        "description": "Where `b`'s touching body sits in the assembly."
      }
    },
    "required": [
      "a",
      "b",
      "at",
      "a_part",
      "b_part"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/Why",
    "description": "`loop`: a closed loop can no longer close; `limit`: the limit of another of the joint's\nvalues, or of another joint through a motion link; `turn`: no contact within one turn, so the side is a turn from the other;\n`range`: no contact within the parts' reach (a distance), so the side has no limit;\n`budget`: a time or work budget ran out first, so the side is the last value checked clear."
  }
]
```

**0.48.1**

```json
[
  {
    "description": "Two parts touch.",
    "properties": {
      "a": {
        "type": "string"
      },
      "a_part": {
        "$ref": "#/$defs/PartPlace",
        "description": "Where `a`'s touching body sits in the assembly."
      },
      "at": {
        "description": "Where they touch (world, mm).",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "b": {
        "type": "string"
      },
      "b_part": {
        "$ref": "#/$defs/PartPlace",
        "description": "Where `b`'s touching body sits in the assembly."
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "a",
      "b",
      "at",
      "a_part",
      "b_part"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/Why",
    "description": "`loop`: a closed loop can no longer close; `limit`: the limit of another of the joint's\nvalues, or of another joint through a motion link; `turn`: no contact within one turn, so the side is a turn from the other;\n`range`: no contact within the parts' reach (a distance), so the side has no limit;\n`budget`: a time or work budget ran out first, so the side is the last value checked clear."
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
