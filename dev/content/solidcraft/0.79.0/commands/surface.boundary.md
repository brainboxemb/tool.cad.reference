{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "surface.boundary",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/surface.boundary.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/surface.boundary.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/surface.boundary.json)

## Input JSON Schema

A surface through curves: either one patch through a loop of two to four curves of one sketch (\`curves\`, with \`continuity\`, \`crown\` and \`samples\`), or one surface through a curve network (\`u\`, with \`v\` and \`operation\`). The keys of one form are refused with the other's.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` continuity ` | ` string ` \| ` array ` of (` string `) \| ` null ` | No |  |  |
| ` crown ` | ` number \| null ` | No | How full the middle is, without touching a boundary, -0.9 to 3 (default 0). With three or four curves it makes a smooth dome, its highest point the crown times the loop's size along the loop plane's normal (its largest component positive). | default: ` null `; minimum: ` -0.9 `; maximum: ` 3.0 ` |
| ` curves ` | ` string ` \| ` array ` of (` string `) \| ` null ` | No | The loop: 2 to 4 sketch curve ids in loop order, each ending where the next begins and the last where the first does. Two: the patch spans between them, leaving each along the tangent across it. Three or four: the patch of the loop, flat unless crowned, three collapsing the side opposite the first curve to the corner there. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` omit_construction ` | ` boolean \| null ` | No | Default true: a construction curve is not a side of the patch. False keeps one as a side, as boundaries saved before it keep. | default: ` null ` |
| ` operation ` | [` Operation `](#input-json-schema-type-operation) \| ` null ` | No | A network's: \`new\` (the default) or \`join\`, which sews the surface into the body of its first edge curve, a solid when it closes the gap. |  |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` samples ` | ` number \| null ` | No | Stations per boundary: a whole number from 8 to 512 (default 25). | default: ` null `; minimum: ` 8 `; maximum: ` 512 ` |
| ` sketch ` | [` IdOrName `](#input-json-schema-type-idorname) | No | The sketch the loop's curves, or a network's bare curve ids, are in (default: the one being edited). |  |
| ` u ` | ` array \| null ` | No |  | maxItems: ` 64 ` |
| ` v ` | ` array \| null ` | No |  | maxItems: ` 64 ` |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` continuity `

- ` anyOf 1 ` — ` string ` \| ` array ` of (` string `): How much of the surface across each boundary the patch repeats: g0, g1 (the default), g2 or g3 for every curve, or one per curve. A sketch curve's own plane, so g1 and up hold exactly and g0 lets the middle bow.
    - ` anyOf 1 ` — ` string `: pattern: ` "^[gG][0-3]$" `
    - ` anyOf 2 ` — ` array ` of (` string `)
        - ` Array item ` — ` string `: pattern: ` "^[gG][0-3]$" `
- ` anyOf 2 ` — ` null `

### Structure: ` curves `

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `
- ` anyOf 3 ` — ` null `

### Structure: ` operation `

- ` anyOf 1 ` — [` Operation `](#input-json-schema-type-operation)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` u `

- ` Array item ` — ` string ` \| ` object ` \| ` not specified ` \| ` not specified ` \| ` object `
    - ` anyOf 1 ` — ` string `: A curve of \`sketch\`, by id.
    - ` anyOf 2 ` — ` object `: Sketch curves meeting end to end (planar or 3D).
        - ` continuity ` — ` string `: g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too), on up to all four sides. pattern: ` "^[gG][0-2]$" `
        - ` curves ` — ` string ` \| ` array ` of (` string `) (required in this object)
            - ` anyOf 1 ` — ` string `
            - ` anyOf 2 ` — ` array ` of (` string `): minItems: ` 1 `; maxItems: ` 1000 `
                - Further nesting: see exact JSON Schema.
        - ` sketch ` — ` number \| string `
        - ` strength ` — ` null `: \`strength\` applies only to a body's edges with g1 or g2.
    - ` anyOf 3 ` — ` not specified ` \| ` not specified `: Points on a chain of a body's edges.
        - ` body ` — ` string ` (required in this object)
        - ` continuity ` — ` string `: g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too), on up to all four sides. pattern: ` "^[gG][0-2]$" `
        - ` edges ` — ` array ` of ([` Point3 `](#input-json-schema-type-point3)) (required in this object): minItems: ` 1 `; maxItems: ` 10000 `
            - ` Array item ` — [` Point3 `](#input-json-schema-type-point3)
        - ` strength ` — ` number ` \| ` string ` \| ` null `: With g1 or g2: the tangent strength, a factor on the length of the surface's tangent across the curve (default 1, the step to the next curve; less turns sooner after the edge, more follows the face further; left at 1, it is shortened where the surface would turn back over itself beside the edge, with a warning). A number from 0.1 to 3 or an expression.
            - ` anyOf 1 ` — ` number `: minimum: ` 0.1 `; maximum: ` 3.0 `
            - ` anyOf 2 ` — ` string `
            - ` anyOf 3 ` — ` null `
        - ` anyOf 1 ` — ` not specified `
            - ` strength ` — ` null `
        - ` anyOf 2 ` — ` not specified `
            - ` continuity ` — ` enum ` (required in this object): enum: ` ["g1", "g2", "G1", "G2"] `
    - ` anyOf 4 ` — ` object `: A side collapsed to a point: a three-sided patch.
        - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
        - ` strength ` — ` null `: \`strength\` applies only to a body's edges with g1 or g2.

### Structure: ` v `

- ` Array item ` — ` string ` \| ` object ` \| ` not specified ` \| ` not specified ` \| ` object `
    - ` anyOf 1 ` — ` string `: A curve of \`sketch\`, by id.
    - ` anyOf 2 ` — ` object `: Sketch curves meeting end to end (planar or 3D).
        - ` continuity ` — ` string `: g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too), on up to all four sides. pattern: ` "^[gG][0-2]$" `
        - ` curves ` — ` string ` \| ` array ` of (` string `) (required in this object)
            - ` anyOf 1 ` — ` string `
            - ` anyOf 2 ` — ` array ` of (` string `): minItems: ` 1 `; maxItems: ` 1000 `
                - Further nesting: see exact JSON Schema.
        - ` sketch ` — ` number \| string `
        - ` strength ` — ` null `: \`strength\` applies only to a body's edges with g1 or g2.
    - ` anyOf 3 ` — ` not specified ` \| ` not specified `: Points on a chain of a body's edges.
        - ` body ` — ` string ` (required in this object)
        - ` continuity ` — ` string `: g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too), on up to all four sides. pattern: ` "^[gG][0-2]$" `
        - ` edges ` — ` array ` of ([` Point3 `](#input-json-schema-type-point3)) (required in this object): minItems: ` 1 `; maxItems: ` 10000 `
            - ` Array item ` — [` Point3 `](#input-json-schema-type-point3)
        - ` strength ` — ` number ` \| ` string ` \| ` null `: With g1 or g2: the tangent strength, a factor on the length of the surface's tangent across the curve (default 1, the step to the next curve; less turns sooner after the edge, more follows the face further; left at 1, it is shortened where the surface would turn back over itself beside the edge, with a warning). A number from 0.1 to 3 or an expression.
            - ` anyOf 1 ` — ` number `: minimum: ` 0.1 `; maximum: ` 3.0 `
            - ` anyOf 2 ` — ` string `
            - ` anyOf 3 ` — ` null `
        - ` anyOf 1 ` — ` not specified `
            - ` strength ` — ` null `
        - ` anyOf 2 ` — ` not specified `
            - ` continuity ` — ` enum ` (required in this object): enum: ` ["g1", "g2", "G1", "G2"] `
    - ` anyOf 4 ` — ` object `: A side collapsed to a point: a three-sided patch.
        - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
        - ` strength ` — ` null `: \`strength\` applies only to a body's edges with g1 or g2.

### Referenced types

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type Operation

` string `

How the feature combines with existing bodies: new, join, cut or intersect. The others are aliases. Matching ignores case, spaces, '\_' and '-'. enum: ` ["new", "join", "cut", "intersect", "new_body", "newbody", "new_component", "newcomponent", "union", "add", "subtract", "difference", "intersection"] `


#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "Operation": {
      "description": "How the feature combines with existing bodies: new, join, cut or intersect. The others are aliases. Matching ignores case, spaces, '_' and '-'.",
      "enum": [
        "new",
        "join",
        "cut",
        "intersect",
        "new_body",
        "newbody",
        "new_component",
        "newcomponent",
        "union",
        "add",
        "subtract",
        "difference",
        "intersection"
      ],
      "type": "string"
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
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A surface through curves: either one patch through a loop of two to four curves of one sketch\n(`curves`, with `continuity`, `crown` and `samples`), or one surface through a curve network\n(`u`, with `v` and `operation`). The keys of one form are refused with the other's.",
  "properties": {
    "body_name": {
      "default": null,
      "description": "The new body's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "body_names": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Names for the new bodies, in order."
    },
    "continuity": {
      "anyOf": [
        {
          "anyOf": [
            {
              "pattern": "^[gG][0-3]$",
              "type": "string"
            },
            {
              "items": {
                "pattern": "^[gG][0-3]$",
                "type": "string"
              },
              "type": "array"
            }
          ],
          "description": "How much of the surface across each boundary the patch repeats: g0, g1 (the default), g2 or g3 for every curve, or one per curve. A sketch curve's own plane, so g1 and up hold exactly and g0 lets the middle bow."
        },
        {
          "type": "null"
        }
      ]
    },
    "crown": {
      "default": null,
      "description": "How full the middle is, without touching a boundary, -0.9 to 3 (default 0). With three or\nfour curves it makes a smooth dome, its highest point the crown times the loop's size along\nthe loop plane's normal (its largest component positive).",
      "maximum": 3.0,
      "minimum": -0.9,
      "type": [
        "number",
        "null"
      ]
    },
    "curves": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "The loop: 2 to 4 sketch curve ids in loop order, each ending where the next begins and the\nlast where the first does. Two: the patch spans between them, leaving each along the\ntangent across it. Three or four: the patch of the loop, flat unless crowned, three\ncollapsing the side opposite the first curve to the corner there."
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "omit_construction": {
      "default": null,
      "description": "Default true: a construction curve is not a side of the patch. False keeps one as a side,\nas boundaries saved before it keep.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "operation": {
      "anyOf": [
        {
          "$ref": "#/$defs/Operation"
        },
        {
          "type": "null"
        }
      ],
      "description": "A network's: `new` (the default) or `join`, which sews the surface into the body of its\nfirst edge curve, a solid when it closes the gap."
    },
    "participants": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies taking part, each an existing body or `*`; what that changes depends on the\nfeature."
    },
    "samples": {
      "default": null,
      "description": "Stations per boundary: a whole number from 8 to 512 (default 25).",
      "maximum": 512,
      "minimum": 8,
      "multipleOf": 1,
      "type": [
        "number",
        "null"
      ]
    },
    "sketch": {
      "$ref": "#/$defs/IdOrName",
      "description": "The sketch the loop's curves, or a network's bare curve ids, are in (default: the one being\nedited)."
    },
    "u": {
      "items": {
        "anyOf": [
          {
            "description": "A curve of `sketch`, by id.",
            "type": "string"
          },
          {
            "description": "Sketch curves meeting end to end (planar or 3D).",
            "properties": {
              "continuity": {
                "description": "g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too), on up to all four sides.",
                "pattern": "^[gG][0-2]$",
                "type": "string"
              },
              "curves": {
                "anyOf": [
                  {
                    "type": "string"
                  },
                  {
                    "items": {
                      "type": "string"
                    },
                    "maxItems": 1000,
                    "minItems": 1,
                    "type": "array"
                  }
                ]
              },
              "sketch": {
                "type": [
                  "number",
                  "string"
                ]
              },
              "strength": {
                "description": "`strength` applies only to a body's edges with g1 or g2.",
                "type": "null"
              }
            },
            "required": [
              "curves"
            ],
            "type": "object"
          },
          {
            "anyOf": [
              {
                "properties": {
                  "strength": {
                    "type": "null"
                  }
                }
              },
              {
                "properties": {
                  "continuity": {
                    "enum": [
                      "g1",
                      "g2",
                      "G1",
                      "G2"
                    ]
                  }
                },
                "required": [
                  "continuity"
                ]
              }
            ],
            "description": "Points on a chain of a body's edges.",
            "properties": {
              "body": {
                "type": "string"
              },
              "continuity": {
                "description": "g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too), on up to all four sides.",
                "pattern": "^[gG][0-2]$",
                "type": "string"
              },
              "edges": {
                "items": {
                  "$ref": "#/$defs/Point3"
                },
                "maxItems": 10000,
                "minItems": 1,
                "type": "array"
              },
              "strength": {
                "anyOf": [
                  {
                    "maximum": 3.0,
                    "minimum": 0.1,
                    "type": "number"
                  },
                  {
                    "type": "string"
                  },
                  {
                    "type": "null"
                  }
                ],
                "description": "With g1 or g2: the tangent strength, a factor on the length of the surface's tangent across the curve (default 1, the step to the next curve; less turns sooner after the edge, more follows the face further; left at 1, it is shortened where the surface would turn back over itself beside the edge, with a warning). A number from 0.1 to 3 or an expression."
              }
            },
            "required": [
              "body",
              "edges"
            ],
            "type": "object"
          },
          {
            "description": "A side collapsed to a point: a three-sided patch.",
            "properties": {
              "point": {
                "$ref": "#/$defs/Point3"
              },
              "strength": {
                "description": "`strength` applies only to a body's edges with g1 or g2.",
                "type": "null"
              }
            },
            "required": [
              "point"
            ],
            "type": "object"
          }
        ]
      },
      "maxItems": 64,
      "type": [
        "array",
        "null"
      ]
    },
    "v": {
      "items": {
        "anyOf": [
          {
            "description": "A curve of `sketch`, by id.",
            "type": "string"
          },
          {
            "description": "Sketch curves meeting end to end (planar or 3D).",
            "properties": {
              "continuity": {
                "description": "g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too), on up to all four sides.",
                "pattern": "^[gG][0-2]$",
                "type": "string"
              },
              "curves": {
                "anyOf": [
                  {
                    "type": "string"
                  },
                  {
                    "items": {
                      "type": "string"
                    },
                    "maxItems": 1000,
                    "minItems": 1,
                    "type": "array"
                  }
                ]
              },
              "sketch": {
                "type": [
                  "number",
                  "string"
                ]
              },
              "strength": {
                "description": "`strength` applies only to a body's edges with g1 or g2.",
                "type": "null"
              }
            },
            "required": [
              "curves"
            ],
            "type": "object"
          },
          {
            "anyOf": [
              {
                "properties": {
                  "strength": {
                    "type": "null"
                  }
                }
              },
              {
                "properties": {
                  "continuity": {
                    "enum": [
                      "g1",
                      "g2",
                      "G1",
                      "G2"
                    ]
                  }
                },
                "required": [
                  "continuity"
                ]
              }
            ],
            "description": "Points on a chain of a body's edges.",
            "properties": {
              "body": {
                "type": "string"
              },
              "continuity": {
                "description": "g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too), on up to all four sides.",
                "pattern": "^[gG][0-2]$",
                "type": "string"
              },
              "edges": {
                "items": {
                  "$ref": "#/$defs/Point3"
                },
                "maxItems": 10000,
                "minItems": 1,
                "type": "array"
              },
              "strength": {
                "anyOf": [
                  {
                    "maximum": 3.0,
                    "minimum": 0.1,
                    "type": "number"
                  },
                  {
                    "type": "string"
                  },
                  {
                    "type": "null"
                  }
                ],
                "description": "With g1 or g2: the tangent strength, a factor on the length of the surface's tangent across the curve (default 1, the step to the next curve; less turns sooner after the edge, more follows the face further; left at 1, it is shortened where the surface would turn back over itself beside the edge, with a warning). A number from 0.1 to 3 or an expression."
              }
            },
            "required": [
              "body",
              "edges"
            ],
            "type": "object"
          },
          {
            "description": "A side collapsed to a point: a three-sided patch.",
            "properties": {
              "point": {
                "$ref": "#/$defs/Point3"
              },
              "strength": {
                "description": "`strength` applies only to a body's edges with g1 or g2.",
                "type": "null"
              }
            },
            "required": [
              "point"
            ],
            "type": "object"
          }
        ]
      },
      "maxItems": 64,
      "type": [
        "array",
        "null"
      ]
    }
  },
  "title": "BoundaryParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What a feature command returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds; \`null\` when that is not known (its result was taken from a design file that keeps no times, and not evaluated since). | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` broken ` | ` array \| null ` | No | A fillet or chamfer made with \`after\` and \`allow\_errors: true\`: the later features it broke; empty when it broke none. Left out otherwise. |  |
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` error ` | ` string \| null ` | No | Why the feature fails to build, when it was kept in its failed state (\`Session::set\_keep\_failed\_features\`, #34504). Left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` picks ` | ` array ` of ([` PickedEdge `](#output-json-schema-type-pickededge)) | No | A new fillet's or chamfer's edge picks, in the order given: the edge each one took and how far the pick was from it. A pick farther off than a five-hundredth of its body's size (at least 0.001 mm) is also named in \`warning\`. Left out by every other feature. |  |
| ` sides ` | ` array ` of ([` BoundarySide `](#output-json-schema-type-boundaryside)) | No | A boundary surface's sides with g1 or g2, \`u\` before \`v\`: how the surface meets the faces beside each. Left out by every other feature, and where no side has either. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` broken `

- ` Array item ` — [` BrokenFeature `](#output-json-schema-type-brokenfeature)

### Structure: ` changed_bodies `

- ` Array item ` — ` string `

### Structure: ` created_bodies `

- ` Array item ` — ` string `

### Structure: ` notice `

- ` anyOf 1 ` — [` FeatureNotice `](#output-json-schema-type-featurenotice)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` picks `

- ` Array item ` — [` PickedEdge `](#output-json-schema-type-pickededge)

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Structure: ` sides `

- ` Array item ` — [` BoundarySide `](#output-json-schema-type-boundaryside)

### Referenced types

#### Output JSON Schema type BoundarySide

` object `

How one side of a boundary surface meets the faces beside it, measured on the surface as built.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body its edges are on. |  |
| ` continuity ` | ` string ` | Yes | The continuity asked for: g1 or g2. |  |
| ` curve ` | ` string ` | Yes | The curve: \`U1\` is the first of \`u\`, \`V2\` the second of \`v\`. |  |
| ` edges ` | ` array ` of ([` EdgeReport `](#output-json-schema-type-edgereport)) | Yes | Each of the curve's edges, as \`inspect.continuity\` reports a seam at its default stations and tolerances: the largest gap, angle and curvature difference, each with its place in the world. Of an edge that runs on past the surface's corners, the part between them. \`edge\` is the edge's index in \`body\`, or with \`operation: join\` in the joined body, where one edge can be several seams. |  |
| ` skipped ` | ` integer ` | Yes | Edges left out of the measurement. | minimum: ` 0 `; format: ` "uint" ` |
| ` unmeasured ` | ` integer ` | Yes | Edges that could not be measured. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BrokenFeature

` object `

A feature a move broke, which worked before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails now. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type EdgeReport

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curvature_change_jump_per_mm2 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_change_rate_jump_per_mm3 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_jump_per_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` edge ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` gap_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` length_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` normal_angle_deg ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` order ` | ` string \| null ` | Yes | The highest continuity order met along the whole edge (\`g0\`…\`g4\`), null where the faces do not meet. |  |
| ` samples ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` verdict ` | [` Verdict `](#output-json-schema-type-verdict) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`along\_line\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Metric

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` edge_fraction ` | ` number ` | Yes |  | format: ` "double" ` |
| ` value ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NoticeAction

` object `

A command a notice offers to run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes | The command's id. |  |
| ` label ` | ` string ` | Yes | The action's label. |  |
| ` params ` | ` not specified ` | Yes | Its parameters. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PickedEdge

` object `

Where one edge pick of a fillet or chamfer landed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body the edge is on. |  |
| ` distance ` | ` number \| null ` | Yes | The distance from the pick to the edge, in mm; \`null\` where none is measured (a seam). | format: ` "double" ` |
| ` edge ` | ` string ` | Yes | The edge's name (as \`model.faces\` names its faces); empty when it has none. |  |
| ` index ` | ` integer ` | Yes | The edge's index in its body's edge order (as \`body\_topology\` lists them). | minimum: ` 0 `; format: ` "uint" ` |
| ` pick ` | ` array ` of (` number `) | Yes | The point picked. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Verdict

` string `

enum: ` ["smooth", "curvature_jump", "sharp", "gap"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BoundarySide": {
      "description": "How one side of a boundary surface meets the faces beside it, measured on the surface as built.",
      "properties": {
        "body": {
          "description": "The body its edges are on.",
          "type": "string"
        },
        "continuity": {
          "description": "The continuity asked for: g1 or g2.",
          "type": "string"
        },
        "curve": {
          "description": "The curve: `U1` is the first of `u`, `V2` the second of `v`.",
          "type": "string"
        },
        "edges": {
          "description": "Each of the curve's edges, as `inspect.continuity` reports a seam at its default stations\nand tolerances: the largest gap, angle and curvature difference, each with its place in the\nworld. Of an edge that runs on past the surface's corners, the part between them. `edge` is\nthe edge's index in `body`, or with `operation: join` in the joined body, where one edge can\nbe several seams.",
          "items": {
            "$ref": "#/$defs/EdgeReport"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "skipped": {
          "description": "Edges left out of the measurement.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "unmeasured": {
          "description": "Edges that could not be measured.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "curve",
        "body",
        "continuity",
        "edges",
        "skipped",
        "unmeasured"
      ],
      "type": "object"
    },
    "BrokenFeature": {
      "description": "A feature a move broke, which worked before.",
      "properties": {
        "error": {
          "description": "Why it fails now.",
          "type": "string"
        },
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "error"
      ],
      "type": "object"
    },
    "EdgeReport": {
      "properties": {
        "curvature_change_jump_per_mm2": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_change_rate_jump_per_mm3": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_jump_per_mm": {
          "$ref": "#/$defs/Metric"
        },
        "edge": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap_mm": {
          "$ref": "#/$defs/Metric"
        },
        "length_mm": {
          "format": "double",
          "type": "number"
        },
        "normal_angle_deg": {
          "$ref": "#/$defs/Metric"
        },
        "order": {
          "description": "The highest continuity order met along the whole edge (`g0`…`g4`), null where the faces do\nnot meet.",
          "type": [
            "string",
            "null"
          ]
        },
        "samples": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "verdict": {
          "$ref": "#/$defs/Verdict"
        }
      },
      "required": [
        "edge",
        "length_mm",
        "samples",
        "gap_mm",
        "normal_angle_deg",
        "curvature_jump_per_mm",
        "curvature_change_jump_per_mm2",
        "curvature_change_rate_jump_per_mm3",
        "order",
        "verdict"
      ],
      "type": "object"
    },
    "FeatureNotice": {
      "description": "Something a feature's result tells the user without stopping them, with an action to take.",
      "properties": {
        "action": {
          "$ref": "#/$defs/NoticeAction",
          "description": "The command that changes the feature as the notice offers."
        },
        "contact": {
          "description": "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "description": "The text to show.",
          "type": "string"
        }
      },
      "required": [
        "message",
        "contact",
        "action"
      ],
      "type": "object"
    },
    "Metric": {
      "properties": {
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "edge_fraction": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "value": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value",
        "at",
        "edge_fraction"
      ],
      "type": "object"
    },
    "NoticeAction": {
      "description": "A command a notice offers to run.",
      "properties": {
        "command": {
          "description": "The command's id.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "label": {
          "description": "The action's label.",
          "type": "string"
        },
        "params": {
          "description": "Its parameters."
        }
      },
      "required": [
        "label",
        "command",
        "params"
      ],
      "type": "object"
    },
    "PickedEdge": {
      "description": "Where one edge pick of a fillet or chamfer landed.",
      "properties": {
        "body": {
          "description": "The body the edge is on.",
          "type": "string"
        },
        "distance": {
          "description": "The distance from the pick to the edge, in mm; `null` where none is measured (a seam).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "edge": {
          "description": "The edge's name (as `model.faces` names its faces); empty when it has none.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "The edge's index in its body's edge order (as `body_topology` lists them).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "pick": {
          "description": "The point picked.",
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
        "pick",
        "body",
        "edge",
        "index",
        "distance"
      ],
      "type": "object"
    },
    "Verdict": {
      "enum": [
        "smooth",
        "curvature_jump",
        "sharp",
        "gap"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What a feature command returns.",
  "properties": {
    "bodies": {
      "description": "Every body after the feature.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "broken": {
      "description": "A fillet or chamfer made with `after` and `allow_errors: true`: the later features it\nbroke; empty when it broke none. Left out otherwise.",
      "items": {
        "$ref": "#/$defs/BrokenFeature"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "changed_bodies": {
      "description": "Bodies that were there before and now have other geometry.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "component": {
      "description": "The component a feature made with `operation: new_component`. Left out otherwise.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "created_bodies": {
      "description": "The bodies the feature made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "error": {
      "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "feature": {
      "description": "The new feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "ms": {
      "description": "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "description": "The new feature's name.",
      "type": "string"
    },
    "note": {
      "description": "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302).",
      "type": [
        "string",
        "null"
      ]
    },
    "notice": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureNotice"
        },
        {
          "type": "null"
        }
      ],
      "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "picks": {
      "description": "A new fillet's or chamfer's edge picks, in the order given: the edge each one took and\nhow far the pick was from it. A pick farther off than a five-hundredth of its body's size\n(at least 0.001 mm) is also named in `warning`. Left out by every other feature.",
      "items": {
        "$ref": "#/$defs/PickedEdge"
      },
      "type": "array"
    },
    "removed_bodies": {
      "description": "Bodies that are gone.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sides": {
      "description": "A boundary surface's sides with g1 or g2, `u` before `v`: how the surface meets the faces\nbeside each. Left out by every other feature, and where no side has either.",
      "items": {
        "$ref": "#/$defs/BoundarySide"
      },
      "type": "array"
    },
    "warning": {
      "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "name",
    "bodies",
    "created_bodies",
    "changed_bodies",
    "removed_bodies",
    "warning",
    "ms"
  ],
  "title": "FeatureResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Either a loop of one sketch's curves — sketch?: id|name (default: the sketch being edited); curves: [2 to 4 sketch curve ids in loop order] (each one ends where the next begins and the last where the first does; two: the patch spans between them and leaves each boundary along the tangent across it; three or four: the patch of the loop, flat unless crowned, three collapsing the side opposite the first curve to the corner there); continuity?: g0|g1|g2|g3 | [one per curve] (default g1: how much of the surface across each boundary the patch repeats — a sketch curve's own plane, so g1 and up hold exactly and g0 lets the middle bow); crown?: number -0.9…3 (default 0: how full the middle is, without touching a boundary; three or four curves: a smooth dome, its highest point crown × the loop's size along the loop plane's normal (its largest component positive), leaving the curves in their plane so every continuity still holds); samples?: 8…512 stations per boundary (default 25) — or a curve network — u: [curve] (two or more one way: the surface lofts through them), v?: [curve] (crossing every u-curve once: two each way give a Coons patch, more a Gordon surface through every curve; a curve that misses another by more than 0.01 mm is refused, naming the pair), each curve "id" (a curve of `sketch`) | {sketch?: id|name, curves: [ids meeting end to end]} (planar or 3D sketch curves) | {body: name, edges: [[x,y,z]] (points on a chain of its edges), continuity?: g0|g1|g2 (default g0; g1 the surface leaves tangent to the face beside a surface's open edges, g2 with its curvature too; on up to all four sides, refused where the faces beside two of them don't fit together at their corner), strength?: expr 0.1…3 (with g1 or g2 only; default 1: a factor on the length of the surface's tangent across the curve, 1 being the step to the next curve; less turns sooner after the edge and rises less past its neighbour, more follows the face further; left at 1, it is shortened where the surface would turn back over itself beside the edge, and the result's `warning` says so)} | {point: [x,y,z]} (a side collapsed to a point: a three-sided patch); operation?: new|join (default new; join sews the surface into the body of its first edge curve, a solid when it closes the gap); omit_construction?: bool (default true: a construction curve is not a side of the patch; a boundary made only of them says why nothing was built, and one that mixes them with ordinary curves is refused, because dropping a side would build a different patch; false: a construction curve is a side, as boundaries saved before this keep). A surface body. The reply's `sides` say how it meets the faces beside each curve with g1 or g2: gap, angle and curvature difference, as inspect.continuity reports them; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_boundary",
  "id": "surface.boundary",
  "label": "Boundary Surface",
  "panel": "CREATE",
  "params": "Either a loop of one sketch's curves — sketch?: id|name (default: the sketch being edited); curves: [2 to 4 sketch curve ids in loop order] (each one ends where the next begins and the last where the first does; two: the patch spans between them and leaves each boundary along the tangent across it; three or four: the patch of the loop, flat unless crowned, three collapsing the side opposite the first curve to the corner there); continuity?: g0|g1|g2|g3 | [one per curve] (default g1: how much of the surface across each boundary the patch repeats — a sketch curve's own plane, so g1 and up hold exactly and g0 lets the middle bow); crown?: number -0.9…3 (default 0: how full the middle is, without touching a boundary; three or four curves: a smooth dome, its highest point crown × the loop's size along the loop plane's normal (its largest component positive), leaving the curves in their plane so every continuity still holds); samples?: 8…512 stations per boundary (default 25) — or a curve network — u: [curve] (two or more one way: the surface lofts through them), v?: [curve] (crossing every u-curve once: two each way give a Coons patch, more a Gordon surface through every curve; a curve that misses another by more than 0.01 mm is refused, naming the pair), each curve \"id\" (a curve of `sketch`) | {sketch?: id|name, curves: [ids meeting end to end]} (planar or 3D sketch curves) | {body: name, edges: [[x,y,z]] (points on a chain of its edges), continuity?: g0|g1|g2 (default g0; g1 the surface leaves tangent to the face beside a surface's open edges, g2 with its curvature too; on up to all four sides, refused where the faces beside two of them don't fit together at their corner), strength?: expr 0.1…3 (with g1 or g2 only; default 1: a factor on the length of the surface's tangent across the curve, 1 being the step to the next curve; less turns sooner after the edge and rises less past its neighbour, more follows the face further; left at 1, it is shortened where the surface would turn back over itself beside the edge, and the result's `warning` says so)} | {point: [x,y,z]} (a side collapsed to a point: a three-sided patch); operation?: new|join (default new; join sews the surface into the body of its first edge curve, a solid when it closes the gap); omit_construction?: bool (default true: a construction curve is not a side of the patch; a boundary made only of them says why nothing was built, and one that mixes them with ordinary curves is refused, because dropping a side would build a different patch; false: a construction curve is a side, as boundaries saved before this keep). A surface body. The reply's `sides` say how it meets the faces beside each curve with g1 or g2: gap, angle and curvature difference, as inspect.continuity reports them; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Boundary Surface",
      "tab": "Surface"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SURFACE"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | input: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | input: modified, output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
