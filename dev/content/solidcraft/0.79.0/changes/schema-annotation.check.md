{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-annotation.check.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.check.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/coverage ` | **Not present** | ` {"default": false, "description": "Include the per-occurrence rule report for annotation.check.compare.", "type": "boolean"} ` |

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/CheckKind/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/CoverageKey ` | See value pair 2 | See value pair 2 |
| ` /$defs/CoverageReport ` | See value pair 3 | See value pair 3 |
| ` /$defs/CoverageRow ` | See value pair 4 | See value pair 4 |
| ` /$defs/CoverageStandard ` | See value pair 5 | See value pair 5 |
| ` /$defs/Outcome ` | See value pair 6 | See value pair 6 |
| ` /properties/coverage ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/CoverageReport"}, {"type": "null"}]} ` |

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

#### Value pair 2: ` /$defs/CoverageKey `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "additionalProperties": false,
  "description": "Stable within one design. Neither the order of the rows nor a rule revision identifies a check.",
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
    "id": {
      "type": "string"
    },
    "kind": {
      "type": "string"
    },
    "occurrence": {
      "description": "Full path of occurrence IDs. Empty at the root.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "plane": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "rule": {
      "type": "string"
    },
    "sketch": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "target": {
      "description": "Target kind and a digest of its saved reference, without paths or body names in clear text.",
      "type": "string"
    }
  },
  "required": [
    "component",
    "occurrence",
    "plane",
    "sketch",
    "kind",
    "id",
    "target",
    "rule"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/CoverageReport `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "additionalProperties": false,
  "description": "Snapshot of the checks actually offered by this checker. No inspection or compliance result.",
  "properties": {
    "checker_version": {
      "type": "string"
    },
    "design_sha256": {
      "description": "SHA-256 of the saved file, or `unsaved:` plus a digest valid only for this checker version.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "rows": {
      "items": {
        "$ref": "#/$defs/CoverageRow"
      },
      "type": "array"
    },
    "scope": {
      "description": "`all` or `component:<id>`.",
      "type": "string"
    },
    "standards": {
      "items": {
        "$ref": "#/$defs/CoverageStandard"
      },
      "type": "array"
    }
  },
  "required": [
    "format",
    "design_sha256",
    "scope",
    "standards",
    "checker_version",
    "rows"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/CoverageRow `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "key": {
      "$ref": "#/$defs/CoverageKey"
    },
    "outcome": {
      "$ref": "#/$defs/Outcome"
    },
    "revision": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "key",
    "revision",
    "outcome"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /$defs/CoverageStandard `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "component": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "edition": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "standard": {
      "type": "string"
    }
  },
  "required": [
    "component",
    "standard",
    "edition"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /$defs/Outcome `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "oneOf": [
    {
      "enum": [
        "evaluated",
        "not_applicable"
      ],
      "type": "string"
    },
    {
      "additionalProperties": false,
      "properties": {
        "finding": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "finding"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "unchecked": {
          "type": "string"
        }
      },
      "required": [
        "unchecked"
      ],
      "type": "object"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
