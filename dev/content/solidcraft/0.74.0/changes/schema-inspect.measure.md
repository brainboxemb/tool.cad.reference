{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "inspect.measure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-inspect.measure.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.measure.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /properties/items/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/items/description `

**0.73.0**

```json
"One or two selections to measure, instead of bodies: a face or edge `{type, body, point}`,\n`{type, body, index}` (as `model.faces` and `model.edges` list it) or both, or a body,\nvertex, sketch curve or profile as `Sel` has it. Or 3 to 64 round edges or cylinder faces\nwith parallel axes (a row of holes, a bolt circle), for their `spacing`."
```

**0.74.0**

```json
"One or two selections to measure, instead of bodies: a face or edge `{type, body, point}`,\n`{type, body, index}` (as `model.faces` and `model.edges` list it) or both, or a body,\nvertex, sketch curve or profile as `Sel` has it. Or 3 to 64 round edges or cylinder faces\nwith parallel axes (a row of holes, a bolt circle), for their `spacing`. Or 2 to 64 edges of\none body that make one closed flat loop, in any order, for the area inside (`enclosed`)."
```

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/AreaMoments ` | See value pair 1 | See value pair 1 |
| ` /$defs/EnclosedArea ` | See value pair 2 | See value pair 2 |
| ` /$defs/MeasuredItems/description ` | ` "The picked items measured: each item, then what its shape gives (for one item), what lies\nbetween the two, or the spacing of three or more round ones." ` | ` "The picked items measured: each item, then what its shape gives (for one item), what lies\nbetween the two, the spacing of three or more round ones, or the area inside a loop of edges." ` |
| ` /$defs/MeasuredItems/properties/area_moments ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/AreaMoments"}, {"type": "null"}], "description": "One flat face of a solid or surface body, or such a face and a straight line that runs along\nit: the face's second moments of area."} ` |
| ` /$defs/MeasuredItems/properties/enclosed ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/EnclosedArea"}, {"type": "null"}], "description": "Two or more edges of one body that make one closed flat loop: the area inside it."} ` |

#### Value pair 1: ` /$defs/AreaMoments `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "description": "A flat face's second moments of area about axes in the face through its centroid.",
  "properties": {
    "centroid": {
      "description": "The face's centroid.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "ixx_mm4": {
      "description": "∫ y² dA (mm⁴): bending about the X axis.",
      "format": "double",
      "type": "number"
    },
    "ixy_mm4": {
      "description": "∫ x·y dA (mm⁴).",
      "format": "double",
      "type": "number"
    },
    "iyy_mm4": {
      "description": "∫ x² dA (mm⁴): bending about the Y axis.",
      "format": "double",
      "type": "number"
    },
    "x_axis": {
      "description": "The direction of the X axis: along the picked line, else along the world's X as seen on the\nface, or its Y on a face square to X.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "y_axis": {
      "description": "The direction of the Y axis: a quarter turn to the left of X, seen from outside the body.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "centroid",
    "x_axis",
    "y_axis",
    "ixx_mm4",
    "iyy_mm4",
    "ixy_mm4"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/EnclosedArea `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "description": "What a closed flat loop of edges bounds, whether or not there is a face across it.",
  "properties": {
    "area_mm2": {
      "description": "The area inside the loop (mm²).",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "perimeter_mm": {
      "description": "The length of its edges together (mm).",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "area_mm2",
    "perimeter_mm"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
