{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "annotation.choices — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-annotation.choices.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.choices.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/DatumRefParam ` | See value pair 1 | See value pair 1 |
| ` /$defs/DrawingDimensionEdge ` | See value pair 2 | See value pair 2 |
| ` /$defs/DrawingDimensionFace ` | See value pair 3 | See value pair 3 |
| ` /$defs/MaterialParam ` | See value pair 4 | See value pair 4 |
| ` /$defs/ModelControlsParam ` | See value pair 5 | See value pair 5 |
| ` /description ` | `` "What `annotation.choices` takes." `` | `` "What `annotation.choices` takes: `pick` for what a kind of pick allows, or `plane` and\n`controls` for what fits the picked face, edge or dimension itself." `` |
| ` /properties/component/description ` | **Not present** | `` "With `plane`, the plane's component." `` |
| ` /properties/controls ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/ModelControlsParam"}, {"type": "null"}], "description": "What the frame would control, as `annotation.frame.add` takes it."} `` |
| ` /properties/datums ` | **Not present** | ` {"description": "The datums the frame would name, in its order (default: whichever of the component's fits).", "items": {"$ref": "#/$defs/DatumRefParam"}, "type": "array"} ` |
| ` /properties/pick/$ref ` | ` "#/$defs/ModelPickKind" ` | **Not present** |
| ` /properties/pick/anyOf ` | **Not present** | ` [{"$ref": "#/$defs/ModelPickKind"}, {"type": "null"}] ` |
| ` /properties/pick/description ` | **Not present** | `` "Needed without `controls`, which say it themselves." `` |
| ` /properties/plane ` | **Not present** | ` {"default": null, "description": "The annotation plane the frame would go on.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /required ` | ` ["pick", "characteristic"] ` | ` ["characteristic"] ` |

#### Value pair 1: ` /$defs/DatumRefParam `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "additionalProperties": false,
  "description": "One datum compartment: its letters and an optional modifier on the datum.",
  "properties": {
    "letters": {
      "type": "string"
    },
    "material": {
      "anyOf": [
        {
          "$ref": "#/$defs/MaterialParam"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "required": [
    "letters"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/DrawingDimensionEdge `

**0.73.0**

Not present.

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
  "description": "An edge: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top."
}
```

#### Value pair 3: ` /$defs/DrawingDimensionFace `

**0.73.0**

Not present.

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
  "description": "A face: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's faces as the model lists them), with path? as an edge's."
}
```

#### Value pair 4: ` /$defs/MaterialParam `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "description": "A material modifier, or none.",
  "oneOf": [
    {
      "const": "none",
      "description": "No modifier: the standard's default.",
      "type": "string"
    },
    {
      "const": "maximum",
      "description": "Maximum material (Ⓜ).",
      "type": "string"
    },
    {
      "const": "least",
      "description": "Least material (Ⓛ).",
      "type": "string"
    }
  ]
}
```

#### Value pair 5: ` /$defs/ModelControlsParam `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "description": "What a frame controls, or what a datum feature is, on the model: `{face}` a face (the leader\nends where it is picked), `{edge, along?}` an edge (the leader ends `along` it, 0 to 1 from its\nstart; default its middle), or `{dimension}` a size dimension on the same plane (its constraint\nid).",
  "oneOf": [
    {
      "additionalProperties": false,
      "properties": {
        "face": {
          "$ref": "#/$defs/DrawingDimensionFace"
        }
      },
      "required": [
        "face"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "properties": {
        "edge": {
          "additionalProperties": false,
          "properties": {
            "along": {
              "default": null,
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            },
            "edge": {
              "$ref": "#/$defs/DrawingDimensionEdge"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        }
      },
      "required": [
        "edge"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "properties": {
        "dimension": {
          "type": "string"
        }
      },
      "required": [
        "dimension"
      ],
      "type": "object"
    }
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/CheckKind ` | See value pair 1 | See value pair 1 |
| ` /$defs/ChoiceResult ` | See value pair 2 | See value pair 2 |
| ` /$defs/ModelChoiceResult ` | See value pair 3 | See value pair 3 |
| ` /$defs/ShapeWord ` | See value pair 4 | See value pair 4 |
| ` /description ` | `` "What `annotation.choices` returns: `drawing.gdt.choices`' reply for a component." `` | `` "What `annotation.choices` returns: `drawing.gdt.choices`' reply for a component, and with\n`controls` what the pick is and which rule each unfitting choice breaks." `` |
| ` /properties/characteristics/items/$ref ` | ` "#/$defs/ChoiceResult" ` | ` "#/$defs/ModelChoiceResult" ` |
| ` /properties/options/items/$ref ` | ` "#/$defs/ChoiceResult" ` | ` "#/$defs/ModelChoiceResult" ` |
| ` /properties/shape ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/ShapeWord"}, {"type": "null"}], "description": "With `controls`: what the pick is on the exact model."} `` |

#### Value pair 1: ` /$defs/CheckKind `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "description": "What a finding of `annotation.check` is about.",
  "oneOf": [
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
}
```

#### Value pair 2: ` /$defs/ChoiceResult `

**0.73.0**

```json
{
  "description": "One choice and why it is closed, when it is.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "why_not": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "name"
  ],
  "type": "object"
}
```

**0.74.0**

Not present.

#### Value pair 3: ` /$defs/ModelChoiceResult `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "description": "One choice: open, or why not.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "rule": {
      "anyOf": [
        {
          "$ref": "#/$defs/CheckKind"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `controls`: the rule it doesn't fit the pick by, as `annotation.check` names it. A\n`why_not` without a rule is the grammar's: a frame like that is refused. One with a rule is\nstill accepted."
    },
    "unchecked": {
      "description": "With `controls`: why it can't be told whether it fits. It stays open.",
      "type": [
        "string",
        "null"
      ]
    },
    "why_not": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "name"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/ShapeWord `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "description": "What a picked face, edge or dimension is on the exact model.",
  "oneOf": [
    {
      "enum": [
        "flat_face",
        "cylinder_face",
        "cone_face",
        "sphere_face",
        "torus_face",
        "straight_edge"
      ],
      "type": "string"
    },
    {
      "const": "freeform_face",
      "description": "A face held as a spline surface that isn't flat.",
      "type": "string"
    },
    {
      "const": "round_edge",
      "description": "A circle or an arc.",
      "type": "string"
    },
    {
      "const": "diameter",
      "description": "A diameter or radius dimension.",
      "type": "string"
    },
    {
      "const": "width",
      "description": "A dimension between two flat faces.",
      "type": "string"
    },
    {
      "const": "unknown",
      "description": "The model doesn't say.",
      "type": "string"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
