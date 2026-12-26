{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.sheet.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.sheet.set.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.sheet.set.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/BorderMargins ` | See value pair 1 | See value pair 1 |
| ` /$defs/DrawingScale ` | See value pair 2 | See value pair 2 |
| ` /$defs/EndStyle ` | See value pair 3 | See value pair 3 |
| ` /properties/filing_margin ` | **Not present** | ` {"description": "Use a 20 mm filing margin on the left. The saved left margin returns when switched off.", "type": "boolean"} ` |
| ` /properties/margins ` | **Not present** | ` {"$ref": "#/$defs/BorderMargins", "description": "Distances in mm from the sheet edges to the drawing border. Omitted sides keep their value."} ` |
| ` /properties/scale ` | See value pair 6 | See value pair 6 |
| ` /properties/terminator ` | See value pair 7 | See value pair 7 |

#### Value pair 1: ` /$defs/BorderMargins `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "Any of a sheet's four border margins, in millimetres.",
  "properties": {
    "bottom_mm": {
      "format": "double",
      "maximum": 5000.0,
      "minimum": 0.0,
      "type": "number"
    },
    "left_mm": {
      "format": "double",
      "maximum": 5000.0,
      "minimum": 0.0,
      "type": "number"
    },
    "right_mm": {
      "format": "double",
      "maximum": 5000.0,
      "minimum": 0.0,
      "type": "number"
    },
    "top_mm": {
      "format": "double",
      "maximum": 5000.0,
      "minimum": 0.0,
      "type": "number"
    }
  },
  "type": "object"
}
```

#### Value pair 2: ` /$defs/DrawingScale `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block.",
  "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
  "type": "string"
}
```

#### Value pair 3: ` /$defs/EndStyle `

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

#### Value pair 6: ` /properties/scale `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/DrawingScale"
    },
    {
      "type": "null"
    }
  ],
  "description": "The scale its views draw at, `\"paper:model\"` such as `\"1:2\"`; `null` for none. A view with a\nscale of its own keeps it. Not given: kept, or for a new sheet that of the sheet it follows.\nTaken away, each view that followed it keeps it as its own."
}
```

#### Value pair 7: ` /properties/terminator `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/EndStyle"
    },
    {
      "type": "null"
    }
  ],
  "description": "How its dimension lines and leaders end: `\"filled_arrow\"` (what `null` reads as),\n`\"closed_arrow\"`, `\"open_arrow\"`, `\"oblique\"`, `\"dot\"`, `\"open_circle\"` or `\"none\"`. A dimension may\nchoose another."
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | `` "What the sheet commands return: the drawing's sheets in order, the new sheet's id from\n`drawing.sheet.add`, and the views a change of paper leaves outside from `drawing.sheet.set`." `` | `` "What the sheet commands return: the drawing's sheets in order, the new sheet's id from\n`drawing.sheet.add`, and the views a change of paper or scale leaves outside from\n`drawing.sheet.set`." `` |
| ` /properties/outside/description ` | ` "After a change of paper or title block, the sheet's views whose boundary leaves its drawing\nspace or lies over its title block. None is moved: what goes where stays the drawing's\nauthor's choice." ` | ` "After a change of paper, title block or scale, the sheet's views whose boundary leaves its\ndrawing space or lies over its title block. None is moved: what goes where stays the drawing's\nauthor's choice." ` |

Native metadata comparison only; runtime compatibility is not verified.
