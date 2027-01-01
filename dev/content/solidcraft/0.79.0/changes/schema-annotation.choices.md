{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.choices — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-annotation.choices.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.choices.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/DatumRefParam/properties/material/default ` | **Not present** | ` null ` |

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/CheckKind/oneOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/CheckKind/oneOf `

**0.77.0**

```json
[
  {
    "const": "lost",
    "description": "What it references is gone from the model.",
    "type": "string"
  },
  {
    "const": "ambiguous",
    "description": "Its name finds several faces or edges, and none is chosen.",
    "type": "string"
  },
  {
    "const": "suppressed",
    "description": "A feature it depends on is suppressed or rolled back.",
    "type": "string"
  },
  {
    "const": "failed",
    "description": "A feature it depends on failed.",
    "type": "string"
  },
  {
    "const": "unmeasurable",
    "description": "It can't be worked out yet (for example on a placed component).",
    "type": "string"
  },
  {
    "const": "missing_datum",
    "description": "A frame names a datum letter no datum feature of its component has.",
    "type": "string"
  },
  {
    "const": "invalid_frame",
    "description": "A frame whose grammar its component's standard or its pick refuses.",
    "type": "string"
  },
  {
    "const": "duplicate_datum",
    "description": "A datum feature whose letters another of its component has too.",
    "type": "string"
  },
  {
    "const": "other_component",
    "description": "A frame or datum feature on a face or edge of a body of another component.",
    "type": "string"
  },
  {
    "const": "not_a_size",
    "description": "A frame or datum feature on a plane dimension that measures no feature of size: a\nlocation, a pitch, a length along an arc, or two faces that face the same way.",
    "type": "string"
  },
  {
    "const": "shape_mismatch",
    "description": "A form tolerance on a shape it is not the form of, such as flatness on a hole's wall.",
    "type": "string"
  },
  {
    "const": "self_datum",
    "description": "A frame that names its own feature as a datum.",
    "type": "string"
  },
  {
    "const": "angle_mismatch",
    "description": "Parallelism or perpendicularity whose first datum with a direction isn't at 0° or 90° to its\nfeature.",
    "type": "string"
  },
  {
    "const": "no_datum_axis",
    "description": "A runout with no datum that gives an axis.",
    "type": "string"
  },
  {
    "const": "zone_shape",
    "description": "A diameter zone on a feature with no axis.",
    "type": "string"
  }
]
```

**0.79.0**

```json
[
  {
    "const": "lost",
    "description": "What it references is gone from the model.",
    "type": "string"
  },
  {
    "const": "ambiguous",
    "description": "Its name finds several faces or edges, and none is chosen.",
    "type": "string"
  },
  {
    "const": "suppressed",
    "description": "A feature it depends on is suppressed or rolled back.",
    "type": "string"
  },
  {
    "const": "failed",
    "description": "A feature it depends on failed.",
    "type": "string"
  },
  {
    "const": "unmeasurable",
    "description": "It can't be worked out yet (for example on a placed component).",
    "type": "string"
  },
  {
    "const": "missing_datum",
    "description": "A frame names a datum letter no datum feature of its component has.",
    "type": "string"
  },
  {
    "const": "invalid_frame",
    "description": "A frame whose grammar its component's standard or its pick refuses.",
    "type": "string"
  },
  {
    "const": "duplicate_datum",
    "description": "A datum feature whose letters another of its component has too.",
    "type": "string"
  },
  {
    "const": "other_component",
    "description": "A frame or datum feature on a face or edge of a body of another component.",
    "type": "string"
  },
  {
    "const": "not_a_size",
    "description": "A frame or datum feature on a plane dimension that measures no feature of size: a\nlocation, a pitch, a length along an arc, or two faces that face the same way.",
    "type": "string"
  },
  {
    "const": "turned_part",
    "description": "A plane with dimensions that an older version put on a face of a part standing turned: they measure\nthe face as if seen from another side.",
    "type": "string"
  },
  {
    "const": "shape_mismatch",
    "description": "A form tolerance on a shape it is not the form of, such as flatness on a hole's wall.",
    "type": "string"
  },
  {
    "const": "self_datum",
    "description": "A frame that names its own feature as a datum.",
    "type": "string"
  },
  {
    "const": "angle_mismatch",
    "description": "Parallelism or perpendicularity whose first datum with a direction isn't at 0° or 90° to its\nfeature.",
    "type": "string"
  },
  {
    "const": "no_datum_axis",
    "description": "A runout with no datum that gives an axis.",
    "type": "string"
  },
  {
    "const": "zone_shape",
    "description": "A diameter zone on a feature with no axis.",
    "type": "string"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
