{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.dimension.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.dimension.edit.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.edit.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/DimensionSet/properties/alternate_unit ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/SecondUnitChoice"}, {"type": "null"}], "description": "Its second unit (#22084): `drawing` to show the drawing's again, `none`, or\n`{unit, decimals, place}`."} `` |
| ` /$defs/DrawingDimensionCorner ` | See value pair 2 | See value pair 2 |
| ` /$defs/DrawingDimensionSetPoint ` | See value pair 3 | See value pair 3 |
| ` /$defs/SecondUnitChoice ` | See value pair 4 | See value pair 4 |
| ` /$defs/TargetsSet/properties/add/description ` | ` "Corners added after the targets that stay." ` | ` "Corners or centre annotations added after the targets that stay." ` |
| ` /$defs/TargetsSet/properties/add/items/$ref ` | ` "#/$defs/DrawingDimensionCorner" ` | ` "#/$defs/DrawingDimensionSetPoint" ` |

#### Value pair 2: ` /$defs/DrawingDimensionCorner `

**0.74.0**

```json
{
  "anyOf": [
    {
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "type": "object"
    }
  ],
  "description": "A corner: a point [x, y, z] in the design's frame, or {point} (on a dimension measured horizontally, vertically or along a direction, a point where no corner is can be the outermost point of a circle or an arc that way, or the other way, saved as that edge), {edges: [2 to 16 edges that meet there, or one edge: its end that no other edge reaches, as a dome's tip on its axis]}, {centre: an edge that is a circle or an arc} for its centre (a hole's), {midpoint: a straight edge} for its middle, {extreme: an edge that is a circle or an arc, side: \"low\" or \"high\"} for its point least far or farthest along a dimension's direction (horizontally, vertically or along a direction; only drawing.dimension.add and a set's new targets, and not on a section view), or {intersection: {a, b}} for the virtual sharp where two lines meet (each line {edge: an edge} or {axis: a cylinder or cone face}, with its own path?), with path? as an edge's."
}
```

**0.75.0**

Not present.

#### Value pair 3: ` /$defs/DrawingDimensionSetPoint `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "anyOf": [
    {
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "type": "object"
    }
  ],
  "description": "A chain's point or a set's origin or target: a corner as a linear dimension takes one, or a centre annotation of the view by its id: {mark} for a centre mark's centre, {line_end: {line, end: `a` or `b`}} for a centre line's own end, or {circle} for a pitch circle's centre."
}
```

#### Value pair 4: ` /$defs/SecondUnitChoice `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "oneOf": [
    {
      "enum": [
        "drawing",
        "none"
      ],
      "type": "string"
    },
    {
      "additionalProperties": false,
      "properties": {
        "decimals": {
          "maximum": 8,
          "minimum": 0,
          "type": "integer"
        },
        "place": {
          "description": "after the first value, in brackets, or on a line under it",
          "enum": [
            "brackets",
            "below"
          ],
          "type": "string"
        },
        "unit": {
          "description": "a length unit, such as in or mm",
          "type": "string"
        }
      },
      "required": [
        "unit",
        "decimals",
        "place"
      ],
      "type": "object"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
