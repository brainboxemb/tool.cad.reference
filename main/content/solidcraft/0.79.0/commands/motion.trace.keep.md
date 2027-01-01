{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "motion.trace.keep",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/motion.trace.keep.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/motion.trace.keep.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/motion.trace.keep.json)

## Input JSON Schema

Keep a trace as a spline in a new 3D sketch of the root component. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | ` number \| string ` \| ` array ` of (` integer `) | Yes | The part the point is on: an occurrence's id (a number) or name (0 or "root": the root), at its first placement, or an occurrence path of ids (one instance inside sub-assemblies, at most 64). |  |
| ` point ` | ` array ` of (` number `) \| ` object ` | Yes | The traced point, in world coordinates (mm) where the parts are placed now: \[x, y, z\] or \{x, y, z\}, smaller than 1e7 mm from the origin. |  |
| ` auto_update ` | ` boolean \| null ` | No | True: the spline follows later edits of the mechanism and of the motion. False: a fixed curve. Default: true. | default: ` null ` |
| ` from ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | With \`joint\`: the value the motion starts at. |  |
| ` index ` | ` integer \| null ` | No | With \`joint\`: which of its values is driven (0 for a revolute's angle), below the joint's value count. Default: 0. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` joint ` | [` JointRef `](#input-json-schema-type-jointref) | No | The joint to drive, with \`from\` and \`to\`. |  |
| ` name ` | ` string \| null ` | No | The new sketch's name; blank text is read as no name. Default: "Motion Trace" and the first number no feature's name has. | default: ` null ` |
| ` point_ref ` | [` JointOrigin `](#input-json-schema-type-jointorigin) \| ` null ` | No | With \`auto\_update\`: the traced point as a joint origin snap on the traced occurrence, kept in place of \`point\` (it must resolve to \`point\`). Default: \`point\` in the occurrence's coordinates. |  |
| ` samples ` | ` number ` | No | How many points the motion is sampled at: 2 to 500 (a fraction rounds). Default: the study's steps + 1, or 100 for a joint. | minimum: ` 2 `; maximum: ` 500.0 ` |
| ` study ` | ` number \| string ` | No | The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first. |  |
| ` to ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | With \`joint\`: the value the motion ends at. |  |


### Structure: ` occurrence `

- ` anyOf 1 ` — ` number \| string `
- ` anyOf 2 ` — ` array ` of (` integer `): maxItems: ` 64 `
    - ` Array item ` — ` integer `: minimum: ` 0 `

### Structure: ` point `

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object)
    - ` y ` — ` number ` (required in this object)
    - ` z ` — ` number ` (required in this object)

### Structure: ` point_ref `

- ` anyOf 1 ` — [` JointOrigin `](#input-json-schema-type-jointorigin)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type BetweenFacesSnap

` string ` \| ` object `

A snap reference on the same occurrence whose resolved point is projected onto the midplane between \`faces\`: a named joint origin or an origin object (face, circle, edge, point, sketch, plane, axis or frame), not another \`faces\`.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type JointOrigin

` string ` \| ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified `

A joint origin, as joint.create takes a side: a joint origin's name, or an object with occurrence and face, circle, edge or point (world coordinates, or a face's name), with path?, z?, x?, end?, past\_chamfer?, on?, corner?, with \`faces\` (two world points on one occurrence, plus optional \`snap\` projected onto their midplane), or with a frame \{origin, z, x?\}.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified `
    - ` faces ` — ` array ` of ([` WorldPoint `](#input-json-schema-type-worldpoint)): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
    - ` past_chamfer ` — ` boolean `: default: ` false `
    - ` snap ` — [` BetweenFacesSnap `](#input-json-schema-type-betweenfacessnap) \| ` null `
        - ` anyOf 1 ` — [` BetweenFacesSnap `](#input-json-schema-type-betweenfacessnap)
        - ` anyOf 2 ` — ` null `
    - ` allOf 1 ` — ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified `
        - ` anyOf 1 ` — ` not specified `
        - ` anyOf 2 ` — ` not specified ` & ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified `
            - ` allOf 1 ` — ` not specified `
                - Further nesting: see exact JSON Schema.
            - ` allOf 2 ` — ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified `
                - Further nesting: see exact JSON Schema.
    - ` allOf 2 ` — ` not specified ` \| ` not specified `
        - ` anyOf 1 ` — ` not specified `
            - ` snap ` — ` null `
        - ` anyOf 2 ` — ` not specified `
            - ` x ` — ` null `
            - ` z ` — ` null `

#### Input JSON Schema type JointRef

` number \| string `

A joint's id (a number) or its name.


#### Input JSON Schema type JointValue

` number ` \| ` string `

A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as "width / 2" or "30 deg".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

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
    "JointOrigin": {
      "anyOf": [
        {
          "minLength": 1,
          "type": "string"
        },
        {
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
          "properties": {
            "faces": {
              "items": {
                "$ref": "#/$defs/WorldPoint"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "past_chamfer": {
              "default": false,
              "type": "boolean"
            },
            "snap": {
              "anyOf": [
                {
                  "$ref": "#/$defs/BetweenFacesSnap"
                },
                {
                  "type": "null"
                }
              ]
            }
          },
          "type": "object"
        }
      ],
      "description": "A joint origin, as joint.create takes a side: a joint origin's name, or an object with occurrence and face, circle, edge or point (world coordinates, or a face's name), with path?, z?, x?, end?, past_chamfer?, on?, corner?, with `faces` (two world points on one occurrence, plus optional `snap` projected onto their midplane), or with a frame {origin, z, x?}."
    },
    "JointRef": {
      "description": "A joint's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "JointValue": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "type": "string"
        }
      ],
      "description": "A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as \"width / 2\" or \"30 deg\"."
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
  "description": "Keep a trace as a spline in a new 3D sketch of the root component. One undo step.",
  "properties": {
    "auto_update": {
      "default": null,
      "description": "True: the spline follows later edits of the mechanism and of the motion. False: a fixed\ncurve. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "from": {
      "$ref": "#/$defs/JointValue",
      "description": "With `joint`: the value the motion starts at."
    },
    "index": {
      "default": null,
      "description": "With `joint`: which of its values is driven (0 for a revolute's angle), below the joint's\nvalue count. Default: 0.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "joint": {
      "$ref": "#/$defs/JointRef",
      "description": "The joint to drive, with `from` and `to`."
    },
    "name": {
      "default": null,
      "description": "The new sketch's name; blank text is read as no name. Default: \"Motion Trace\" and the\nfirst number no feature's name has.",
      "type": [
        "string",
        "null"
      ]
    },
    "occurrence": {
      "anyOf": [
        {
          "type": [
            "number",
            "string"
          ]
        },
        {
          "items": {
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 64,
          "type": "array"
        }
      ],
      "description": "The part the point is on: an occurrence's id (a number) or name (0 or \"root\": the root), at its first placement, or an occurrence path of ids (one instance inside sub-assemblies, at most 64)."
    },
    "point": {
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
      "description": "The traced point, in world coordinates (mm) where the parts are placed now: [x, y, z] or {x, y, z}, smaller than 1e7 mm from the origin."
    },
    "point_ref": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointOrigin"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `auto_update`: the traced point as a joint origin snap on the traced occurrence, kept\nin place of `point` (it must resolve to `point`). Default: `point` in the occurrence's\ncoordinates."
    },
    "samples": {
      "description": "How many points the motion is sampled at: 2 to 500 (a fraction rounds). Default: the study's steps + 1, or 100 for a joint.",
      "maximum": 500.0,
      "minimum": 2,
      "type": "number"
    },
    "study": {
      "description": "The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first.",
      "type": [
        "number",
        "string"
      ]
    },
    "to": {
      "$ref": "#/$defs/JointValue",
      "description": "With `joint`: the value the motion ends at."
    }
  },
  "required": [
    "occurrence",
    "point"
  ],
  "title": "KeepTraceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`motion.trace.keep\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The spline's curve id. |  |
| ` name ` | ` string ` | Yes | The new sketch's name. |  |
| ` occurrence ` | ` string ` | Yes | The traced occurrence, by name ("root" for the root). |  |
| ` points ` | ` integer ` | Yes | How many points the spline runs through: the samples, less those where the point stood still. | minimum: ` 0 `; format: ` "uint" ` |
| ` samples ` | ` integer ` | Yes | How many samples were taken. | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | ` integer ` | Yes | The new sketch's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` stopped_at ` | ` integer \| null ` | Yes | The sample where the motion stopped short, or \`null\`: the trace ends there. | minimum: ` 0 `; format: ` "uint" ` |
| ` stopped_by_contact ` | [` ContactStop `](#output-json-schema-type-contactstop) \| ` null ` | Yes | Where contact stopped the joints, or \`null\`. |  |
| ` stopped_by_loop ` | [` LoopStop `](#output-json-schema-type-loopstop) \| ` null ` | Yes | Where a loop stopped the joints, or \`null\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` unmoved ` | ` array ` of ([` UnmovedJoint `](#output-json-schema-type-unmovedjoint)) | No | When the point never moves: the driven joints that can move nothing, and why, as \`motion.play\` lists them (a joint whose picked face is gone, a suppressed joint). |  |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` stopped_by_contact `

- ` anyOf 1 ` — [` ContactStop `](#output-json-schema-type-contactstop)
- ` anyOf 2 ` — ` null `

### Structure: ` stopped_by_loop `

- ` anyOf 1 ` — [` LoopStop `](#output-json-schema-type-loopstop)
- ` anyOf 2 ` — ` null `

### Structure: ` unmoved `

- ` Array item ` — [` UnmovedJoint `](#output-json-schema-type-unmovedjoint)

### Referenced types

#### Output JSON Schema type ContactStop

` object `

Where contact stopped the joints: two parts touched.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The two parts, by name. |  |
| ` b ` | ` string ` | Yes |  |  |
| ` fraction ` | ` number ` | Yes | How far the joints got towards the values asked for, from 0 to 1. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LoopStop

` object `

Where a closed loop of joints could no longer close.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fraction ` | ` number ` | Yes | How far the joints got towards the values asked for, from 0 to 1. | format: ` "double" ` |
| ` joint ` | ` string ` | Yes | The joint whose loop opens first, by name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type UnmovedJoint

` object `

A keyed joint that can move nothing, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string \| null ` | Yes | Its name, or \`null\` when the joint is gone. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ContactStop": {
      "description": "Where contact stopped the joints: two parts touched.",
      "properties": {
        "a": {
          "description": "The two parts, by name.",
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "How far the joints got towards the values asked for, from 0 to 1.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "a",
        "b",
        "fraction"
      ],
      "type": "object"
    },
    "LoopStop": {
      "description": "Where a closed loop of joints could no longer close.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "How far the joints got towards the values asked for, from 0 to 1.",
          "format": "double",
          "type": "number"
        },
        "joint": {
          "description": "The joint whose loop opens first, by name.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "fraction"
      ],
      "type": "object"
    },
    "UnmovedJoint": {
      "description": "A keyed joint that can move nothing, and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name, or `null` when the joint is gone.",
          "type": [
            "string",
            "null"
          ]
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `motion.trace.keep` returns.",
  "properties": {
    "curves": {
      "description": "The spline's curve id.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The new sketch's name.",
      "type": "string"
    },
    "occurrence": {
      "description": "The traced occurrence, by name (\"root\" for the root).",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "points": {
      "description": "How many points the spline runs through: the samples, less those where the point stood\nstill.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "samples": {
      "description": "How many samples were taken.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "sketch": {
      "description": "The new sketch's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "stopped_at": {
      "description": "The sample where the motion stopped short, or `null`: the trace ends there.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "stopped_by_contact": {
      "anyOf": [
        {
          "$ref": "#/$defs/ContactStop"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where contact stopped the joints, or `null`."
    },
    "stopped_by_loop": {
      "anyOf": [
        {
          "$ref": "#/$defs/LoopStop"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where a loop stopped the joints, or `null`."
    },
    "unmoved": {
      "description": "When the point never moves: the driven joints that can move nothing, and why, as\n`motion.play` lists them (a joint whose picked face is gone, a suppressed joint).",
      "items": {
        "$ref": "#/$defs/UnmovedJoint"
      },
      "type": "array"
    }
  },
  "required": [
    "occurrence",
    "samples",
    "stopped_at",
    "stopped_by_loop",
    "stopped_by_contact",
    "sketch",
    "name",
    "curves",
    "points"
  ],
  "title": "MotionTraceKept",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrence: id|name, or an occurrence path [ids] (an instance inside sub-assemblies); point: [x,y,z] world point on it, where it is placed now; study: id|name, or joint: id|name with from and to (degrees for angles, mm for distances, or expressions) and index? (which value, default 0); samples? (2…500, default the study's steps + 1, or 100) - the point's path as the study plays or the joint is driven, closed loops following; name? (default Motion TraceN); auto_update?: bool (default true); point_ref?: joint origin snap - keeps the trace as a root 3D sketch spline. Associative curves follow mechanism and driving-input edits; false keeps a fixed curve. point_ref retains a geometry snap; otherwise point is retained in component coordinates → sketch, name, curves, points
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "trace",
  "id": "motion.trace.keep",
  "label": "Keep Motion Trace",
  "panel": "",
  "params": "occurrence: id|name, or an occurrence path [ids] (an instance inside sub-assemblies); point: [x,y,z] world point on it, where it is placed now; study: id|name, or joint: id|name with from and to (degrees for angles, mm for distances, or expressions) and index? (which value, default 0); samples? (2…500, default the study's steps + 1, or 100) - the point's path as the study plays or the joint is driven, closed loops following; name? (default Motion TraceN); auto_update?: bool (default true); point_ref?: joint origin snap - keeps the trace as a root 3D sketch spline. Associative curves follow mechanism and driving-input edits; false keeps a fixed curve. point_ref retains a geometry snap; otherwise point is retained in component coordinates → sketch, name, curves, points",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | input: modified, output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
