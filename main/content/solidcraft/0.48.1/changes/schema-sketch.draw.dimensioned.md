{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.draw.dimensioned — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.draw.dimensioned.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.draw.dimensioned.md)

[Current command](../commands/sketch.draw.dimensioned.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/Creator/enum ` | See value pair 1 | See value pair 1 |
| ` /$defs/DimensionValues/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/Creator/enum `

**0.45.0**

```json
[
  "sketch.line",
  "sketch.line.midpoint",
  "sketch.rectangle.two_point",
  "sketch.rectangle.center",
  "sketch.rectangle.three_point",
  "sketch.rectangle.rounded",
  "sketch.circle.center",
  "sketch.circle.two_point",
  "sketch.circle.three_point",
  "sketch.arc.center_point",
  "sketch.ellipse",
  "sketch.slot.center_to_center",
  "sketch.slot.overall",
  "sketch.slot.center_point",
  "sketch.slot.arc_center",
  "sketch.slot.arc_three_point",
  "sketch.polygon.inscribed",
  "sketch.polygon.circumscribed",
  "sketch.polygon.edge"
]
```

**0.48.1**

```json
[
  "sketch.line",
  "sketch.line.midpoint",
  "sketch.rectangle.two_point",
  "sketch.rectangle.center",
  "sketch.rectangle.three_point",
  "sketch.rectangle.rounded",
  "sketch.rectangle.edge_center",
  "sketch.circle.center",
  "sketch.circle.two_point",
  "sketch.circle.three_point",
  "sketch.arc.center_point",
  "sketch.ellipse",
  "sketch.slot.center_to_center",
  "sketch.slot.overall",
  "sketch.slot.center_point",
  "sketch.slot.arc_center",
  "sketch.slot.arc_three_point",
  "sketch.polygon.inscribed",
  "sketch.polygon.circumscribed",
  "sketch.polygon.edge"
]
```

#### Value pair 2: ` /$defs/DimensionValues/description `

**0.45.0**

```json
"The sizes to place, each by its role: a number (in the design's unit) or an expression, or `name = expression`, which also defines the user parameter `name`. The roles a creator takes are its own: a line or midpoint line takes `length` and `angle`; a rectangle `width` and `height`; a circle `diameter` or `radius` (not both); an arc by centre `radius` and `sweep`; an ellipse `major_radius` and `minor_radius`; a centre-to-centre, overall or centre-point slot `length` and `width`; a centre arc slot `radius`, `sweep` and `width`; a three-point arc slot `width`; an inscribed or circumscribed polygon `radius`; an edge polygon `radius` or `length` (not both). A role the creator does not take is refused."
```

**0.48.1**

```json
"The sizes to place, each by its role: a number (in the design's unit) or an expression, or `name = expression`, which also defines the user parameter `name`. The roles a creator takes are its own: a line or midpoint line takes `length` and `angle`; a rectangle `width` and `height`, an edge-centre rectangle `length` (its first edge) and `width`; a circle `diameter` or `radius` (not both); an arc by centre `radius` and `sweep`; an ellipse `major_radius` and `minor_radius`; a centre-to-centre, overall or centre-point slot `length` and `width`; a centre arc slot `radius`, `sweep` and `width`; a three-point arc slot `width`; an inscribed or circumscribed polygon `radius`; an edge polygon `radius` or `length` (not both). A role the creator does not take is refused."
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
