{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "sketch.dimension — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-sketch.dimension.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/sketch.dimension.md)

[Current command](../commands/sketch.dimension.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/orientation/description ` | `` "With type auto or distance: `horizontal` or `vertical` measures along that axis, as\ntype does. Any other text is ignored." `` | `` "With type auto or distance: `aligned`, `horizontal` or `vertical` measures along that\norientation regardless of `text_at`. Any other text is ignored." `` |
| ` /properties/type/description ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/type/description `

**0.56.0**

```json
"What to measure, in any case: auto (the default: from the entities and where `text_at`\nis), distance, horizontal (or distance_x), vertical (or distance_y), length, radius,\ndiameter, major or minor (an ellipse's half-axis), angle, sweep (an arc's angle),\narc_length (arclength), overall_length (a slot's overall length), offset. Other text is no\nknown type: the entities' default measure (a length or a radius), with no choice by\n`text_at`."
```

**0.57.0**

```json
"What to measure, in any case: auto (the default: from the entities and where `text_at`\nis), distance (or aligned), horizontal (or distance_x), vertical (or distance_y), length,\nradius, diameter, major or minor (an ellipse's half-axis), angle, sweep (an arc's angle),\narc_length (arclength), overall_length (a slot's overall length), offset. Other text is no\nknown type: the entities' default measure (a length or a radius), with no choice by\n`text_at`."
```

Native metadata comparison only; runtime compatibility is not verified.
