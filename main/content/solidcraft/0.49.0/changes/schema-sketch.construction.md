{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "sketch.construction — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-sketch.construction.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/sketch.construction.md)

[Current command](../commands/sketch.construction.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /anyOf ` | **Not present** | ` [{"required": ["curves"]}, {"required": ["points"]}] ` |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/curves/$ref ` | ` "#/$defs/SketchEntityIds" ` | **Not present** |
| ` /properties/curves/anyOf ` | **Not present** | ` [{"$ref": "#/$defs/SketchEntityIds"}, {"type": "null"}] ` |
| ` /properties/points ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/SketchEntityIds"}, {"type": "null"}], "description": "The points, by id (`p3`, `l1.end`)."} `` |
| ` /required ` | ` ["curves"] ` | **Not present** |

#### Value pair 2: ` /description `

**0.48.1**

```json
"Switch curves between normal and construction. The selection switches together (a slot or\npolygon as a whole): to construction unless all of it already is. Projected curves may\nswitch too. A centerline that becomes construction stops being a centerline, and a normal\nline is a finite one. One undo step."
```

**0.49.0**

```json
"Switch curves and points between normal and construction. The selection switches together\n(a slot or polygon as a whole): to construction unless all of it already is. Projected\ncurves may switch too. A centerline that becomes construction stops being a centerline, and\na normal line is a finite one. A construction point is reference geometry that features\nreading a sketch's points (a Hole from the whole sketch) leave out. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
