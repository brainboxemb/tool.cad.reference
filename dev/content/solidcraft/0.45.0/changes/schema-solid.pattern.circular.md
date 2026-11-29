{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "solid.pattern.circular — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-solid.pattern.circular.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/solid.pattern.circular.md)

[Current command](../commands/solid.pattern.circular.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/PatternAxis/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/PatternAxis/description `

**0.43.0**

```json
"An axis: X, Y or Z (any case), a construction axis's name (the plane follows it as it moves), {\"origin\"?: [x, y, z] in mm (default: the origin; fixed), \"dir\": [x, y, z] that isn't zero}, or a straight or circular edge, or a cylinder, cone or torus face, of a body ({\"edge\": [x, y, z]} or {\"face\": [x, y, z]}, a point on it, or as saved: {\"type\": \"edge\" or \"face\", \"at\", \"name\"?}), whose axis the plane follows as the model changes."
```

**0.45.0**

```json
"An axis: X, Y or Z (any case), a construction axis's name (the plane follows it as it moves), {\"origin\"?: [x, y, z] of numbers in mm or length expressions such as \"r - 2 mm\" (default: the origin; the plane follows the expressions as the parameters change), \"dir\": [x, y, z] that isn't zero}, or a straight or circular edge, or a cylinder, cone or torus face, of a body ({\"edge\": [x, y, z]} or {\"face\": [x, y, z]}, a point on it, or as saved: {\"type\": \"edge\" or \"face\", \"at\", \"name\"?}), whose axis the plane follows as the model changes."
```

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /description ` | `` "What `solid.pattern.circular` returns." `` | `` "What the patterns return: `solid.pattern.rectangular`, `solid.pattern.circular` and\n`solid.pattern.path` all finish through `features::finish_pattern`." `` |
| ` /title ` | ` "PatternCircularResult" ` | ` "PatternResult" ` |

Native metadata comparison only; runtime compatibility is not verified.
