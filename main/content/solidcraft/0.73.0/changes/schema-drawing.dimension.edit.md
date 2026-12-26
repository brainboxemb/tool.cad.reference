{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.dimension.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.dimension.edit.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.edit.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DimensionSet/properties/first_end ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/EndStyle"}, {"type": "null"}], "description": "How its dimension lines end at the first thing it measures from, or `null` to end them there\nas its sheet's do."} `` |
| ` /$defs/DimensionSet/properties/fraction_denominator ` | **Not present** | `` {"description": "For `fractional_inch`: 2, 4, 8, 16, 32 or 64. Given alone, it changes the fraction of a\ndimension that is written as fractional inches.", "format": "uint8", "maximum": 255, "minimum": 0, "type": "integer"} `` |
| ` /$defs/DimensionSet/properties/length_format ` | **Not present** | `` {"description": "How it writes its length, `decimal` or `fractional_inch`, or `null` to write it as the\ndrawing does again.", "type": ["string", "null"]} `` |
| ` /$defs/DimensionSet/properties/line_through_mm/description ` | See value pair 4 | See value pair 4 |
| ` /$defs/DimensionSet/properties/role ` | **Not present** | `` {"$ref": "#/$defs/RoleParam", "description": "`normal`, `auxiliary` (a reference dimension, in parentheses) or `exact` (a basic dimension,\nboxed); an auxiliary or exact one takes no tolerance."} `` |
| ` /$defs/DimensionSet/properties/second_end ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/EndStyle"}, {"type": "null"}], "description": "How its dimension lines end at the other end, or `null` to end them there as its sheet's do."} `` |
| ` /$defs/DimensionSet/properties/text_height ` | **Not present** | `` {"description": "The height its text is set at, in millimetres, 1 to 50, or `null` to set it at the drawing's\ntext height again.", "format": "double", "type": "number"} `` |
| ` /$defs/DimensionSet/properties/text_to_mm/description ` | `` "A drag: where the text's centre goes, in paper mm from the sheet's lower-left corner. It sets\n`offset_mm` and `text`." `` | `` "A drag: where the text's centre goes, in paper mm from the sheet's lower-left corner. It sets\n`offset_mm` and `text`. For `cylinder`, `faces` and `silhouettes` dimensions, a drag can\nrefuse a line between the measured ends." `` |
| ` /$defs/DrawingDimensionCorner/description ` | See value pair 9 | See value pair 9 |
| ` /$defs/EndStyle ` | See value pair 10 | See value pair 10 |
| ` /$defs/RoleParam ` | **Not present** | ` {"description": "A dimension's role.", "enum": ["normal", "auxiliary", "exact"], "type": "string"} ` |

#### Value pair 4: ` /$defs/DimensionSet/properties/line_through_mm/description `

**0.61.0**

```json
"A drag: a point the dimension line passes through, as `text_to_mm` (a baseline set's nearest\nline, or the end of an ordinate set's leaders). It sets `offset_mm`, or a radial one's `text`,\nwhich turns with its leader."
```

**0.73.0**

```json
"A drag: a point the dimension line passes through, as `text_to_mm` (a baseline set's nearest\nline, or the end of an ordinate set's leaders). It sets `offset_mm`, or a radial one's `text`,\nwhich turns with its leader. The same placement limits apply."
```

#### Value pair 9: ` /$defs/DrawingDimensionCorner/description `

**0.61.0**

```json
"A corner: a point [x, y, z] in the design's frame, or {point}, {edges: [2 to 16 edges that meet there]}, {centre: an edge that is a circle or an arc} for its centre (a hole's), or {intersection: {a, b}} for the virtual sharp where two lines meet (each line {edge: an edge} or {axis: a cylinder or cone face}, with its own path?), with path? as an edge's."
```

**0.73.0**

```json
"A corner: a point [x, y, z] in the design's frame, or {point} (on a dimension measured horizontally, vertically or along a direction, a point where no corner is can be the outermost point of a circle or an arc that way, or the other way, saved as that edge), {edges: [2 to 16 edges that meet there, or one edge: its end that no other edge reaches, as a dome's tip on its axis]}, {centre: an edge that is a circle or an arc} for its centre (a hole's), {midpoint: a straight edge} for its middle, {extreme: an edge that is a circle or an arc, side: \"low\" or \"high\"} for its point least far or farthest along a dimension's direction (horizontally, vertically or along a direction; only drawing.dimension.add and a set's new targets, and not on a section view), or {intersection: {a, b}} for the virtual sharp where two lines meet (each line {edge: an edge} or {axis: a cylinder or cone face}, with its own path?), with path? as an edge's."
```

#### Value pair 10: ` /$defs/EndStyle `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "How dimension lines and leaders end: a filled, closed or open arrowhead, an oblique stroke, a dot, an open circle or none.",
  "enum": [
    "filled_arrow",
    "closed_arrow",
    "open_arrow",
    "oblique",
    "dot",
    "open_circle",
    "none"
  ],
  "type": "string"
}
```

Native metadata comparison only; runtime compatibility is not verified.
