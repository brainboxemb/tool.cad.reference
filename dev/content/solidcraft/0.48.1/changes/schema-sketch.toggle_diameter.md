{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.toggle_diameter — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.toggle_diameter.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.toggle_diameter.md)

[Current command](../commands/sketch.toggle_diameter.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /description ` | ` "Switch a circle's or an arc's dimension between its radius and its diameter." ` | ` "Switch a circle's or an arc's dimension between its radius and its diameter, or a distance from\na construction line, centreline or axis between the distance and the diameter (twice it)." ` |
| ` /properties/constraint/description ` | ` "The radius or diameter dimension's constraint id." ` | ` "The radius, diameter or distance dimension's constraint id." ` |

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
