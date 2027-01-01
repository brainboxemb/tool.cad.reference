{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.dimension",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.dimension.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.dimension.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.dimension.json)

## Input JSON Schema

Dimension one or two sketch entities: a length, distance, radius, diameter, angle or ellipse half-axis, driving the sketch (it adds a parameter) or only measuring (\`driven: true\`). The kind follows from the entities, \`type\` and where \`text\_at\` is. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entities ` | [` DimensionEntities `](#input-json-schema-type-dimensionentities) | Yes | The entities to dimension, one or two. |  |
| ` driven ` | ` boolean ` | No | True to place a driven (reference) dimension: it measures and does not constrain. With \`name\`, exposes its measured value as a read-only parameter (#14426). Default: false. |  |
| ` far ` | [` FarEntities `](#input-json-schema-type-farentities) | No | Entries of \`entities\` that are circles or arcs (ids, or a model's circular edge written as \`entities\` writes it) to measure to their far edge, the side that faces away from the other entity (#26202): from a line, the distance to the far edge; between two circles, the far edge of each one named (both: the overall extent); a slot's two caps both named: the slot's overall length. Default: none, the near edges. |  |
| ` half_axes ` | ` boolean ` | No | For an ellipse with type auto: true gives the half-axis \`text\_at\` picks, false the minor radius wherever \`text\_at\` is. Default: true. |  |
| ` if_redundant ` | ` string ` | No | \`driven\` (any case): when the sketch already determines the dimension, place it as a driven (reference) dimension instead of refusing it; the reply then has \`redundant\` and \`determined\_by\`. Any other text refuses it. Read only when the dimension turns out to be determined, and not for a driven dimension. |  |
| ` name ` | ` string ` | No | Optional read-only parameter name for a driven dimension (e.g. \`"diag"\`, #14426): exposes its measured value to downstream features, sketches and expressions. |  |
| ` orientation ` | ` string ` | No | With type auto or distance: \`aligned\`, \`horizontal\` or \`vertical\` measures along that orientation regardless of \`text\_at\`. Any other text is ignored. |  |
| ` previous_axis ` | ` string ` | No | For an ellipse with type auto: \`major\` or \`minor\`, the half-axis an earlier placement chose, kept while \`text\_at\` is near the boundary between them (any case; other text is ignored). |  |
| ` scale_about_origin ` | ` boolean ` | No | Scale about the sketch origin even when the drawing is free. Default: false. Not read for a driven dimension. |  |
| ` scale_sketch ` | ` boolean ` | No | When this is the sketch's first length dimension and nothing in the sketch fixes a size (no other driving length dimension, nothing fixed or projected), scale the whole sketch to the value instead of distorting it (the reply's \`scaled\` is the factor). A free drawing uses its own centre. A drawing tied to the origin scales about the origin. Default: false. Not read for a driven dimension. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) | No | The sketch (default: the one being edited). |  |
| ` text_at ` | [` Point2 `](#input-json-schema-type-point2) | No | Where the dimension's text goes, in sketch coordinates \[x, y\] (mm): with type auto it also chooses what is measured (horizontal or vertical distance, an angle's sector, an ellipse's half-axis). |  |
| ` text_offset ` | [` Point2 `](#input-json-schema-type-point2) | No | Where the dimension's text goes in the form the dimension stores it, relative to the dimension (as the Dimension tool's automatic placement sends it): kept as given, so it holds when a first dimension scales the sketch. \`text\_at\` still chooses what is measured. |  |
| ` tolerance ` | [` ToleranceParam `](#input-json-schema-type-toleranceparam) | No | The dimension's tolerance or ISO 286 fit code (RFC 0025): \`\{plus, minus\}\` deviations or \`\{upper, lower\}\` limits in the design's units (degrees for an angle), or \`\{fit: "H7"\}\`. |  |
| ` type ` | ` string ` | No | What to measure, in any case: auto (the default: from the entities and where \`text\_at\` is), distance (or aligned), horizontal (or distance\_x), vertical (or distance\_y), length, radius, diameter, major or minor (an ellipse's half-axis), angle, sweep (an arc's angle), arc\_length (arclength), overall\_length (a slot's overall length), offset. Other text is no known type: the entities' default measure (a length or a radius), with no choice by \`text\_at\`. |  |
| ` value ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | No | The dimension's value: a number (in the design's units, or degrees for an angle) or an expression such as \`"width / 2"\` or \`"50 mm"\`; or \`name = expression\` (also \`#name = expression\`), which adds the user parameter \`name\` and dimensions with it (refused when the name is taken or reserved; the reply's \`defined\` names it). Default: what the geometry measures now. Not read for a driven dimension, which has no value (a definition is refused there). |  |


### Referenced types

#### Input JSON Schema type DimensionEntities

` string ` \| ` array ` of (` string ` \| ` object ` \| ` object ` \| ` object `)

One or two entities: a curve or point id (\`l1\`, \`p3\`, \`l1.start\`, \`c1.center\`), \`x\` or \`y\` (a sketch axis), \`mid:\<line id\>\` (a line's midpoint), or a model edge \`\{edge: \[x, y, z\], body?\}\` or vertex \`\{vertex: \[x, y, z\], body?\}\`, projected into the sketch first and measured there. In a 3D sketch, a 3D point or line and a plane: \`xy\`, \`yz\`, \`xz\`, a construction plane's name, or a planar model face \`\{face: \[x, y, z\], body?\}\`. One id may be given as text instead of a list.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string ` \| ` object ` \| ` object ` \| ` object `): minItems: ` 1 `; maxItems: ` 2 `
    - ` Array item ` — ` string ` \| ` object ` \| ` object ` \| ` object `
        - ` anyOf 1 ` — ` string `
        - ` anyOf 2 ` — ` object `
            - ` body ` — ` string `: The body's name. Default: any body. Text only; anything else is read as left out.
            - ` edge ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
        - ` anyOf 3 ` — ` object `
            - ` body ` — ` string `: The body's name. Default: any body. Text only; anything else is read as left out.
            - ` vertex ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
        - ` anyOf 4 ` — ` object `
            - ` body ` — ` string `: The body's name. Default: any body. Text only; anything else is read as left out.
            - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)

#### Input JSON Schema type FarEntities

` array ` of (` string ` \| ` object `)



- ` Array item ` — ` string ` \| ` object `
    - ` anyOf 1 ` — ` string `
    - ` anyOf 2 ` — ` object `
        - ` body ` — ` string `
        - ` edge ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)

#### Input JSON Schema type FitToleranceParam

` object `

An ISO 286 fit code, e.g. \`"H7"\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fit ` | ` string ` | Yes |  |  |


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type LimitsToleranceParam

` object `

Absolute upper and lower limits, in the drawing's units (degrees for an angle).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` lower ` | ` number ` | Yes |  | format: ` "double" ` |
| ` upper ` | ` number ` | Yes |  | format: ` "double" ` |


#### Input JSON Schema type PlusMinusToleranceParam

` object `

Symmetric or asymmetric deviations from the nominal, in the drawing's units (degrees for an angle).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` minus ` | ` number ` | Yes | Lower deviation below nominal (\`-minus\`, e.g. \`0.1\` for \`±0.1\`). | format: ` "double" ` |
| ` plus ` | ` number ` | Yes | Upper deviation above nominal (\`+plus\`). | format: ` "double" ` |


#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type ToleranceParam

[` PlusMinusToleranceParam `](#input-json-schema-type-plusminustoleranceparam) \| [` LimitsToleranceParam `](#input-json-schema-type-limitstoleranceparam) \| [` FitToleranceParam `](#input-json-schema-type-fittoleranceparam)

Tolerance or fit code on a single drawing dimension: \`\{plus, minus\}\` deviations, \`\{upper, lower\}\` limits, or \`\{fit: "H7"\}\`.

- ` anyOf 1 ` — [` PlusMinusToleranceParam `](#input-json-schema-type-plusminustoleranceparam)
- ` anyOf 2 ` — [` LimitsToleranceParam `](#input-json-schema-type-limitstoleranceparam)
- ` anyOf 3 ` — [` FitToleranceParam `](#input-json-schema-type-fittoleranceparam)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "DimensionEntities": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "properties": {
                  "body": {
                    "description": "The body's name. Default: any body. Text only; anything else is read as left out.",
                    "type": "string"
                  },
                  "edge": {
                    "$ref": "#/$defs/Point3"
                  }
                },
                "required": [
                  "edge"
                ],
                "type": "object"
              },
              {
                "properties": {
                  "body": {
                    "description": "The body's name. Default: any body. Text only; anything else is read as left out.",
                    "type": "string"
                  },
                  "vertex": {
                    "$ref": "#/$defs/Point3"
                  }
                },
                "required": [
                  "vertex"
                ],
                "type": "object"
              },
              {
                "properties": {
                  "body": {
                    "description": "The body's name. Default: any body. Text only; anything else is read as left out.",
                    "type": "string"
                  },
                  "face": {
                    "$ref": "#/$defs/Point3"
                  }
                },
                "required": [
                  "face"
                ],
                "type": "object"
              }
            ]
          },
          "maxItems": 2,
          "minItems": 1,
          "type": "array"
        }
      ],
      "description": "One or two entities: a curve or point id (`l1`, `p3`, `l1.start`, `c1.center`), `x` or `y` (a sketch axis), `mid:<line id>` (a line's midpoint), or a model edge `{edge: [x, y, z], body?}` or vertex `{vertex: [x, y, z], body?}`, projected into the sketch first and measured there. In a 3D sketch, a 3D point or line and a plane: `xy`, `yz`, `xz`, a construction plane's name, or a planar model face `{face: [x, y, z], body?}`. One id may be given as text instead of a list."
    },
    "FarEntities": {
      "items": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "properties": {
              "body": {
                "type": "string"
              },
              "edge": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "edge"
            ],
            "type": "object"
          }
        ]
      },
      "type": "array"
    },
    "FitToleranceParam": {
      "additionalProperties": false,
      "description": "An ISO 286 fit code, e.g. `\"H7\"`.",
      "properties": {
        "fit": {
          "type": "string"
        }
      },
      "required": [
        "fit"
      ],
      "type": "object"
    },
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
    },
    "LimitsToleranceParam": {
      "additionalProperties": false,
      "description": "Absolute upper and lower limits, in the drawing's units (degrees for an angle).",
      "properties": {
        "lower": {
          "format": "double",
          "type": "number"
        },
        "upper": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "upper",
        "lower"
      ],
      "type": "object"
    },
    "PlusMinusToleranceParam": {
      "additionalProperties": false,
      "description": "Symmetric or asymmetric deviations from the nominal, in the drawing's units (degrees for an angle).",
      "properties": {
        "minus": {
          "description": "Lower deviation below nominal (`-minus`, e.g. `0.1` for `±0.1`).",
          "format": "double",
          "type": "number"
        },
        "plus": {
          "description": "Upper deviation above nominal (`+plus`).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "plus",
        "minus"
      ],
      "type": "object"
    },
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
    },
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    },
    "SketchTarget": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "The sketch: its feature id or its name (default: the one being edited)."
    },
    "ToleranceParam": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlusMinusToleranceParam"
        },
        {
          "$ref": "#/$defs/LimitsToleranceParam"
        },
        {
          "$ref": "#/$defs/FitToleranceParam"
        }
      ],
      "description": "Tolerance or fit code on a single drawing dimension: `{plus, minus}` deviations,\n`{upper, lower}` limits, or `{fit: \"H7\"}`."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Dimension one or two sketch entities: a length, distance, radius, diameter, angle or ellipse\nhalf-axis, driving the sketch (it adds a parameter) or only measuring (`driven: true`). The\nkind follows from the entities, `type` and where `text_at` is. One undo step.",
  "properties": {
    "driven": {
      "description": "True to place a driven (reference) dimension: it measures and does not constrain. With\n`name`, exposes its measured value as a read-only parameter (#14426). Default: false.",
      "type": "boolean"
    },
    "entities": {
      "$ref": "#/$defs/DimensionEntities",
      "description": "The entities to dimension, one or two."
    },
    "far": {
      "$ref": "#/$defs/FarEntities",
      "description": "Entries of `entities` that are circles or arcs (ids, or a model's circular edge written as\n`entities` writes it) to measure to their far edge, the side that faces\naway from the other entity (#26202): from a line, the distance to the far edge; between\ntwo circles, the far edge of each one named (both: the overall extent); a slot's two caps\nboth named: the slot's overall length. Default: none, the near edges."
    },
    "half_axes": {
      "description": "For an ellipse with type auto: true gives the half-axis `text_at` picks, false the minor\nradius wherever `text_at` is. Default: true.",
      "type": "boolean"
    },
    "if_redundant": {
      "description": "`driven` (any case): when the sketch already determines the dimension, place it as a\ndriven (reference) dimension instead of refusing it; the reply then has `redundant` and\n`determined_by`. Any other text refuses it. Read only when the dimension turns out to be\ndetermined, and not for a driven dimension.",
      "type": "string"
    },
    "name": {
      "description": "Optional read-only parameter name for a driven dimension (e.g. `\"diag\"`, #14426): exposes\nits measured value to downstream features, sketches and expressions.",
      "type": "string"
    },
    "orientation": {
      "description": "With type auto or distance: `aligned`, `horizontal` or `vertical` measures along that\norientation regardless of `text_at`. Any other text is ignored.",
      "type": "string"
    },
    "previous_axis": {
      "description": "For an ellipse with type auto: `major` or `minor`, the half-axis an earlier placement\nchose, kept while `text_at` is near the boundary between them (any case; other text is\nignored).",
      "type": "string"
    },
    "scale_about_origin": {
      "description": "Scale about the sketch origin even when the drawing is free. Default: false. Not read\nfor a driven dimension.",
      "type": "boolean"
    },
    "scale_sketch": {
      "description": "When this is the sketch's first length dimension and nothing in the sketch fixes a size\n(no other driving length dimension, nothing fixed or projected), scale the whole sketch\nto the value instead of distorting it (the reply's `scaled` is the factor). A free\ndrawing uses its own centre. A drawing tied to the origin scales about the origin.\nDefault: false. Not read for a driven dimension.",
      "type": "boolean"
    },
    "sketch": {
      "$ref": "#/$defs/SketchTarget",
      "description": "The sketch (default: the one being edited)."
    },
    "text_at": {
      "$ref": "#/$defs/Point2",
      "description": "Where the dimension's text goes, in sketch coordinates [x, y] (mm): with type auto it also\nchooses what is measured (horizontal or vertical distance, an angle's sector, an ellipse's\nhalf-axis)."
    },
    "text_offset": {
      "$ref": "#/$defs/Point2",
      "description": "Where the dimension's text goes in the form the dimension stores it, relative to the\ndimension (as the Dimension tool's automatic placement sends it): kept as given, so it\nholds when a first dimension scales the sketch. `text_at` still chooses what is measured."
    },
    "tolerance": {
      "$ref": "#/$defs/ToleranceParam",
      "description": "The dimension's tolerance or ISO 286 fit code (RFC 0025): `{plus, minus}` deviations or\n`{upper, lower}` limits in the design's units (degrees for an angle), or `{fit: \"H7\"}`."
    },
    "type": {
      "description": "What to measure, in any case: auto (the default: from the entities and where `text_at`\nis), distance (or aligned), horizontal (or distance_x), vertical (or distance_y), length,\nradius, diameter, major or minor (an ellipse's half-axis), angle, sweep (an arc's angle),\narc_length (arclength), overall_length (a slot's overall length), offset. Other text is no\nknown type: the entities' default measure (a length or a radius), with no choice by\n`text_at`.",
      "type": "string"
    },
    "value": {
      "$ref": "#/$defs/LengthExpr",
      "description": "The dimension's value: a number (in the design's units, or degrees for an angle) or an\nexpression such as `\"width / 2\"` or `\"50 mm\"`; or `name = expression` (also `#name =\nexpression`), which adds the user parameter `name` and dimensions with it (refused when the\nname is taken or reserved; the reply's `defined` names it). Default: what the geometry\nmeasures now. Not read for a driven dimension, which has no value (a definition is refused\nthere)."
    }
  },
  "required": [
    "entities"
  ],
  "title": "SketchDimensionParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.dimension\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` measured ` | ` number ` | Yes | What the dimension measures on the solved sketch, in \`unit\`. | format: ` "double" ` |
| ` param ` | ` string \| null ` | Yes | The parameter that holds the dimension's value (\`d1\`, or the name a \`name = expression\` value defined); null for a driven dimension, which has none. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` type ` | ` string ` | Yes | What the dimension is: \`LinearDimension\`, \`RadialDimension\`, \`DiameterDimension\`, \`AngularDimension\`, \`ArcLengthDimension\` or \`LinearDiameterDimension\`; for a 3D sketch's dimension (#10608), \`length\`, \`distance\`, \`distance\_x\`, \`distance\_y\`, \`distance\_z\`, \`angle\` or \`radius\`. |  |
| ` unit ` | ` string ` | Yes | \`mm\` for a length or \`deg\` for an angle. |  |
| ` axis ` | ` string \| null ` | No | For an ellipse: the half-axis the dimension measures, \`major\` or \`minor\`. |  |
| ` constraint ` | ` string \| null ` | No | For a 3D sketch's dimension (#10608): its constraint id. |  |
| ` created ` | ` not specified ` | No | What the command added to its sketch, \`\{points, curves, constraints, dimensions\}\` (lists of ids): the session adds it to the reply of a sketch command, so the handler leaves it out. |  |
| ` defined ` | ` string \| null ` | No | The user parameter a \`name = expression\` value added. |  |
| ` determined_by ` | ` array \| null ` | No | With \`redundant\`: the constraints that determine it, as "id (Name)". |  |
| ` driven ` | ` boolean \| null ` | No | \`true\` for a driven (reference) dimension, as asked or placed instead of a redundant one. Absent for a driving one. |  |
| ` expression ` | ` string \| null ` | No | The parameter's expression, as the design stores it, in the design's units (a driving dimension only). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` redundant ` | ` boolean \| null ` | No | \`true\` when the sketch already determined the dimension and \`if\_redundant\` was \`driven\`: it was placed as a driven dimension. |  |
| ` scaled ` | ` number \| null ` | No | The factor the whole sketch was scaled by (\`scale\_sketch\`), when it was. | format: ` "double" ` |


### Structure: ` determined_by `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.dimension` returns.",
  "properties": {
    "axis": {
      "description": "For an ellipse: the half-axis the dimension measures, `major` or `minor`.",
      "type": [
        "string",
        "null"
      ]
    },
    "constraint": {
      "description": "For a 3D sketch's dimension (#10608): its constraint id.",
      "type": [
        "string",
        "null"
      ]
    },
    "created": {
      "description": "What the command added to its sketch, `{points, curves, constraints, dimensions}` (lists\nof ids): the session adds it to the reply of a sketch command, so the handler leaves it out."
    },
    "defined": {
      "description": "The user parameter a `name = expression` value added.",
      "type": [
        "string",
        "null"
      ]
    },
    "determined_by": {
      "description": "With `redundant`: the constraints that determine it, as \"id (Name)\".",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "driven": {
      "description": "`true` for a driven (reference) dimension, as asked or placed instead of a redundant one.\nAbsent for a driving one.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "expression": {
      "description": "The parameter's expression, as the design stores it, in the design's units (a driving\ndimension only).",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "measured": {
      "description": "What the dimension measures on the solved sketch, in `unit`.",
      "format": "double",
      "type": "number"
    },
    "param": {
      "description": "The parameter that holds the dimension's value (`d1`, or the name a `name = expression`\nvalue defined); null for a driven dimension, which has none.",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "redundant": {
      "description": "`true` when the sketch already determined the dimension and `if_redundant` was `driven`:\nit was placed as a driven dimension.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "scaled": {
      "description": "The factor the whole sketch was scaled by (`scale_sketch`), when it was.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    },
    "type": {
      "description": "What the dimension is: `LinearDimension`, `RadialDimension`, `DiameterDimension`,\n`AngularDimension`, `ArcLengthDimension` or `LinearDiameterDimension`; for a 3D sketch's\ndimension (#10608), `length`, `distance`, `distance_x`, `distance_y`, `distance_z`,\n`angle` or `radius`.",
      "type": "string"
    },
    "unit": {
      "description": "`mm` for a length or `deg` for an angle.",
      "type": "string"
    }
  },
  "required": [
    "param",
    "type",
    "measured",
    "unit",
    "sketch"
  ],
  "title": "DimensionResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
entities: [refs] (3D sketch geometry too, #10608: a drawn 3D line for its length, two 3D points such as "w1.start" for their distance, with type distance_x / distance_y / distance_z for the run along an axis, two drawn 3D lines for the angle between them, a drawn 3D arc for its radius, or with type diameter or arc_length for that, two points one of them an included model point or a 2D point, a 3D point and a plane (xy / yz / xz, a construction plane's name, or {face: [x,y,z], body?} on a planar model face) for its distance from the plane (keeping the side it is on), a drawn 3D line and a plane for its angle to the plane (0 to 90°); driven and value work as below; a line midpoint is "mid:line_id"; a model edge or vertex, {edge: [x,y,z], body?} or {vertex: [x,y,z], body?}, is projected into the sketch first and measured there: a point against the projected edge measures the distance to it), type?: auto|distance|aligned|offset|horizontal|distance_x|vertical|distance_y|length|radius|diameter|major|minor|angle|sweep|arc_length|overall_length (aligned and offset are distance; sweep: an arc's angle; overall_length: two arc caps, their centre distance plus both radii), orientation?: aligned|horizontal|vertical (with type auto or distance: measure that way wherever text_at is), value?: number or expression (default: current; a bare number is in the design's units, e.g. 2 means 2 in in an inch design; give a unit such as "50 mm" to override), or `name = expression` (e.g. "width = 40"; also `#name = expression`), which adds the user parameter `name` with that expression and dimensions with `name` (refused when the name is taken or reserved; the reply's `defined` names it); text_at?: [x, y]; text_offset?: [x, y], where the text goes in the form the dimension stores it (relative to the dimension, as the Dimension tool's automatic placement sends it): kept as given, where text_at's place would be converted against the sketch as the command leaves it, so it holds when a first dimension scales the sketch; text_at still chooses what is measured. driven?: bool (default false; true places a driven (reference) dimension, which measures, constrains nothing and takes no value); name?: with driven, a read-only parameter that holds the measured value (trimmed; refused when the name is taken or not valid); tolerance?: {plus, minus} or {upper, lower} in the design's units (degrees for an angle), or {fit: "H7"}; refused in a 3D sketch. Two points or a line off the axes: with auto, text_at across from them (between the perpendiculars through them, or a tenth of their distance past) is the distance between them; pulled further past an end, up or down from it horizontal, sideways vertical. Two midpoints: placing text above or below their bounding box measures horizontally, beside it vertically, anywhere else (inside it or past its corners) the distance between them. Two 2D lines: value can also be a signed diameter taper ratio such as 1:10 or -1:10 (diameter change : axial run). An axis, centerline or construction line is the reference in that order, otherwise pick the reference first. Positive turns counterclockwise. For ordinary angles, the angle between them (acute, or 180° − it when the value is nearer that) unless text_at picks a sector. A line and a circle or arc: the distance from the line to its edge (the gap, or how far the edge reaches past a line that cuts it; 0 is tangent); dimension the centre point for the distance to the centre. far?: [refs] of circles or arcs among the entities (an id, or a model edge as entities names it) to measure to their far edge, the side facing away from the other entity (#26202): from a line, the distance to the far edge; from a point, the distance to the far edge, across the centre; between two circles, the far edge of each one named (both: the overall extent, centre distance plus both radii); a slot's two caps both named: its overall length. A point and a circle or arc: the distance from the point to its edge (or how far within it a point inside lies), along the radius through the point, or along x or y with type horizontal or vertical (to its leftmost or rightmost point, or its lowest or highest: the one on the point's side of the centre, with far the other one); with auto, text_at chooses as for two points. Two circles or arcs: the gap between their edges (or how far they overlap when they cross, or the narrowest gap between them when one lies inside the other), or the centre-to-centre distance when they are the two caps of a slot; along the line through their centres, or along x or y with type horizontal or vertical (between their leftmost and rightmost points, or their lowest and highest, with the same edges); with auto, text_at chooses as for two points, the circles' reach (their centres and measured edges) standing for the points: across from it aligned, pulled past an end up or down horizontal, sideways vertical. An ellipse: a half-axis, the distance from the centre to an axis end (major or minor; with auto, text_at pulled across the major axis gives the major half-axis, pulled out past an end of it the minor one, the minor without text_at; previous_axis?: major|minor, the half-axis an earlier placement chose, kept while text_at is near the boundary between them; the reply's axis names the one chosen; with auto, when a driving dimension already holds one half-axis (or its whole axis), the other one, wherever text_at is; without its major axis line the major half-axis goes to the ellipse's own major end, without its minor axis line the minor half-axis is the minor radius); any other type, radius among them, the minor radius; an ellipse's axis line with auto: its length, the whole axis, wherever text_at is; half_axes?: bool (default true; false: with auto, the minor radius wherever text_at is, as before half-axes, which the Dimension tool sends with Draw ellipses with their axes off). An arc and one of its end points: the arc's length (type arc_length does it from the arc alone). A dimension the sketch already determines is refused (naming what determines it); if_redundant?: "driven" places it as a driven (reference) dimension instead. scale_sketch?: bool (the dimension tool sends the Sketch preference, on by default): when this is the sketch's first length dimension and nothing in the sketch fixes a size (no other driving length dimension, nothing fixed or projected), the whole sketch scales to the value instead of distorting: about the origin when the drawing is tied to it (joined to the origin, or constrained to a sketch axis), otherwise about the middle of the drawing, so it stays where it was drawn (#11043); scale_about_origin?: bool (default false; the dimension tool sends the Sketch preference) scales about the origin always, as before #11043. Returns measured in unit (mm or deg); param: the parameter that holds the value (for a driven dimension, its name, or null); driven: true for a driven dimension; type; expression: a driving dimension's value as stored; scaled: the factor when the sketch was scaled; axis: an ellipse's half-axis; defined; redundant: true when if_redundant placed it as driven, and in a 2D sketch determined_by: the constraints that determine it, as "id (Name)"; constraint: a 3D sketch dimension's id; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "dimension",
  "id": "sketch.dimension",
  "label": "Sketch Dimension",
  "panel": "CREATE",
  "params": "entities: [refs] (3D sketch geometry too, #10608: a drawn 3D line for its length, two 3D points such as \"w1.start\" for their distance, with type distance_x / distance_y / distance_z for the run along an axis, two drawn 3D lines for the angle between them, a drawn 3D arc for its radius, or with type diameter or arc_length for that, two points one of them an included model point or a 2D point, a 3D point and a plane (xy / yz / xz, a construction plane's name, or {face: [x,y,z], body?} on a planar model face) for its distance from the plane (keeping the side it is on), a drawn 3D line and a plane for its angle to the plane (0 to 90°); driven and value work as below; a line midpoint is \"mid:line_id\"; a model edge or vertex, {edge: [x,y,z], body?} or {vertex: [x,y,z], body?}, is projected into the sketch first and measured there: a point against the projected edge measures the distance to it), type?: auto|distance|aligned|offset|horizontal|distance_x|vertical|distance_y|length|radius|diameter|major|minor|angle|sweep|arc_length|overall_length (aligned and offset are distance; sweep: an arc's angle; overall_length: two arc caps, their centre distance plus both radii), orientation?: aligned|horizontal|vertical (with type auto or distance: measure that way wherever text_at is), value?: number or expression (default: current; a bare number is in the design's units, e.g. 2 means 2 in in an inch design; give a unit such as \"50 mm\" to override), or `name = expression` (e.g. \"width = 40\"; also `#name = expression`), which adds the user parameter `name` with that expression and dimensions with `name` (refused when the name is taken or reserved; the reply's `defined` names it); text_at?: [x, y]; text_offset?: [x, y], where the text goes in the form the dimension stores it (relative to the dimension, as the Dimension tool's automatic placement sends it): kept as given, where text_at's place would be converted against the sketch as the command leaves it, so it holds when a first dimension scales the sketch; text_at still chooses what is measured. driven?: bool (default false; true places a driven (reference) dimension, which measures, constrains nothing and takes no value); name?: with driven, a read-only parameter that holds the measured value (trimmed; refused when the name is taken or not valid); tolerance?: {plus, minus} or {upper, lower} in the design's units (degrees for an angle), or {fit: \"H7\"}; refused in a 3D sketch. Two points or a line off the axes: with auto, text_at across from them (between the perpendiculars through them, or a tenth of their distance past) is the distance between them; pulled further past an end, up or down from it horizontal, sideways vertical. Two midpoints: placing text above or below their bounding box measures horizontally, beside it vertically, anywhere else (inside it or past its corners) the distance between them. Two 2D lines: value can also be a signed diameter taper ratio such as 1:10 or -1:10 (diameter change : axial run). An axis, centerline or construction line is the reference in that order, otherwise pick the reference first. Positive turns counterclockwise. For ordinary angles, the angle between them (acute, or 180° − it when the value is nearer that) unless text_at picks a sector. A line and a circle or arc: the distance from the line to its edge (the gap, or how far the edge reaches past a line that cuts it; 0 is tangent); dimension the centre point for the distance to the centre. far?: [refs] of circles or arcs among the entities (an id, or a model edge as entities names it) to measure to their far edge, the side facing away from the other entity (#26202): from a line, the distance to the far edge; from a point, the distance to the far edge, across the centre; between two circles, the far edge of each one named (both: the overall extent, centre distance plus both radii); a slot's two caps both named: its overall length. A point and a circle or arc: the distance from the point to its edge (or how far within it a point inside lies), along the radius through the point, or along x or y with type horizontal or vertical (to its leftmost or rightmost point, or its lowest or highest: the one on the point's side of the centre, with far the other one); with auto, text_at chooses as for two points. Two circles or arcs: the gap between their edges (or how far they overlap when they cross, or the narrowest gap between them when one lies inside the other), or the centre-to-centre distance when they are the two caps of a slot; along the line through their centres, or along x or y with type horizontal or vertical (between their leftmost and rightmost points, or their lowest and highest, with the same edges); with auto, text_at chooses as for two points, the circles' reach (their centres and measured edges) standing for the points: across from it aligned, pulled past an end up or down horizontal, sideways vertical. An ellipse: a half-axis, the distance from the centre to an axis end (major or minor; with auto, text_at pulled across the major axis gives the major half-axis, pulled out past an end of it the minor one, the minor without text_at; previous_axis?: major|minor, the half-axis an earlier placement chose, kept while text_at is near the boundary between them; the reply's axis names the one chosen; with auto, when a driving dimension already holds one half-axis (or its whole axis), the other one, wherever text_at is; without its major axis line the major half-axis goes to the ellipse's own major end, without its minor axis line the minor half-axis is the minor radius); any other type, radius among them, the minor radius; an ellipse's axis line with auto: its length, the whole axis, wherever text_at is; half_axes?: bool (default true; false: with auto, the minor radius wherever text_at is, as before half-axes, which the Dimension tool sends with Draw ellipses with their axes off). An arc and one of its end points: the arc's length (type arc_length does it from the arc alone). A dimension the sketch already determines is refused (naming what determines it); if_redundant?: \"driven\" places it as a driven (reference) dimension instead. scale_sketch?: bool (the dimension tool sends the Sketch preference, on by default): when this is the sketch's first length dimension and nothing in the sketch fixes a size (no other driving length dimension, nothing fixed or projected), the whole sketch scales to the value instead of distorting: about the origin when the drawing is tied to it (joined to the origin, or constrained to a sketch axis), otherwise about the middle of the drawing, so it stays where it was drawn (#11043); scale_about_origin?: bool (default false; the dimension tool sends the Sketch preference) scales about the origin always, as before #11043. Returns measured in unit (mm or deg); param: the parameter that holds the value (for a driven dimension, its name, or null); driven: true for a driven dimension; type; expression: a driving dimension's value as stored; scaled: the factor when the sketch was scaled; axis: an ellipse's half-axis; defined; redundant: true when if_redundant placed it as driven, and in a 2D sketch determined_by: the constraints that determine it, as \"id (Name)\"; constraint: a 3D sketch dimension's id; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
  "ribbon": [
    {
      "group": "Measure",
      "in_menu": false,
      "label": "Dimension",
      "tab": "Annotate"
    },
    {
      "group": "Constrain",
      "in_menu": false,
      "label": "Dimension",
      "tab": "Sketch"
    }
  ],
  "shortcut": "D",
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | metadata changed | input: modified |
| 0.57.0 | metadata changed | input: modified |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | input: modified |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
