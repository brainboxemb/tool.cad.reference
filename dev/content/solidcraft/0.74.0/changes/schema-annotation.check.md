{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "annotation.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-annotation.check.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.check.md)

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/CheckKind/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/UncheckedResult ` | See value pair 2 | See value pair 2 |
| ` /properties/unchecked ` | **Not present** | ` {"description": "What the rules couldn't judge (left out when there is none).", "items": {"$ref": "#/$defs/UncheckedResult"}, "type": "array"} ` |

#### Value pair 1: ` /$defs/CheckKind/oneOf `

**0.73.0**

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
  }
]
```

**0.74.0**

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

#### Value pair 2: ` /$defs/UncheckedResult `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "description": "A frame a rule of what fits what couldn't judge: not wrong, and not known to be right.",
  "properties": {
    "component": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "object": {
      "$ref": "#/$defs/CheckedRecord"
    },
    "plane": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "rule": {
      "$ref": "#/$defs/CheckKind",
      "description": "The rule, by the kind its finding would have."
    },
    "why": {
      "description": "What couldn't be told.",
      "type": "string"
    }
  },
  "required": [
    "rule",
    "object",
    "plane",
    "component",
    "why"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
