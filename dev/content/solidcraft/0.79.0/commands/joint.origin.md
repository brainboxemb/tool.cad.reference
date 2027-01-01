{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "joint.origin",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/joint.origin.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/joint.origin.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/joint.origin.json)

## Input JSON Schema

Make a named joint origin: a frame on a face, a round edge, an edge, a point, or given outright, that joints can then take for a side by its name. Give one of \`face\`, \`circle\`, \`edge\`, \`point\` or \`frame\`; a face or circle given by its name is found again by name, so the origin follows its face as the design changes. Keys that apply only to some of these (\`on\` and \`corner\` to an edge; \`end\` to a circle) are read only then. \`body\` puts the origin on that body's placement.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | [` OriginAxis `](#input-json-schema-type-originaxis) | No | The axis to sit on: \`X\`, \`Y\` or \`Z\`, \`o:\<ids\>/origin/\<item\>\` (a placement's origin axis), a construction axis's name, or an axis definition object. Read when no \`edge\` or \`point\` is given, after \`plane\`. |  |
| ` body ` | ` string \| null ` | No | The body the origin is on, by its name as \`model.bodies\` lists it: the origin goes on that body's placement, even where another part is as near the point (a copy's name says which copy; the body's own name, its placement nearest the point). With \`occurrence\` or \`path\`: a body of that placement. Also the body a face name is on. | default: ` null ` |
| ` circle ` | [` OriginFace `](#input-json-schema-type-originface) | No | The centre of a round end: a point on its wall or rim, the end's centre, or the round face's name. The usual form for a hole, which it follows when the part changes. |  |
| ` corner ` | [` WorldPoint `](#input-json-schema-type-worldpoint) \| ` null ` | No | With \`edge\`: a point near one end of the edge, for the corner there (x and y along its two edges into the face), found again by name. |  |
| ` curve ` | ` string \| null ` | No | With \`sketch\`: a circle, arc or ellipse curve id whose centre the origin snaps to. |  |
| ` edge ` | [` WorldPoint `](#input-json-schema-type-worldpoint) | No | A point on an edge of a planar face: the edge's middle, z out of the face, y into it. On a round edge that is a point on the rim, not the centre: use \`circle\` for a hole. |  |
| ` end ` | ` string ` | No | With \`circle\`: the end, by the name of the face across its rim there. Default: the end nearer the pick. Refused for any other origin; for a circle given as a point with \`z\` it is not checked. |  |
| ` export_frame ` | ` boolean \| null ` | No | Robot exports write the origin as a frame of its own: an empty link on a fixed joint. Default false. |  |
| ` face ` | [` OriginFace `](#input-json-schema-type-originface) | No | The centre of a planar face, or a round end of a round face: a point on it, or its name. The first of \`face\` and \`circle\` given by name wins; then the first given as a point of \`face\`, \`circle\`, \`edge\` and \`point\`. |  |
| ` faces ` | ` array ` of ([` WorldPoint `](#input-json-schema-type-worldpoint)) | No | Two distinct parallel planar faces of one occurrence, a world point on each. Defines the midplane, independent of their order. Do not also give another reference, \`x\` or \`z\`. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` frame ` | [` OriginFrame `](#input-json-schema-type-originframe) | No | An explicit frame, read only when no point is given in \`face\`, \`circle\`, \`edge\` or \`point\`. |  |
| ` name ` | ` string \| null ` | No | The origin's name. Default: \`Joint Origin\` and the first number no origin's name has. Blank text gives the default. A name already taken is refused. | default: ` null ` |
| ` occurrence ` | [` OccurrenceKey `](#input-json-schema-type-occurrencekey) | No | The occurrence the origin is on, by id or name. Default: the placement of \`body\`, else found from the point, or the named face's component. |  |
| ` on ` | [` WorldPoint `](#input-json-schema-type-worldpoint) \| ` null ` | No | With \`edge\`: a point on the face to use. Default: the larger planar face beside the edge. |  |
| ` past_chamfer ` | ` boolean \| null ` | No | With \`circle\` on a hole's cylindrical wall: reach the flat end over widening internal cones. Default false. |  |
| ` path ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) \| ` null ` | No | The placement picked on: occurrence ids from the top of the assembly down, ending at \`occurrence\`, so a part in a sub-assembly placed more than once is on that copy. Default: the occurrence's first placement, or with no occurrence the placement of \`body\` or else the placement nearest the pick. |  |
| ` plane ` | [` OriginPlane `](#input-json-schema-type-originplane) | No | The plane to sit on: \`XY\`, \`XZ\` or \`YZ\` (the design's own), \`o:\<ids\>/origin/\<item\>\` (a placement's origin plane), a construction plane's name, or a plane definition object. Read before the other keys: an origin with \`plane\` sits on the plane. |  |
| ` point ` | [` OriginFace `](#input-json-schema-type-originface) | No | A point: the frame's origin there, z along \`z\` (default: the world's z), x along \`x\`. It is fixed in the part unless \`slot\_faces\` names a slot opening. Use \`circle\` for a hole. Or with \`sketch\`, a sketch point id (e.g. \`c1.center\`, \`p1\`, \`origin\`), which follows the sketch. |  |
| ` sketch ` | [` IdOrName `](#input-json-schema-type-idorname) | No | A sketch on the component, by id or name, paired with \`point\` (a point id or \`\<curve\>.center\`) or \`curve\` (a circle, arc or ellipse id). |  |
| ` slot_faces ` | ` array ` of (` string `) | No | With \`point\`, follow the middle of a straight slot by the names of the face around the opening and the two round walls. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` snap ` | [` BetweenFacesSnap `](#input-json-schema-type-betweenfacessnap) \| ` null ` | No | With \`faces\`: an optional snap reference on the same occurrence whose resolved point is projected onto the midplane between the two faces (a hole circle, face, edge, point, sketch point, plane, axis, frame, or named origin — not another \`faces\`). |  |
| ` x ` | [` OriginX `](#input-json-schema-type-originx) \| ` null ` | No | The frame's x, its turn about z: a direction, a face's name or \{face\}. Read for a \`face\`, a \`circle\` and a \`point\` (a direction there). Default: chosen from z alone, or the x the face's frame has now. |  |
| ` z ` | [` WorldDirection `](#input-json-schema-type-worlddirection) \| ` null ` | No | The frame's z, a direction in world coordinates, instead of the face's normal. Read for an \`edge\` (then along the edge when it runs that way), a \`circle\` given as a point (the way out of its end) and a \`point\`. |  |


### Structure: ` corner `

- ` anyOf 1 ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
- ` anyOf 2 ` — ` null `

### Structure: ` faces `

- ` Array item ` — [` WorldPoint `](#input-json-schema-type-worldpoint)

### Structure: ` on `

- ` anyOf 1 ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
- ` anyOf 2 ` — ` null `

### Structure: ` path `

- ` anyOf 1 ` — [` OccurrencePath `](#input-json-schema-type-occurrencepath)
- ` anyOf 2 ` — ` null `

### Structure: ` slot_faces `

- ` Array item ` — ` string `

### Structure: ` snap `

- ` anyOf 1 ` — [` BetweenFacesSnap `](#input-json-schema-type-betweenfacessnap)
- ` anyOf 2 ` — ` null `

### Structure: ` x `

- ` anyOf 1 ` — [` OriginX `](#input-json-schema-type-originx)
- ` anyOf 2 ` — ` null `

### Structure: ` z `

- ` anyOf 1 ` — [` WorldDirection `](#input-json-schema-type-worlddirection)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type BetweenFacesSnap

` string ` \| ` object `

A snap reference on the same occurrence whose resolved point is projected onto the midplane between \`faces\`: a named joint origin or an origin object (face, circle, edge, point, sketch, plane, axis or frame), not another \`faces\`.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type OccurrenceKey

` number \| string `

An occurrence by id or name (0 or \`root\`: the root), or the name of a component: its first occurrence.


#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type OriginAxis

` string ` \| ` object `

An axis to sit on: "X", "Y" or "Z", "o:\<ids\>/origin/\<item\>" (a placement's origin axis), a construction axis's name, or an axis definition object.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type OriginFace

[` WorldPoint `](#input-json-schema-type-worldpoint) \| ` string `

A point in world coordinates, or a face's name as model.faces lists it (1 to 16384 characters).

- ` anyOf 1 ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
- ` anyOf 2 ` — ` string `: minLength: ` 1 `

#### Input JSON Schema type OriginFrame

` object `

An explicit frame in world coordinates.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` origin ` | [` WorldPoint `](#input-json-schema-type-worldpoint) | Yes | The frame's origin. |  |
| ` z ` | [` WorldDirection `](#input-json-schema-type-worlddirection) | Yes | The frame's z axis. |  |
| ` x ` | [` WorldDirection `](#input-json-schema-type-worlddirection) | No | The frame's x axis. Default: chosen from z. |  |


#### Input JSON Schema type OriginPlane

` string ` \| ` object `

A plane to sit on: "XY", "XZ" or "YZ" (the design's own), "o:\<ids\>/origin/\<item\>" (a placement's origin plane), a construction plane's name, or a plane definition object.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type OriginX

[` WorldDirection `](#input-json-schema-type-worlddirection) \| ` string ` \| ` object ` \| ` object ` \| ` object `

A world direction, a face's name or \{face\}, or \{reference: \{type: construction, feature: id\}\} for a secondary construction axis on the origin's component. A two-point axis keeps the direction from its first point to its second. Point origins take only a direction.

- ` anyOf 1 ` — [` WorldDirection `](#input-json-schema-type-worlddirection)
- ` anyOf 2 ` — ` string `: minLength: ` 1 `
- ` anyOf 3 ` — ` object `
    - ` face ` — [` WorldPoint `](#input-json-schema-type-worldpoint) \| ` string ` (required in this object)
        - ` anyOf 1 ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `
- ` anyOf 4 ` — ` object ` \| ` object `
    - ` anyOf 1 ` — ` object `
        - ` reference ` — ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` (required in this object)
            - ` anyOf 1 ` — ` object `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 2 ` — ` object `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 3 ` — ` object `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 4 ` — ` object `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 5 ` — ` object `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 6 ` — ` object `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 7 ` — ` object `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 8 ` — ` object `
                - Further nesting: see exact JSON Schema.
        - ` reverse ` — ` boolean `
    - ` anyOf 2 ` — ` object `
        - ` planar_face ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
        - ` reverse ` — ` boolean `

#### Input JSON Schema type WorldDirection

` array ` of (` number `) \| ` object `

A direction \[x, y, z\] or \{x, y, z\} of numbers below 1e9 in size, not the zero vector.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object)
    - ` y ` — ` number ` (required in this object)
    - ` z ` — ` number ` (required in this object)

#### Input JSON Schema type WorldPoint

` array ` of (` number `) \| ` object `

A point \[x, y, z\] in mm, or \{x, y, z\}, each number below 1e9 in size.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object)
    - ` y ` — ` number ` (required in this object)
    - ` z ` — ` number ` (required in this object)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "BetweenFacesSnap": {
      "anyOf": [
        {
          "minLength": 1,
          "type": "string"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "faces"
                ]
              },
              {
                "required": [
                  "snap"
                ]
              }
            ]
          },
          "type": "object"
        }
      ],
      "description": "A snap reference on the same occurrence whose resolved point is projected onto the midplane between `faces`: a named joint origin or an origin object (face, circle, edge, point, sketch, plane, axis or frame), not another `faces`."
    },
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "OccurrenceKey": {
      "description": "An occurrence by id or name (0 or `root`: the root), or the name of a component: its first occurrence.",
      "type": [
        "number",
        "string"
      ]
    },
    "OccurrencePath": {
      "description": "An exact placement path: 1 to 64 occurrence ids from the root down.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    },
    "OriginAxis": {
      "anyOf": [
        {
          "minLength": 1,
          "type": "string"
        },
        {
          "type": "object"
        }
      ],
      "description": "An axis to sit on: \"X\", \"Y\" or \"Z\", \"o:<ids>/origin/<item>\" (a placement's origin axis), a construction axis's name, or an axis definition object."
    },
    "OriginFace": {
      "anyOf": [
        {
          "$ref": "#/$defs/WorldPoint"
        },
        {
          "minLength": 1,
          "type": "string"
        }
      ],
      "description": "A point in world coordinates, or a face's name as model.faces lists it (1 to 16384 characters)."
    },
    "OriginFrame": {
      "description": "An explicit frame in world coordinates.",
      "properties": {
        "origin": {
          "anyOf": [
            {
              "$ref": "#/$defs/WorldPoint"
            }
          ],
          "description": "The frame's origin."
        },
        "x": {
          "anyOf": [
            {
              "$ref": "#/$defs/WorldDirection"
            }
          ],
          "description": "The frame's x axis. Default: chosen from z."
        },
        "z": {
          "anyOf": [
            {
              "$ref": "#/$defs/WorldDirection"
            }
          ],
          "description": "The frame's z axis."
        }
      },
      "required": [
        "origin",
        "z"
      ],
      "type": "object"
    },
    "OriginPlane": {
      "anyOf": [
        {
          "minLength": 1,
          "type": "string"
        },
        {
          "type": "object"
        }
      ],
      "description": "A plane to sit on: \"XY\", \"XZ\" or \"YZ\" (the design's own), \"o:<ids>/origin/<item>\" (a placement's origin plane), a construction plane's name, or a plane definition object."
    },
    "OriginX": {
      "anyOf": [
        {
          "$ref": "#/$defs/WorldDirection"
        },
        {
          "minLength": 1,
          "type": "string"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "reference"
                ]
              },
              {
                "required": [
                  "planar_face"
                ]
              }
            ]
          },
          "properties": {
            "face": {
              "anyOf": [
                {
                  "$ref": "#/$defs/WorldPoint"
                },
                {
                  "minLength": 1,
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        },
        {
          "anyOf": [
            {
              "additionalProperties": false,
              "properties": {
                "reference": {
                  "anyOf": [
                    {
                      "additionalProperties": false,
                      "properties": {
                        "name": {
                          "maxLength": 512,
                          "minLength": 1,
                          "type": "string"
                        },
                        "type": {
                          "enum": [
                            "edge"
                          ]
                        }
                      },
                      "required": [
                        "type",
                        "name"
                      ],
                      "type": "object"
                    },
                    {
                      "additionalProperties": false,
                      "properties": {
                        "name": {
                          "maxLength": 512,
                          "minLength": 1,
                          "type": "string"
                        },
                        "type": {
                          "enum": [
                            "cylinder"
                          ]
                        }
                      },
                      "required": [
                        "type",
                        "name"
                      ],
                      "type": "object"
                    },
                    {
                      "additionalProperties": false,
                      "properties": {
                        "end": {
                          "maxLength": 512,
                          "minLength": 1,
                          "type": "string"
                        },
                        "name": {
                          "maxLength": 512,
                          "minLength": 1,
                          "type": "string"
                        },
                        "type": {
                          "enum": [
                            "circle_center"
                          ]
                        }
                      },
                      "required": [
                        "type",
                        "name",
                        "end"
                      ],
                      "type": "object"
                    },
                    {
                      "additionalProperties": false,
                      "properties": {
                        "feature": {
                          "minimum": 1,
                          "type": "integer"
                        },
                        "type": {
                          "enum": [
                            "construction"
                          ]
                        }
                      },
                      "required": [
                        "type",
                        "feature"
                      ],
                      "type": "object"
                    },
                    {
                      "additionalProperties": false,
                      "properties": {
                        "feature": {
                          "minimum": 1,
                          "type": "integer"
                        },
                        "type": {
                          "enum": [
                            "construction_plane"
                          ]
                        }
                      },
                      "required": [
                        "type",
                        "feature"
                      ],
                      "type": "object"
                    },
                    {
                      "additionalProperties": false,
                      "properties": {
                        "curve": {
                          "maxLength": 512,
                          "minLength": 1,
                          "type": "string"
                        },
                        "sketch": {
                          "minimum": 1,
                          "type": "integer"
                        },
                        "type": {
                          "enum": [
                            "sketch_line"
                          ]
                        }
                      },
                      "required": [
                        "type",
                        "sketch",
                        "curve"
                      ],
                      "type": "object"
                    },
                    {
                      "additionalProperties": false,
                      "properties": {
                        "axis": {
                          "enum": [
                            "X",
                            "Y",
                            "Z"
                          ]
                        },
                        "type": {
                          "enum": [
                            "origin_axis"
                          ]
                        }
                      },
                      "required": [
                        "type",
                        "axis"
                      ],
                      "type": "object"
                    },
                    {
                      "additionalProperties": false,
                      "properties": {
                        "plane": {
                          "enum": [
                            "XY",
                            "XZ",
                            "YZ"
                          ]
                        },
                        "type": {
                          "enum": [
                            "origin_plane"
                          ]
                        }
                      },
                      "required": [
                        "type",
                        "plane"
                      ],
                      "type": "object"
                    }
                  ]
                },
                "reverse": {
                  "type": "boolean"
                }
              },
              "required": [
                "reference"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "planar_face": {
                  "maxLength": 512,
                  "minLength": 1,
                  "type": "string"
                },
                "reverse": {
                  "type": "boolean"
                }
              },
              "required": [
                "planar_face"
              ],
              "type": "object"
            }
          ]
        }
      ],
      "description": "A world direction, a face's name or {face}, or {reference: {type: construction, feature: id}} for a secondary construction axis on the origin's component. A two-point axis keeps the direction from its first point to its second. Point origins take only a direction."
    },
    "WorldDirection": {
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
          "properties": {
            "x": {
              "type": "number"
            },
            "y": {
              "type": "number"
            },
            "z": {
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
      "description": "A direction [x, y, z] or {x, y, z} of numbers below 1e9 in size, not the zero vector."
    },
    "WorldPoint": {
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
          "properties": {
            "x": {
              "type": "number"
            },
            "y": {
              "type": "number"
            },
            "z": {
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
      "description": "A point [x, y, z] in mm, or {x, y, z}, each number below 1e9 in size."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "allOf": [
    {
      "anyOf": [
        {
          "not": {
            "properties": {
              "x": {
                "anyOf": [
                  {
                    "required": [
                      "reference"
                    ]
                  },
                  {
                    "required": [
                      "planar_face"
                    ]
                  }
                ],
                "type": "object"
              }
            },
            "required": [
              "x"
            ],
            "type": "object"
          }
        },
        {
          "allOf": [
            {
              "properties": {
                "x": {
                  "anyOf": [
                    {
                      "additionalProperties": false,
                      "properties": {
                        "reference": {
                          "anyOf": [
                            {
                              "additionalProperties": false,
                              "properties": {
                                "name": {
                                  "maxLength": 512,
                                  "minLength": 1,
                                  "type": "string"
                                },
                                "type": {
                                  "enum": [
                                    "edge"
                                  ]
                                }
                              },
                              "required": [
                                "type",
                                "name"
                              ],
                              "type": "object"
                            },
                            {
                              "additionalProperties": false,
                              "properties": {
                                "name": {
                                  "maxLength": 512,
                                  "minLength": 1,
                                  "type": "string"
                                },
                                "type": {
                                  "enum": [
                                    "cylinder"
                                  ]
                                }
                              },
                              "required": [
                                "type",
                                "name"
                              ],
                              "type": "object"
                            },
                            {
                              "additionalProperties": false,
                              "properties": {
                                "end": {
                                  "maxLength": 512,
                                  "minLength": 1,
                                  "type": "string"
                                },
                                "name": {
                                  "maxLength": 512,
                                  "minLength": 1,
                                  "type": "string"
                                },
                                "type": {
                                  "enum": [
                                    "circle_center"
                                  ]
                                }
                              },
                              "required": [
                                "type",
                                "name",
                                "end"
                              ],
                              "type": "object"
                            },
                            {
                              "additionalProperties": false,
                              "properties": {
                                "feature": {
                                  "minimum": 1,
                                  "type": "integer"
                                },
                                "type": {
                                  "enum": [
                                    "construction"
                                  ]
                                }
                              },
                              "required": [
                                "type",
                                "feature"
                              ],
                              "type": "object"
                            },
                            {
                              "additionalProperties": false,
                              "properties": {
                                "feature": {
                                  "minimum": 1,
                                  "type": "integer"
                                },
                                "type": {
                                  "enum": [
                                    "construction_plane"
                                  ]
                                }
                              },
                              "required": [
                                "type",
                                "feature"
                              ],
                              "type": "object"
                            },
                            {
                              "additionalProperties": false,
                              "properties": {
                                "curve": {
                                  "maxLength": 512,
                                  "minLength": 1,
                                  "type": "string"
                                },
                                "sketch": {
                                  "minimum": 1,
                                  "type": "integer"
                                },
                                "type": {
                                  "enum": [
                                    "sketch_line"
                                  ]
                                }
                              },
                              "required": [
                                "type",
                                "sketch",
                                "curve"
                              ],
                              "type": "object"
                            },
                            {
                              "additionalProperties": false,
                              "properties": {
                                "axis": {
                                  "enum": [
                                    "X",
                                    "Y",
                                    "Z"
                                  ]
                                },
                                "type": {
                                  "enum": [
                                    "origin_axis"
                                  ]
                                }
                              },
                              "required": [
                                "type",
                                "axis"
                              ],
                              "type": "object"
                            },
                            {
                              "additionalProperties": false,
                              "properties": {
                                "plane": {
                                  "enum": [
                                    "XY",
                                    "XZ",
                                    "YZ"
                                  ]
                                },
                                "type": {
                                  "enum": [
                                    "origin_plane"
                                  ]
                                }
                              },
                              "required": [
                                "type",
                                "plane"
                              ],
                              "type": "object"
                            }
                          ]
                        },
                        "reverse": {
                          "type": "boolean"
                        }
                      },
                      "required": [
                        "reference"
                      ],
                      "type": "object"
                    },
                    {
                      "additionalProperties": false,
                      "properties": {
                        "planar_face": {
                          "maxLength": 512,
                          "minLength": 1,
                          "type": "string"
                        },
                        "reverse": {
                          "type": "boolean"
                        }
                      },
                      "required": [
                        "planar_face"
                      ],
                      "type": "object"
                    }
                  ]
                }
              }
            },
            {
              "anyOf": [
                {
                  "required": [
                    "sketch"
                  ]
                },
                {
                  "required": [
                    "plane"
                  ]
                },
                {
                  "not": {
                    "anyOf": [
                      {
                        "required": [
                          "edge"
                        ]
                      },
                      {
                        "required": [
                          "point"
                        ]
                      }
                    ]
                  },
                  "required": [
                    "axis"
                  ]
                },
                {
                  "properties": {
                    "face": {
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
                          "properties": {
                            "x": {
                              "type": "number"
                            },
                            "y": {
                              "type": "number"
                            },
                            "z": {
                              "type": "number"
                            }
                          },
                          "required": [
                            "x",
                            "y",
                            "z"
                          ],
                          "type": "object"
                        },
                        {
                          "type": "string"
                        }
                      ]
                    }
                  },
                  "required": [
                    "face"
                  ]
                },
                {
                  "properties": {
                    "circle": {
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
                          "properties": {
                            "x": {
                              "type": "number"
                            },
                            "y": {
                              "type": "number"
                            },
                            "z": {
                              "type": "number"
                            }
                          },
                          "required": [
                            "x",
                            "y",
                            "z"
                          ],
                          "type": "object"
                        },
                        {
                          "type": "string"
                        }
                      ]
                    }
                  },
                  "required": [
                    "circle"
                  ]
                }
              ]
            }
          ]
        }
      ]
    },
    {
      "anyOf": [
        {
          "not": {
            "required": [
              "faces"
            ]
          },
          "properties": {
            "snap": {
              "type": "null"
            }
          }
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "face"
                ]
              },
              {
                "required": [
                  "circle"
                ]
              },
              {
                "required": [
                  "edge"
                ]
              },
              {
                "required": [
                  "point"
                ]
              },
              {
                "required": [
                  "frame"
                ]
              },
              {
                "required": [
                  "plane"
                ]
              },
              {
                "required": [
                  "axis"
                ]
              },
              {
                "required": [
                  "sketch"
                ]
              },
              {
                "required": [
                  "curve"
                ]
              },
              {
                "required": [
                  "end"
                ]
              }
            ]
          },
          "properties": {
            "x": {
              "type": "null"
            },
            "z": {
              "type": "null"
            }
          },
          "required": [
            "faces"
          ]
        }
      ]
    }
  ],
  "anyOf": [
    {
      "required": [
        "face"
      ]
    },
    {
      "required": [
        "circle"
      ]
    },
    {
      "required": [
        "edge"
      ]
    },
    {
      "required": [
        "point"
      ]
    },
    {
      "required": [
        "sketch"
      ]
    },
    {
      "required": [
        "plane"
      ]
    },
    {
      "required": [
        "axis"
      ]
    },
    {
      "required": [
        "frame"
      ]
    },
    {
      "required": [
        "faces"
      ]
    }
  ],
  "description": "Make a named joint origin: a frame on a face, a round edge, an edge, a point, or given\noutright, that joints can then take for a side by its name. Give one of `face`, `circle`,\n`edge`, `point` or `frame`; a face or circle given by its name is found again by name, so the\norigin follows its face as the design changes. Keys that apply only to some of these (`on` and\n`corner` to an edge; `end` to a circle) are read only then. `body` puts the origin on that\nbody's placement.",
  "properties": {
    "axis": {
      "$ref": "#/$defs/OriginAxis",
      "description": "The axis to sit on: `X`, `Y` or `Z`, `o:<ids>/origin/<item>` (a placement's origin axis),\na construction axis's name, or an axis definition object. Read when no `edge` or `point`\nis given, after `plane`."
    },
    "body": {
      "default": null,
      "description": "The body the origin is on, by its name as `model.bodies` lists it: the origin goes on that\nbody's placement, even where another part is as near the point (a copy's name says which\ncopy; the body's own name, its placement nearest the point). With `occurrence` or `path`:\na body of that placement. Also the body a face name is on.",
      "type": [
        "string",
        "null"
      ]
    },
    "circle": {
      "$ref": "#/$defs/OriginFace",
      "description": "The centre of a round end: a point on its wall or rim, the end's centre, or the round\nface's name. The usual form for a hole, which it follows when the part changes."
    },
    "corner": {
      "anyOf": [
        {
          "$ref": "#/$defs/WorldPoint"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `edge`: a point near one end of the edge, for the corner there (x and y along its two\nedges into the face), found again by name."
    },
    "curve": {
      "description": "With `sketch`: a circle, arc or ellipse curve id whose centre the origin snaps to.",
      "type": [
        "string",
        "null"
      ]
    },
    "edge": {
      "$ref": "#/$defs/WorldPoint",
      "description": "A point on an edge of a planar face: the edge's middle, z out of the face, y into it. On a\nround edge that is a point on the rim, not the centre: use `circle` for a hole."
    },
    "end": {
      "description": "With `circle`: the end, by the name of the face across its rim there. Default: the end\nnearer the pick. Refused for any other origin; for a circle given as a point with `z` it\nis not checked.",
      "type": "string"
    },
    "export_frame": {
      "description": "Robot exports write the origin as a frame of its own: an empty link on a fixed joint.\nDefault false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "face": {
      "$ref": "#/$defs/OriginFace",
      "description": "The centre of a planar face, or a round end of a round face: a point on it, or its name.\nThe first of `face` and `circle` given by name wins; then the first given as a point of\n`face`, `circle`, `edge` and `point`."
    },
    "faces": {
      "description": "Two distinct parallel planar faces of one occurrence, a world point on each. Defines the\nmidplane, independent of their order. Do not also give another reference, `x` or `z`.",
      "items": {
        "$ref": "#/$defs/WorldPoint"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "frame": {
      "$ref": "#/$defs/OriginFrame",
      "description": "An explicit frame, read only when no point is given in `face`, `circle`, `edge` or `point`."
    },
    "name": {
      "default": null,
      "description": "The origin's name. Default: `Joint Origin` and the first number no origin's name has.\nBlank text gives the default. A name already taken is refused.",
      "type": [
        "string",
        "null"
      ]
    },
    "occurrence": {
      "$ref": "#/$defs/OccurrenceKey",
      "description": "The occurrence the origin is on, by id or name. Default: the placement of `body`, else\nfound from the point, or the named face's component."
    },
    "on": {
      "anyOf": [
        {
          "$ref": "#/$defs/WorldPoint"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `edge`: a point on the face to use. Default: the larger planar face beside the edge."
    },
    "past_chamfer": {
      "description": "With `circle` on a hole's cylindrical wall: reach the flat end over widening internal\ncones. Default false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "path": {
      "anyOf": [
        {
          "$ref": "#/$defs/OccurrencePath"
        },
        {
          "type": "null"
        }
      ],
      "description": "The placement picked on: occurrence ids from the top of the assembly down, ending at\n`occurrence`, so a part in a sub-assembly placed more than once is on that copy. Default:\nthe occurrence's first placement, or with no occurrence the placement of `body` or else\nthe placement nearest the pick."
    },
    "plane": {
      "$ref": "#/$defs/OriginPlane",
      "description": "The plane to sit on: `XY`, `XZ` or `YZ` (the design's own), `o:<ids>/origin/<item>` (a\nplacement's origin plane), a construction plane's name, or a plane definition object. Read\nbefore the other keys: an origin with `plane` sits on the plane."
    },
    "point": {
      "$ref": "#/$defs/OriginFace",
      "description": "A point: the frame's origin there, z along `z` (default: the world's z), x along `x`. It is\nfixed in the part unless `slot_faces` names a slot opening. Use `circle` for a hole.\nOr with `sketch`, a sketch point id (e.g. `c1.center`, `p1`, `origin`), which follows the\nsketch."
    },
    "sketch": {
      "$ref": "#/$defs/IdOrName",
      "description": "A sketch on the component, by id or name, paired with `point` (a point id or\n`<curve>.center`) or `curve` (a circle, arc or ellipse id)."
    },
    "slot_faces": {
      "description": "With `point`, follow the middle of a straight slot by the names of the face around\nthe opening and the two round walls.",
      "items": {
        "type": "string"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "snap": {
      "anyOf": [
        {
          "$ref": "#/$defs/BetweenFacesSnap"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `faces`: an optional snap reference on the same occurrence whose resolved point is\nprojected onto the midplane between the two faces (a hole circle, face, edge, point,\nsketch point, plane, axis, frame, or named origin — not another `faces`)."
    },
    "x": {
      "anyOf": [
        {
          "$ref": "#/$defs/OriginX"
        },
        {
          "type": "null"
        }
      ],
      "description": "The frame's x, its turn about z: a direction, a face's name or {face}. Read for a `face`,\na `circle` and a `point` (a direction there). Default: chosen from z alone, or the x the\nface's frame has now."
    },
    "z": {
      "anyOf": [
        {
          "$ref": "#/$defs/WorldDirection"
        },
        {
          "type": "null"
        }
      ],
      "description": "The frame's z, a direction in world coordinates, instead of the face's normal. Read for an\n`edge` (then along the edge when it runs that way), a `circle` given as a point (the way\nout of its end) and a `point`."
    }
  },
  "title": "MakeJointOriginParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.origin\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` origin ` | ` string ` | Yes | The new joint origin's name, as joints take it for a side. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of (` string `) | No | A \`face\` point on the border between faces: which one was taken, and the others there. Left out when there is none. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `joint.origin` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "origin": {
      "description": "The new joint origin's name, as joints take it for a side.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warnings": {
      "description": "A `face` point on the border between faces: which one was taken, and the others there. Left\nout when there is none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "origin"
  ],
  "title": "MakeJointOriginResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name?, export_frame?: bool (robot exports write it as a frame of its own), occurrence?: id|name (default: from `body`, from the pick, or the named face's or sketch's component), path?: [occurrence ids from the root] (the placement picked on, ending at the occurrence: a part in a sub-assembly placed more than once is then on that copy; default: the occurrence's first placement, or with no occurrence the placement of `body` or nearest the pick), face: [x,y,z] | "<name>" (centre of a planar face, or a round end of a round face) | circle: [x,y,z] | "<name>" (centre of a round end: a point on its wall or rim, the end's centre, or the round face's name as model.faces lists it) | edge: [x,y,z] (a point on an edge of a planar face: the edge's middle, z out of the face, y into it; on?: [x,y,z] a point on the face (default: the larger planar face beside the edge); corner?: [x,y,z] near one end: the corner there, x and y along its two edges into the face; found again by name, so it follows the face as it changes size; z?: [x,y,z] the frame's z instead of the face's normal, along the edge when it runs that way, x chosen from z: an edge or corner picked as it is, kept as a point where it can't be found by name) | faces: [[x,y,z],[x,y,z]] (two parallel planar faces of this part, one point on each: the plane midway between them, kept by the faces' names; optional snap?: a joint origin reference on the same occurrence whose resolved point is projected onto that midplane, e.g. a hole circle, face, edge, sketch point or named origin) | point: [x,y,z], z?: [x,y,z] (fixed in the part unless slot_faces names a slot opening, so give a hole as circle), slot_faces?: [rim, wall, wall] (the names of one opening and its two round walls, to follow the middle of a straight slot) | sketch: id|name, point: "<point id or curve.center>" | curve: "<circle/arc/ellipse id>" (a solved sketch point, z along the sketch's normal, re-resolved on every solve so it follows parameter changes) | plane: "XY"|"XZ"|"YZ"|"o:<ids>/origin/<item>"|"<name>" | axis: "X"|"Y"|"Z"|"o:<ids>/origin/<item>"|"<name>"; a circle's z?: [x,y,z] (the way out of the round edge, picked at its centre or on its rim or wall: its end by name when that is the frame it shows, else a point at its centre); body?: the body the origin is on, by its name as model.bodies lists it (a copy's name says which copy; its own name, its placement nearest the pick; with occurrence or path, a body of that placement), and the body a face name is on; end?: "<name>" (a circle's end: the face across its rim there; default the end nearer the pick); x?: [x,y,z] (a direction, world) | "<face name>" | {face: [x,y,z]} (the frame's x: a direction, a plane's normal, or the way to another hole's axis; keeps a round origin's turn; a point's x is a direction, laid square to its z, default: chosen from z alone). Faces and sketch points are kept by identity: the origin follows its face, circle or sketch point when the design changes; warnings?: [string] (a face point on the border between faces: the face taken and the others there)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "joint_origin",
  "id": "joint.origin",
  "label": "Joint Origin",
  "panel": "CREATE",
  "params": "name?, export_frame?: bool (robot exports write it as a frame of its own), occurrence?: id|name (default: from `body`, from the pick, or the named face's or sketch's component), path?: [occurrence ids from the root] (the placement picked on, ending at the occurrence: a part in a sub-assembly placed more than once is then on that copy; default: the occurrence's first placement, or with no occurrence the placement of `body` or nearest the pick), face: [x,y,z] | \"<name>\" (centre of a planar face, or a round end of a round face) | circle: [x,y,z] | \"<name>\" (centre of a round end: a point on its wall or rim, the end's centre, or the round face's name as model.faces lists it) | edge: [x,y,z] (a point on an edge of a planar face: the edge's middle, z out of the face, y into it; on?: [x,y,z] a point on the face (default: the larger planar face beside the edge); corner?: [x,y,z] near one end: the corner there, x and y along its two edges into the face; found again by name, so it follows the face as it changes size; z?: [x,y,z] the frame's z instead of the face's normal, along the edge when it runs that way, x chosen from z: an edge or corner picked as it is, kept as a point where it can't be found by name) | faces: [[x,y,z],[x,y,z]] (two parallel planar faces of this part, one point on each: the plane midway between them, kept by the faces' names; optional snap?: a joint origin reference on the same occurrence whose resolved point is projected onto that midplane, e.g. a hole circle, face, edge, sketch point or named origin) | point: [x,y,z], z?: [x,y,z] (fixed in the part unless slot_faces names a slot opening, so give a hole as circle), slot_faces?: [rim, wall, wall] (the names of one opening and its two round walls, to follow the middle of a straight slot) | sketch: id|name, point: \"<point id or curve.center>\" | curve: \"<circle/arc/ellipse id>\" (a solved sketch point, z along the sketch's normal, re-resolved on every solve so it follows parameter changes) | plane: \"XY\"|\"XZ\"|\"YZ\"|\"o:<ids>/origin/<item>\"|\"<name>\" | axis: \"X\"|\"Y\"|\"Z\"|\"o:<ids>/origin/<item>\"|\"<name>\"; a circle's z?: [x,y,z] (the way out of the round edge, picked at its centre or on its rim or wall: its end by name when that is the frame it shows, else a point at its centre); body?: the body the origin is on, by its name as model.bodies lists it (a copy's name says which copy; its own name, its placement nearest the pick; with occurrence or path, a body of that placement), and the body a face name is on; end?: \"<name>\" (a circle's end: the face across its rim there; default the end nearer the pick); x?: [x,y,z] (a direction, world) | \"<face name>\" | {face: [x,y,z]} (the frame's x: a direction, a plane's normal, or the way to another hole's axis; keeps a round origin's turn; a point's x is a direction, laid square to its z, default: chosen from z alone). Faces and sketch points are kept by identity: the origin follows its face, circle or sketch point when the design changes; warnings?: [string] (a face point on the border between faces: the face taken and the others there)",
  "ribbon": [
    {
      "group": "Joints",
      "in_menu": false,
      "label": "Joint Origin",
      "tab": "Assemble"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | metadata changed | input: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | metadata changed | input: modified |
| 0.48.1 | unchanged | input: modified, output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
