{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.dimension.repair — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.dimension.repair.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.repair.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DrawingDimensionSlot/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/DrawingDimensionSlot/description `

**0.61.0**

```json
"Which of a dimension's references: `a` or `b` (a linear dimension's corners, an angle's edges, or the faces of silhouettes or of faces), `edge` (a length's or a radial dimension's), `face` (a cylinder's or a sphere's), `origin` (a set's), or a chain's point or a set's target by its number from 0."
```

**0.73.0**

```json
"Which of a dimension's references: `a` or `b` (a linear dimension's corners, an angle's lines, or the faces of silhouettes or of faces), `edge` (a length's or a radial dimension's), `face` (a cylinder's or a sphere's), `origin` (a set's), or a chain's point or a set's target by its number from 0."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ArrowResult/properties/end ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/LineEnd"}, {"type": "null"}], "description": "The end of its dimension line it is at, whose style is the dimension's `first_end` or\n`second_end`; none for a note's."} `` |
| ` /$defs/EndStyle ` | See value pair 2 | See value pair 2 |
| ` /$defs/LineEnd ` | See value pair 3 | See value pair 3 |
| ` /properties/first_end ` | **Not present** | ` {"$ref": "#/$defs/EndStyle", "description": "How its dimension lines end at the first thing it measures from: its own end style there,\nelse its sheet's."} ` |
| ` /properties/second_end ` | **Not present** | ` {"$ref": "#/$defs/EndStyle", "description": "How its dimension lines end at the other end: its own end style there, else its sheet's."} ` |
| ` /required ` | ` ["dimension", "view", "record", "status", "exact"] ` | ` ["dimension", "view", "record", "first_end", "second_end", "status", "exact"] ` |

#### Value pair 2: ` /$defs/EndStyle `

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

#### Value pair 3: ` /$defs/LineEnd `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Which end of a dimension line an arrow is at, by what the dimension measures and not by where it\nis drawn: the first is at the first thing it names (a baseline set's origin, the link's earlier\npoint in a chain), and on a radius or a diameter at the rim nearest its text.",
  "enum": [
    "first",
    "second"
  ],
  "type": "string"
}
```

Native metadata comparison only; runtime compatibility is not verified.
