{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "inspect.measure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-inspect.measure.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/inspect.measure.md)

[Current command](../commands/inspect.measure.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /description ` | `` "How `inspect.measure` selects: bodies, or one or two picked items. With `items`, `bodies` and\n`names_only` are not read, so the check leaves them alone." `` | `` "How `inspect.measure` selects: bodies, or picked items (one or two, or three or more round\nones for their spacing). With `items`, `bodies` and\n`names_only` are not read, so the check leaves them alone." `` |
| ` /properties/items/description ` | See value pair 2 | See value pair 2 |
| ` /properties/items/maxItems ` | ` 1000 ` | ` 64 ` |

#### Value pair 2: ` /properties/items/description `

**0.50.0**

```json
"One or two selections to measure, instead of bodies: a face or edge `{type, body, point}`,\n`{type, body, index}` (as `model.faces` and `model.edges` list it) or both, or a body,\nvertex, sketch curve or profile as `Sel` has it."
```

**0.52.0**

```json
"One or two selections to measure, instead of bodies: a face or edge `{type, body, point}`,\n`{type, body, index}` (as `model.faces` and `model.edges` list it) or both, or a body,\nvertex, sketch curve or profile as `Sel` has it. Or 3 to 64 round edges or cylinder faces\nwith parallel axes (a row of holes, a bolt circle), for their `spacing`."
```

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/MeasuredItems/description ` | ` "One or two picked items measured: each item, then what its shape gives (for one item) or what\nlies between the two." ` | ` "The picked items measured: each item, then what its shape gives (for one item), what lies\nbetween the two, or the spacing of three or more round ones." ` |
| ` /$defs/MeasuredItems/properties/spacing ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Spacing"}, {"type": "null"}], "description": "Three or more round items: their spacing, centre to centre."} ` |
| ` /$defs/Spacing ` | See value pair 3 | See value pair 3 |
| ` /$defs/SpacingPattern ` | See value pair 4 | See value pair 4 |

#### Value pair 3: ` /$defs/Spacing `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "The spacing of three or more round items with parallel axes (holes along a row or round a\nbolt circle): the centre-to-centre gaps of neighbours, measured in the plane through the\nfirst item's centre square to its axis.",
  "properties": {
    "angle_deg": {
      "description": "A circle: the angle at its centre between neighbours, in degrees, one for each gap.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "angle_pitch_deg": {
      "description": "A circle with even gaps: the angle between neighbouring holes, in degrees.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "even": {
      "description": "Whether every gap is the same.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "gap_points": {
      "description": "The two centres each gap lies between.",
      "items": {
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "gaps": {
      "description": "The centre-to-centre distance (mm) of each neighbouring pair in `order`. A circle has\none more: from the last item back to the first.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": "array"
    },
    "odd_gaps": {
      "description": "The gaps (indices into `gaps`) that differ from `pitch`.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "order": {
      "description": "The items (indices into `items`) in order along the row or round the circle (about the\nfirst item's axis, from the first item); for `none`, as given.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "pattern": {
      "$ref": "#/$defs/SpacingPattern"
    },
    "pcd": {
      "description": "A circle: the pitch-circle diameter (mm).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "pcd_center": {
      "description": "A circle: the pitch circle's centre.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "pitch": {
      "description": "The gap (mm) when they are even; otherwise the gap most of the others share, absent when\nno two gaps are the same.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "span": {
      "description": "The distance (mm) from the first centre in `order` to the last.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "pattern",
    "order",
    "gaps",
    "gap_points",
    "span",
    "even",
    "odd_gaps"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/SpacingPattern `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "What the centres of three or more round items lie on, seen along their axis.",
  "oneOf": [
    {
      "const": "line",
      "description": "One straight line: a row of holes.",
      "type": "string"
    },
    {
      "const": "circle",
      "description": "One circle: a bolt circle.",
      "type": "string"
    },
    {
      "const": "none",
      "description": "Neither: the gaps are in the order the items were given.",
      "type": "string"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
