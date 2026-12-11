{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.dimension.add",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.dimension.add.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.dimension.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.dimension.add.json)

## Input JSON Schema

What \`drawing.dimension.add\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` KindParam `](#input-json-schema-type-kindparam) | Yes |  |  |
| ` view ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes |  |  |
| ` decimals ` | ` integer ` | No | 0 to 6. | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |
| ` dry_run ` | ` boolean ` | No | True to answer what it would add, adding nothing: no id is taken and no undo step made. Default: false. |  |
| ` line_through_mm ` | [` Point2 `](#input-json-schema-type-point2) | No | A point its dimension line, arc or leader passes through, as \`text\_to\_mm\` and as edit's drag takes it: it sets \`offset\_mm\`, or a radial one's \`text\`. |  |
| ` offset_mm ` | ` number ` | No | The dimension line's distance on paper from what it measures, in millimetres; the sign says on which side. | format: ` "double" ` |
| ` override_text ` | ` string ` | No | Shown instead of the number, which is still worked out. |  |
| ` text ` | ` not specified ` | No | \`centred\` on the dimension line (the default), or \`\{at: \[x, y\]\}\` on paper from the view's centre. |  |
| ` text_to_mm ` | [` Point2 `](#input-json-schema-type-point2) | No | Where its text's centre goes, in paper mm from the sheet's lower-left corner, as edit's drag takes it: it sets \`offset\_mm\` and \`text\`, so the Dimension tool places a new one where the pointer is. |  |
| ` tolerance ` | [` ToleranceParam `](#input-json-schema-type-toleranceparam) | No | Tolerance or ISO 286 fit code: \`\{plus, minus\}\` deviations, \`\{upper, lower\}\` limits (in the drawing's units, or degrees for an angle), or \`\{fit: "H7"\}\`. |  |


### Referenced types

#### Input JSON Schema type DrawingDimensionCorner

` array ` of (` number `) \| ` object `

A corner: a point \[x, y, z\] in the design's frame, or \{point\}, \{edges: \[2 to 16 edges that meet there\]\}, \{centre: an edge that is a circle or an arc\} for its centre (a hole's), or \{intersection: \{a, b\}\} for the virtual sharp where two lines meet (each line \{edge: an edge\} or \{axis: a cylinder or cone face\}, with its own path?), with path? as an edge's.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingDimensionEdge

` array ` of (` number `) \| ` object `

An edge: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingDimensionFace

` array ` of (` number `) \| ` object `

A face: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's faces as the model lists them), with path? as an edge's.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingViewId

` string `

A view's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type FitToleranceParam

` object `

An ISO 286 fit code, e.g. \`"H7"\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fit ` | ` string ` | Yes |  |  |


#### Input JSON Schema type KindParam

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

What a dimension measures, as \`drawing.dimension.add\` takes it: the saved record's kinds, with picks for its names.

- ` oneOf 1 ` — ` object `: The distance between two corners.
    - ` linear ` — ` object ` (required in this object)
        - ` a ` — [` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner) (required in this object)
        - ` b ` — [` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner) (required in this object)
        - ` direction ` — ` not specified `: \`aligned\` (the default), \`horizontal\`, \`vertical\` or \`\{along: \[x, y\]\}\` on the view.
        - ` reading ` — ` string `: \`projected\` (the default) or \`true\` (measured aligned).
- ` oneOf 2 ` — ` object `: A straight edge's length, or the length of the line a round edge the view sees edge-on draws.
    - ` length ` — ` object ` (required in this object)
        - ` direction ` — ` any `
        - ` edge ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)
        - ` reading ` — ` string `
- ` oneOf 3 ` — ` object `: The angle between two edges' lines (straight edges, or round edges the view sees edge-on).
    - ` angle ` — ` object ` (required in this object)
        - ` a ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)
        - ` b ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)
        - ` other_side ` — ` boolean `: π minus the smaller angle. default: ` false `
        - ` reading ` — ` string `
- ` oneOf 4 ` — ` object `: A circle's or an arc's radius, on a view that sees it face on.
    - ` radial ` — ` object ` (required in this object)
        - ` diameter ` — ` boolean `: Its diameter instead. By default, for a whole circle or an arc of half a turn or more.
        - ` edge ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)
- ` oneOf 5 ` — ` object `: A whole cylinder's diameter between its two silhouettes, on a view that doesn't look along its axis.
    - ` cylinder ` — ` object ` (required in this object)
        - ` face ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object): A face on the cylinder.
- ` oneOf 6 ` — ` object `: A sphere's size, on any view: SØ when the body's faces on it are the whole sphere, else SR on the arc of its outline in the view that is on them.
    - ` sphere ` — ` object ` (required in this object)
        - ` face ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object): A face on the sphere.
- ` oneOf 7 ` — ` object `: A cone's included angle between its two silhouettes, on a view that doesn't look along its axis; foreshortened unless the view's plane holds the axis.
    - ` cone ` — ` object ` (required in this object)
        - ` face ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object): A face on the cone.
- ` oneOf 8 ` — ` object `: The distance between a silhouette of one cylinder and a silhouette of another, as the view shows them; two of one cylinder make its \`cylinder\` dimension.
    - ` silhouettes ` — ` object ` (required in this object)
        - ` a ` — [` SilhouetteParam `](#input-json-schema-type-silhouetteparam) (required in this object)
        - ` b ` — [` SilhouetteParam `](#input-json-schema-type-silhouetteparam) (required in this object)
        - ` direction ` — ` not specified `: As a linear dimension's; \`aligned\` (the default) is square to the silhouettes.
- ` oneOf 9 ` — ` object `: The distance between two flat, parallel faces seen edge-on, or to the tangent of an outside cylinder or sphere.
    - ` faces ` — ` object ` (required in this object)
        - ` a ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object)
        - ` b ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object)
        - ` direction ` — ` not specified `: As a linear dimension's; \`aligned\` (the default) is square to the faces.
- ` oneOf 10 ` — ` object `: A body's full width or height in the view, saved as a \`faces\` dimension between the flat faces or cylinder or sphere tangents that bound it. If one whole cylinder or circle bounds both sides, its diameter gives the overall size.
    - ` overall ` — ` object ` (required in this object)
        - ` body ` — ` string ` (required in this object): The body's name.
        - ` direction ` — [` OverallAxis `](#input-json-schema-type-overallaxis): \`horizontal\` (its width, the default) or \`vertical\` (its height).
        - ` path ` — ` array ` of (` integer `): The ids of the occurrences its body is placed through, from the top.
            - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `
- ` oneOf 11 ` — ` object `: The distances from each point to the next, in order along one line as the view shows them.
    - ` chain ` — ` object ` (required in this object)
        - ` direction ` — ` not specified `: As a linear dimension's; \`aligned\` (the default) is from the first point to the last.
        - ` points ` — ` array ` of ([` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner)) (required in this object): 3 to 64 corners.
            - ` Array item ` — [` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner)
- ` oneOf 12 ` — ` object `: The distances from one origin to each target, in any order, along one line as the view shows them: a dimension each, stacked.
    - ` baseline ` — ` object ` (required in this object)
        - ` direction ` — ` not specified `: As a linear dimension's; \`aligned\` (the default) is from the origin to the last target.
        - ` origin ` — [` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner) (required in this object): A corner or a hole's centre to measure from.
        - ` targets ` — ` array ` of ([` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner)) (required in this object): 2 to 64 corners.
            - ` Array item ` — [` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner)
- ` oneOf 13 ` — ` object `: A baseline set's distances, each shown at the end of a leader from its target, the origin's as 0.
    - ` ordinate ` — ` object ` (required in this object)
        - ` direction ` — ` not specified `: As a linear dimension's; \`aligned\` (the default) is from the origin to the last target.
        - ` origin ` — [` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner) (required in this object): A corner or a hole's centre to measure from.
        - ` targets ` — ` array ` of ([` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner)) (required in this object): 1 to 64 corners.
            - ` Array item ` — [` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner)

#### Input JSON Schema type LimitsToleranceParam

` object `

Absolute upper and lower limits, in the drawing's units (degrees for an angle).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` lower ` | ` number ` | Yes |  | format: ` "double" ` |
| ` upper ` | ` number ` | Yes |  | format: ` "double" ` |


#### Input JSON Schema type OverallAxis

` string `

Which of a view's two directions an overall dimension measures. enum: ` ["horizontal", "vertical"] `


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

#### Input JSON Schema type SilhouetteParam

` object `

One of a cylinder's silhouettes to measure from: a face on the cylinder, and which silhouette.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) | Yes |  |  |
| ` side ` | ` string ` | Yes | \`near\` (the one nearer the other cylinder on the view) or \`far\`. |  |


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
    "DrawingDimensionCorner": {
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
      "description": "A corner: a point [x, y, z] in the design's frame, or {point}, {edges: [2 to 16 edges that meet there]}, {centre: an edge that is a circle or an arc} for its centre (a hole's), or {intersection: {a, b}} for the virtual sharp where two lines meet (each line {edge: an edge} or {axis: a cylinder or cone face}, with its own path?), with path? as an edge's."
    },
    "DrawingDimensionEdge": {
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
    },
    "DrawingDimensionFace": {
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
    },
    "DrawingViewId": {
      "description": "A view's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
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
    "KindParam": {
      "description": "What a dimension measures, as `drawing.dimension.add` takes it: the saved record's kinds, with\npicks for its names.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "The distance between two corners.",
          "properties": {
            "linear": {
              "additionalProperties": false,
              "properties": {
                "a": {
                  "$ref": "#/$defs/DrawingDimensionCorner"
                },
                "b": {
                  "$ref": "#/$defs/DrawingDimensionCorner"
                },
                "direction": {
                  "description": "`aligned` (the default), `horizontal`, `vertical` or `{along: [x, y]}` on the view."
                },
                "reading": {
                  "description": "`projected` (the default) or `true` (measured aligned).",
                  "type": "string"
                }
              },
              "required": [
                "a",
                "b"
              ],
              "type": "object"
            }
          },
          "required": [
            "linear"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A straight edge's length, or the length of the line a round edge the view sees edge-on draws.",
          "properties": {
            "length": {
              "additionalProperties": false,
              "properties": {
                "direction": true,
                "edge": {
                  "$ref": "#/$defs/DrawingDimensionEdge"
                },
                "reading": {
                  "type": "string"
                }
              },
              "required": [
                "edge"
              ],
              "type": "object"
            }
          },
          "required": [
            "length"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The angle between two edges' lines (straight edges, or round edges the view sees edge-on).",
          "properties": {
            "angle": {
              "additionalProperties": false,
              "properties": {
                "a": {
                  "$ref": "#/$defs/DrawingDimensionEdge"
                },
                "b": {
                  "$ref": "#/$defs/DrawingDimensionEdge"
                },
                "other_side": {
                  "default": false,
                  "description": "π minus the smaller angle.",
                  "type": "boolean"
                },
                "reading": {
                  "type": "string"
                }
              },
              "required": [
                "a",
                "b"
              ],
              "type": "object"
            }
          },
          "required": [
            "angle"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A circle's or an arc's radius, on a view that sees it face on.",
          "properties": {
            "radial": {
              "additionalProperties": false,
              "properties": {
                "diameter": {
                  "description": "Its diameter instead. By default, for a whole circle or an arc of half a turn or more.",
                  "type": "boolean"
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
            "radial"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A whole cylinder's diameter between its two silhouettes, on a view that doesn't look along\nits axis.",
          "properties": {
            "cylinder": {
              "additionalProperties": false,
              "properties": {
                "face": {
                  "$ref": "#/$defs/DrawingDimensionFace",
                  "description": "A face on the cylinder."
                }
              },
              "required": [
                "face"
              ],
              "type": "object"
            }
          },
          "required": [
            "cylinder"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A sphere's size, on any view: SØ when the body's faces on it are the whole sphere, else SR\non the arc of its outline in the view that is on them.",
          "properties": {
            "sphere": {
              "additionalProperties": false,
              "properties": {
                "face": {
                  "$ref": "#/$defs/DrawingDimensionFace",
                  "description": "A face on the sphere."
                }
              },
              "required": [
                "face"
              ],
              "type": "object"
            }
          },
          "required": [
            "sphere"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A cone's included angle between its two silhouettes, on a view that doesn't look along its\naxis; foreshortened unless the view's plane holds the axis.",
          "properties": {
            "cone": {
              "additionalProperties": false,
              "properties": {
                "face": {
                  "$ref": "#/$defs/DrawingDimensionFace",
                  "description": "A face on the cone."
                }
              },
              "required": [
                "face"
              ],
              "type": "object"
            }
          },
          "required": [
            "cone"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The distance between a silhouette of one cylinder and a silhouette of another, as the view\nshows them; two of one cylinder make its `cylinder` dimension.",
          "properties": {
            "silhouettes": {
              "additionalProperties": false,
              "properties": {
                "a": {
                  "$ref": "#/$defs/SilhouetteParam"
                },
                "b": {
                  "$ref": "#/$defs/SilhouetteParam"
                },
                "direction": {
                  "description": "As a linear dimension's; `aligned` (the default) is square to the silhouettes."
                }
              },
              "required": [
                "a",
                "b"
              ],
              "type": "object"
            }
          },
          "required": [
            "silhouettes"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The distance between two flat, parallel faces seen edge-on, or to the tangent of an outside\ncylinder or sphere.",
          "properties": {
            "faces": {
              "additionalProperties": false,
              "properties": {
                "a": {
                  "$ref": "#/$defs/DrawingDimensionFace"
                },
                "b": {
                  "$ref": "#/$defs/DrawingDimensionFace"
                },
                "direction": {
                  "description": "As a linear dimension's; `aligned` (the default) is square to the faces."
                }
              },
              "required": [
                "a",
                "b"
              ],
              "type": "object"
            }
          },
          "required": [
            "faces"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A body's full width or height in the view, saved as a `faces` dimension between the flat\nfaces or cylinder or sphere tangents that bound it. If one whole cylinder or circle bounds\nboth sides, its diameter gives the overall size.",
          "properties": {
            "overall": {
              "additionalProperties": false,
              "properties": {
                "body": {
                  "description": "The body's name.",
                  "type": "string"
                },
                "direction": {
                  "$ref": "#/$defs/OverallAxis",
                  "description": "`horizontal` (its width, the default) or `vertical` (its height)."
                },
                "path": {
                  "description": "The ids of the occurrences its body is placed through, from the top.",
                  "items": {
                    "format": "uint64",
                    "minimum": 0,
                    "type": "integer"
                  },
                  "type": "array"
                }
              },
              "required": [
                "body"
              ],
              "type": "object"
            }
          },
          "required": [
            "overall"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The distances from each point to the next, in order along one line as the view shows them.",
          "properties": {
            "chain": {
              "additionalProperties": false,
              "properties": {
                "direction": {
                  "description": "As a linear dimension's; `aligned` (the default) is from the first point to the last."
                },
                "points": {
                  "description": "3 to 64 corners.",
                  "items": {
                    "$ref": "#/$defs/DrawingDimensionCorner"
                  },
                  "type": "array"
                }
              },
              "required": [
                "points"
              ],
              "type": "object"
            }
          },
          "required": [
            "chain"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The distances from one origin to each target, in any order, along one line as the view shows\nthem: a dimension each, stacked.",
          "properties": {
            "baseline": {
              "additionalProperties": false,
              "properties": {
                "direction": {
                  "description": "As a linear dimension's; `aligned` (the default) is from the origin to the last target."
                },
                "origin": {
                  "$ref": "#/$defs/DrawingDimensionCorner",
                  "description": "A corner or a hole's centre to measure from."
                },
                "targets": {
                  "description": "2 to 64 corners.",
                  "items": {
                    "$ref": "#/$defs/DrawingDimensionCorner"
                  },
                  "type": "array"
                }
              },
              "required": [
                "origin",
                "targets"
              ],
              "type": "object"
            }
          },
          "required": [
            "baseline"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A baseline set's distances, each shown at the end of a leader from its target, the origin's\nas 0.",
          "properties": {
            "ordinate": {
              "additionalProperties": false,
              "properties": {
                "direction": {
                  "description": "As a linear dimension's; `aligned` (the default) is from the origin to the last target."
                },
                "origin": {
                  "$ref": "#/$defs/DrawingDimensionCorner",
                  "description": "A corner or a hole's centre to measure from."
                },
                "targets": {
                  "description": "1 to 64 corners.",
                  "items": {
                    "$ref": "#/$defs/DrawingDimensionCorner"
                  },
                  "type": "array"
                }
              },
              "required": [
                "origin",
                "targets"
              ],
              "type": "object"
            }
          },
          "required": [
            "ordinate"
          ],
          "type": "object"
        }
      ]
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
    "OverallAxis": {
      "description": "Which of a view's two directions an overall dimension measures.",
      "enum": [
        "horizontal",
        "vertical"
      ],
      "type": "string"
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
    "SilhouetteParam": {
      "additionalProperties": false,
      "description": "One of a cylinder's silhouettes to measure from: a face on the cylinder, and which silhouette.",
      "properties": {
        "face": {
          "$ref": "#/$defs/DrawingDimensionFace"
        },
        "side": {
          "description": "`near` (the one nearer the other cylinder on the view) or `far`.",
          "type": "string"
        }
      },
      "required": [
        "face",
        "side"
      ],
      "type": "object"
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
  "description": "What `drawing.dimension.add` takes.",
  "properties": {
    "decimals": {
      "description": "0 to 6.",
      "format": "uint8",
      "maximum": 255,
      "minimum": 0,
      "type": "integer"
    },
    "dry_run": {
      "description": "True to answer what it would add, adding nothing: no id is taken and no undo step made.\nDefault: false.",
      "type": "boolean"
    },
    "kind": {
      "$ref": "#/$defs/KindParam"
    },
    "line_through_mm": {
      "$ref": "#/$defs/Point2",
      "description": "A point its dimension line, arc or leader passes through, as `text_to_mm` and as edit's drag\ntakes it: it sets `offset_mm`, or a radial one's `text`."
    },
    "offset_mm": {
      "description": "The dimension line's distance on paper from what it measures, in millimetres; the sign says\non which side.",
      "format": "double",
      "type": "number"
    },
    "override_text": {
      "description": "Shown instead of the number, which is still worked out.",
      "type": "string"
    },
    "text": {
      "description": "`centred` on the dimension line (the default), or `{at: [x, y]}` on paper from the view's\ncentre."
    },
    "text_to_mm": {
      "$ref": "#/$defs/Point2",
      "description": "Where its text's centre goes, in paper mm from the sheet's lower-left corner, as edit's drag\ntakes it: it sets `offset_mm` and `text`, so the Dimension tool places a new one where the\npointer is."
    },
    "tolerance": {
      "$ref": "#/$defs/ToleranceParam",
      "description": "Tolerance or ISO 286 fit code: `{plus, minus}` deviations, `{upper, lower}` limits (in the\ndrawing's units, or degrees for an angle), or `{fit: \"H7\"}`."
    },
    "view": {
      "$ref": "#/$defs/DrawingViewId"
    }
  },
  "required": [
    "view",
    "kind"
  ],
  "title": "AddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A dimension as the model has it now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimension ` | ` string ` | Yes |  |  |
| ` exact ` | ` boolean ` | Yes | Every name it measures was found by exact history. |  |
| ` record ` | ` not specified ` | Yes | The record, as the drawing saves it. |  |
| ` status ` | ` string ` | Yes | \`ok\`, \`overridden\`, \`ambiguous\`, \`suppressed\`, \`failed\`, \`lost\` or \`unmeasurable\`. |  |
| ` view ` | ` string ` | Yes |  |  |
| ` candidates ` | ` array ` of ([` CandidateResult `](#output-json-schema-type-candidateresult)) | No | What its name finds when ambiguous, or the leads when lost: never taken but by a repair. |  |
| ` dry_run ` | ` boolean ` | No | \`true\` for a dry run of \`drawing.dimension.add\`, which added nothing; left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` foreshortened ` | ` boolean \| null ` | No | Whether a measured line leaves the view's plane, so the view shows it shorter. |  |
| ` last_good ` | ` number \| null ` | No | When it has no value now: the last one it read, kept when the design is saved, as \`value\` gives it. | format: ` "double" ` |
| ` layout ` | [` DimensionLayoutResult `](#output-json-schema-type-dimensionlayoutresult) \| ` null ` | No | Where it sits on its view's sheet now, the model read as it is now; none when it isn't drawn. |  |
| ` layout_why ` | ` string \| null ` | No | Why it has no layout, or no box for its text, when \`status\` doesn't already say it. |  |
| ` measured_text ` | ` string \| null ` | No | Its measured number as it reads with no text of its own, whenever it is measured: what a dimension whose text hides it would show again. |  |
| ` members ` | ` array ` of ([` MemberResult `](#output-json-schema-type-memberresult)) | No | A chain's members, from its first point to its last, or a set's, one for each target in its order. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` text ` | ` string \| null ` | No | What it shows: its text with \`\{value\}\` filled in, else the number in the drawing's units; none for a chain or a set, which show their members'. |  |
| ` value ` | ` number \| null ` | No | What it reads: model millimetres, or degrees for an angle; a chain's overall, how far a set's farthest target is. | format: ` "double" ` |
| ` warnings ` | ` array ` of (` string `) | No | What to know about it: a view edited since to leave out what it points at. |  |
| ` why ` | ` string \| null ` | No | Why it failed, is lost or is unmeasurable. |  |


### Structure: ` candidates `

- ` Array item ` — [` CandidateResult `](#output-json-schema-type-candidateresult)

### Structure: ` layout `

- ` anyOf 1 ` — [` DimensionLayoutResult `](#output-json-schema-type-dimensionlayoutresult)
- ` anyOf 2 ` — ` null `

### Structure: ` members `

- ` Array item ` — [` MemberResult `](#output-json-schema-type-memberresult)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ArrowResult

` object `

An arrowhead of a dimension on its sheet.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` points ` | ` array ` of (` number `) | Yes | The unit direction it points in. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` tip ` | ` array ` of (` number `) | Yes | Its tip: paper millimetres from the sheet's lower-left corner. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CandidateResult

` object ` \| ` object ` \| ` object `

One of the things an ambiguous reference's name finds, or a lead a lost one lists: as it stands, a repair's pick.

- ` oneOf 1 ` — ` object `: An edge, as \`\{body, index\}\` names it.
    - ` edge ` — ` object ` (required in this object)
        - ` body ` — ` string ` (required in this object)
        - ` index ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 2 ` — ` object `: A point where the named edges meet, in the design's frame.
    - ` corner ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 3 ` — ` object `: A face, as \`\{body, index\}\` names it.
    - ` face ` — ` object ` (required in this object)
        - ` body ` — ` string ` (required in this object)
        - ` index ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.

#### Output JSON Schema type DimensionLayoutResult

` object `

Where a dimension's parts sit on its view's sheet, in paper millimetres from the sheet's lower-left corner (the frame of \`drawing.scene\`): its lines as laid out, before an arrowhead stops one at its base. The ink, a descender included, is in \`drawing.scene\`'s \`objects\[\].bounds\_mm\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` arrows ` | ` array ` of ([` ArrowResult `](#output-json-schema-type-arrowresult)) | Yes |  |  |
| ` dimension_lines ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Lines and arcs from arrow tip to arrow tip, with any run-on to a text outside. |  |
| ` extension_lines ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Each from near what it measures to past the dimension line; a chain's shared one once. |  |
| ` text_boxes ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Each set text's box, as the arrows fit by (its cap height and measured width): start and end on the line's side, then end and start on the far side, so it reads from its first corner to its second. A chain has one for each member, from its first point. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MemberResult

` object `

One of a chain's or a set's members as the model has it now.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` text ` | ` string ` | Yes |  |  |
| ` value ` | ` number ` | Yes | Model millimetres: an ordinate set's negative for a target before its origin. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ArrowResult": {
      "description": "An arrowhead of a dimension on its sheet.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "points": {
          "description": "The unit direction it points in.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "tip": {
          "description": "Its tip: paper millimetres from the sheet's lower-left corner.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "tip",
        "points"
      ],
      "type": "object"
    },
    "CandidateResult": {
      "description": "One of the things an ambiguous reference's name finds, or a lead a lost one lists: as it stands,\na repair's pick.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "An edge, as `{body, index}` names it.",
          "properties": {
            "edge": {
              "properties": {
                "body": {
                  "type": "string"
                },
                "index": {
                  "format": "uint",
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "body",
                "index"
              ],
              "type": "object"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A point where the named edges meet, in the design's frame.",
          "properties": {
            "corner": {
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
            }
          },
          "required": [
            "corner"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A face, as `{body, index}` names it.",
          "properties": {
            "face": {
              "properties": {
                "body": {
                  "type": "string"
                },
                "index": {
                  "format": "uint",
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "body",
                "index"
              ],
              "type": "object"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        }
      ]
    },
    "DimensionLayoutResult": {
      "description": "Where a dimension's parts sit on its view's sheet, in paper millimetres from the sheet's lower-left\ncorner (the frame of `drawing.scene`): its lines as laid out, before an arrowhead stops one at its\nbase. The ink, a descender included, is in `drawing.scene`'s `objects[].bounds_mm`.",
      "properties": {
        "arrows": {
          "items": {
            "$ref": "#/$defs/ArrowResult"
          },
          "type": "array"
        },
        "dimension_lines": {
          "description": "Lines and arcs from arrow tip to arrow tip, with any run-on to a text outside.",
          "items": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "type": "array"
          },
          "type": "array"
        },
        "extension_lines": {
          "description": "Each from near what it measures to past the dimension line; a chain's shared one once.",
          "items": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "type": "array"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "text_boxes": {
          "description": "Each set text's box, as the arrows fit by (its cap height and measured width): start and end on\nthe line's side, then end and start on the far side, so it reads from its first corner to its\nsecond. A chain has one for each member, from its first point.",
          "items": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "maxItems": 4,
            "minItems": 4,
            "type": "array"
          },
          "type": "array"
        }
      },
      "required": [
        "extension_lines",
        "dimension_lines",
        "arrows",
        "text_boxes"
      ],
      "type": "object"
    },
    "MemberResult": {
      "description": "One of a chain's or a set's members as the model has it now.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "text": {
          "type": "string"
        },
        "value": {
          "description": "Model millimetres: an ordinate set's negative for a target before its origin.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value",
        "text"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A dimension as the model has it now.",
  "properties": {
    "candidates": {
      "description": "What its name finds when ambiguous, or the leads when lost: never taken but by a repair.",
      "items": {
        "$ref": "#/$defs/CandidateResult"
      },
      "type": "array"
    },
    "dimension": {
      "type": "string"
    },
    "dry_run": {
      "description": "`true` for a dry run of `drawing.dimension.add`, which added nothing; left out otherwise.",
      "type": "boolean"
    },
    "exact": {
      "description": "Every name it measures was found by exact history.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "foreshortened": {
      "description": "Whether a measured line leaves the view's plane, so the view shows it shorter.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "last_good": {
      "description": "When it has no value now: the last one it read, kept when the design is saved, as `value` gives it.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "layout": {
      "anyOf": [
        {
          "$ref": "#/$defs/DimensionLayoutResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where it sits on its view's sheet now, the model read as it is now; none when it isn't drawn."
    },
    "layout_why": {
      "description": "Why it has no layout, or no box for its text, when `status` doesn't already say it.",
      "type": [
        "string",
        "null"
      ]
    },
    "measured_text": {
      "description": "Its measured number as it reads with no text of its own, whenever it is measured: what a\ndimension whose text hides it would show again.",
      "type": [
        "string",
        "null"
      ]
    },
    "members": {
      "description": "A chain's members, from its first point to its last, or a set's, one for each target in its order.",
      "items": {
        "$ref": "#/$defs/MemberResult"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "record": {
      "description": "The record, as the drawing saves it."
    },
    "status": {
      "description": "`ok`, `overridden`, `ambiguous`, `suppressed`, `failed`, `lost` or `unmeasurable`.",
      "type": "string"
    },
    "text": {
      "description": "What it shows: its text with `{value}` filled in, else the number in the drawing's units;\nnone for a chain or a set, which show their members'.",
      "type": [
        "string",
        "null"
      ]
    },
    "value": {
      "description": "What it reads: model millimetres, or degrees for an angle; a chain's overall, how far a set's farthest target is.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "view": {
      "type": "string"
    },
    "warnings": {
      "description": "What to know about it: a view edited since to leave out what it points at.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "why": {
      "description": "Why it failed, is lost or is unmeasurable.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "dimension",
    "view",
    "record",
    "status",
    "exact"
  ],
  "title": "DimensionResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: a saved view's id; kind: {linear: {a, b: corners, direction?: aligned (default), horizontal, vertical or {along: [x, y]}, reading?: projected (default) or true}}, {length: {edge, direction?, reading?}}, {angle: {a, b: straight edges, reading?, other_side?}}, {radial: {edge: a circle or an arc the view sees face on, diameter?: by default for a whole circle or half a turn or more}}, {cylinder: {face: a face of a whole cylinder the view doesn't see end-on, read as Ø between its silhouettes}}, {sphere: {face: a face of a sphere, read as SØ when the body's faces on it are the whole sphere, else as SR on the arc of its outline in the view that is on them}}, {cone: {face: a face of a cone whose two silhouettes in the view are on it, read as its included angle, foreshortened unless the view's plane holds its axis}}, {silhouettes: {a, b: {face, side: near or far, the silhouette nearer the other cylinder or farther}, direction?: as a linear one's, aligned being square to them}: two of one cylinder make its cylinder dimension}, {faces: {a, b: flat, parallel faces the view sees edge-on, or an outside cylinder or sphere, read at its tangent square to the direction, direction?: as a linear one's, aligned being square to a flat one (two curved faces take a direction)}}, {overall: {body: a body's name, path?, direction?: horizontal (its width, default) or vertical (its height): its size in the view with rounded corners included, between the two flat faces that bound it, or to the tangent of a cylinder or sphere where it bounds the body, saved as a faces dimension. A body bounded on both sides by one whole cylinder or circle takes its diameter (a cylinder or radial diameter dimension).}} or {chain: {points: [3 to 64 corners, in order along one line], direction?: as a linear one's, aligned being first to last}} or {baseline: {origin: a corner, targets: [2 to 64 corners, in any order], direction?: as a linear one's, aligned being from the origin to the last target, the others running toward the target farthest from it}: a dimension from the origin to each target, stacked 7 mm apart on paper, the nearest first; a target before the origin along the line, or in line with it, can't be measured} or {ordinate: as a baseline's, with 1 to 64 targets: each target's distance at the end of a leader from it, the origin's as 0, numbers that would overlap moved apart; a horizontal line runs right and a vertical one up, an aligned line or one along a direction runs from the origin toward the last target, and a target before the origin reads negative}; an edge is a point on it [x, y, z] in the design's frame, {point} or {body, index}, and a corner a point, {point}, {edges: [2 to 16 edges]}, {centre: an edge that is a circle or an arc} or {intersection: {a, b}} (the virtual sharp where two lines meet, each {edge} or {axis: a cylinder or cone face}, with its own path?), and a face a point on it, {point} or {body, index}, each with path?: the occurrences its body is placed through, from the top; offset_mm?: the dimension line's distance on paper (default 10; 
             a linear, length, chain or set one's on the side away from what it measures; a single linear, radial or overall dimension, chain or baseline uses the other side if only that side fits in the drawing space; a chain or baseline can also move closer if both sides cross the border); 
             text?: centred (default) or {at: [x, y]} from the view's centre; text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: 
             [x, y], a point its line, arc or leader passes through, in paper mm from the sheet's lower-left corner, as edit's drag 
             (instead of offset_mm and text; not a set's yet); decimals?: 0..6 (default 2); override_text?: its text, in which 
             {value} is its measured number as it reads alone (Ø12.00), so `2× {value} THRU` follows the model, and {{ and }} are a brace each (not a 
             chain's or a set's); tolerance?: {plus, minus}, {upper, lower} (in the drawing's units, degrees for an angle) or {fit: "H7"} 
             shown in ISO 129-1 layout (not a chain's or a set's); dry_run?: true to answer what it would add, adding nothing (no id is taken, no undo step) → what 
             drawing.dimension.inspect answers for it. Saved by the edges' names, never the points picked; one the view can't measure, or on a part it doesn't draw, is refused. This is the way to dimension a view, never a free line or text note; drawing.dimension.from_model brings the model's own dimensions in. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "dimension",
  "id": "drawing.dimension.add",
  "label": "Add Drawing Dimension",
  "panel": "",
  "params": "view: a saved view's id; kind: {linear: {a, b: corners, direction?: aligned (default), horizontal, vertical or {along: [x, y]}, reading?: projected (default) or true}}, {length: {edge, direction?, reading?}}, {angle: {a, b: straight edges, reading?, other_side?}}, {radial: {edge: a circle or an arc the view sees face on, diameter?: by default for a whole circle or half a turn or more}}, {cylinder: {face: a face of a whole cylinder the view doesn't see end-on, read as Ø between its silhouettes}}, {sphere: {face: a face of a sphere, read as SØ when the body's faces on it are the whole sphere, else as SR on the arc of its outline in the view that is on them}}, {cone: {face: a face of a cone whose two silhouettes in the view are on it, read as its included angle, foreshortened unless the view's plane holds its axis}}, {silhouettes: {a, b: {face, side: near or far, the silhouette nearer the other cylinder or farther}, direction?: as a linear one's, aligned being square to them}: two of one cylinder make its cylinder dimension}, {faces: {a, b: flat, parallel faces the view sees edge-on, or an outside cylinder or sphere, read at its tangent square to the direction, direction?: as a linear one's, aligned being square to a flat one (two curved faces take a direction)}}, {overall: {body: a body's name, path?, direction?: horizontal (its width, default) or vertical (its height): its size in the view with rounded corners included, between the two flat faces that bound it, or to the tangent of a cylinder or sphere where it bounds the body, saved as a faces dimension. A body bounded on both sides by one whole cylinder or circle takes its diameter (a cylinder or radial diameter dimension).}} or {chain: {points: [3 to 64 corners, in order along one line], direction?: as a linear one's, aligned being first to last}} or {baseline: {origin: a corner, targets: [2 to 64 corners, in any order], direction?: as a linear one's, aligned being from the origin to the last target, the others running toward the target farthest from it}: a dimension from the origin to each target, stacked 7 mm apart on paper, the nearest first; a target before the origin along the line, or in line with it, can't be measured} or {ordinate: as a baseline's, with 1 to 64 targets: each target's distance at the end of a leader from it, the origin's as 0, numbers that would overlap moved apart; a horizontal line runs right and a vertical one up, an aligned line or one along a direction runs from the origin toward the last target, and a target before the origin reads negative}; an edge is a point on it [x, y, z] in the design's frame, {point} or {body, index}, and a corner a point, {point}, {edges: [2 to 16 edges]}, {centre: an edge that is a circle or an arc} or {intersection: {a, b}} (the virtual sharp where two lines meet, each {edge} or {axis: a cylinder or cone face}, with its own path?), and a face a point on it, {point} or {body, index}, each with path?: the occurrences its body is placed through, from the top; offset_mm?: the dimension line's distance on paper (default 10; \n             a linear, length, chain or set one's on the side away from what it measures; a single linear, radial or overall dimension, chain or baseline uses the other side if only that side fits in the drawing space; a chain or baseline can also move closer if both sides cross the border); \n             text?: centred (default) or {at: [x, y]} from the view's centre; text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: \n             [x, y], a point its line, arc or leader passes through, in paper mm from the sheet's lower-left corner, as edit's drag \n             (instead of offset_mm and text; not a set's yet); decimals?: 0..6 (default 2); override_text?: its text, in which \n             {value} is its measured number as it reads alone (Ø12.00), so `2× {value} THRU` follows the model, and {{ and }} are a brace each (not a \n             chain's or a set's); tolerance?: {plus, minus}, {upper, lower} (in the drawing's units, degrees for an angle) or {fit: \"H7\"} \n             shown in ISO 129-1 layout (not a chain's or a set's); dry_run?: true to answer what it would add, adding nothing (no id is taken, no undo step) → what \n             drawing.dimension.inspect answers for it. Saved by the edges' names, never the points picked; one the view can't measure, or on a part it doesn't draw, is refused. This is the way to dimension a view, never a free line or text note; drawing.dimension.from_model brings the model's own dimensions in. One undo step; no model is evaluated.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/drawing.dimension.add.md) | metadata changed | input: modified |
| [0.56.0](../../0.56.0/commands/drawing.dimension.add.md) | unchanged | input: modified |
| [0.54.1](../../0.54.1/commands/drawing.dimension.add.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.dimension.add.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.dimension.add.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.dimension.add.md) | metadata changed | input: modified |
| [0.49.0](../../0.49.0/commands/drawing.dimension.add.md) | metadata changed | input: modified, output: modified |
| [0.48.1](../../0.48.1/commands/drawing.dimension.add.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/drawing.dimension.add.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
