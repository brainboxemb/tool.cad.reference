{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "solid.combine — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-solid.combine.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/solid.combine.md)

[Current command](../commands/solid.combine.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/BetweenFacesSnap ` | See value pair 1 | See value pair 1 |
| ` /$defs/CombineConstraintParam ` | See value pair 2 | See value pair 2 |
| ` /$defs/CombineRefArg ` | See value pair 3 | See value pair 3 |
| ` /$defs/ConstraintType ` | See value pair 4 | See value pair 4 |
| ` /$defs/JointOriginArg ` | See value pair 5 | See value pair 5 |
| ` /$defs/JointValue ` | See value pair 6 | See value pair 6 |
| ` /$defs/OccurrencePath ` | **Not present** | ` {"description": "An exact placement path: 1 to 64 occurrence ids from the root down.", "items": {"maximum": 18446744073709551615, "minimum": 0, "type": "integer"}, "maxItems": 64, "minItems": 1, "type": "array"} ` |
| ` /$defs/WorldPoint ` | See value pair 8 | See value pair 8 |
| ` /properties/placement ` | See value pair 9 | See value pair 9 |

#### Value pair 1: ` /$defs/BetweenFacesSnap `

**0.52.0**

Not present.

**0.53.0**

```json
{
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
}
```

#### Value pair 2: ` /$defs/CombineConstraintParam `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "additionalProperties": false,
  "description": "One constraint of a Combine's `placement` (#23542): a rule between a reference on the target\nand one on the tool, as `assembly.constraint.create` takes its `a` and `b`.",
  "properties": {
    "angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointValue"
        },
        {
          "type": "null"
        }
      ],
      "description": "An angle rule's angle, in degrees or an expression (needed for angle)."
    },
    "flip": {
      "default": null,
      "description": "Turn the tool over: its reference along the target's instead of the way the rule puts it.\nDefault: a mate is against, a flush along, the others as the bodies face now.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointValue"
        },
        {
          "type": "null"
        }
      ],
      "description": "The gap from the target's reference to the tool's, in mm or an expression (needed for\ndistance; a tangent's is on top of the radius). Default: 0."
    },
    "target": {
      "$ref": "#/$defs/CombineRefArg",
      "description": "The reference on the target, which stays: a joint origin as joint.create takes a side."
    },
    "tool": {
      "$ref": "#/$defs/CombineRefArg",
      "description": "The reference on the tool, which moves."
    },
    "type": {
      "$ref": "#/$defs/ConstraintType",
      "description": "The rule, as assembly.constraint.create takes it."
    }
  },
  "required": [
    "type",
    "target",
    "tool"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/CombineRefArg `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/JointOriginArg"
    },
    {
      "properties": {
        "inside": {
          "items": {
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "occurrence": {
          "minimum": 0,
          "type": "integer"
        },
        "snap": {
          "type": "object"
        }
      },
      "required": [
        "occurrence",
        "snap"
      ],
      "type": "object"
    }
  ],
  "description": "A reference: a joint origin as joint.create takes a side, or one as the Combine feature saves it ({occurrence, inside?, snap})."
}
```

#### Value pair 4: ` /$defs/ConstraintType `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "The rule: mate (two planes against each other), flush (two planes facing the same way), distance (a plane or a point `offset` from a plane), concentric (two round faces on one axis), insert (two round edges at one centre: only a turn is left), parallel, perpendicular, angle (two planes or axes), tangent (a cylinder resting on a plane), point_on_axis, or center (a plane aligned to the midplane of two parallel faces; at least one side needs `faces`). Case, spaces, `_` and `-` are ignored; coincident, axis and centered are also taken.",
  "minLength": 1,
  "type": "string"
}
```

#### Value pair 5: ` /$defs/JointOriginArg `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "anyOf": [
    {
      "description": "The name of a joint origin.",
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
        "axis": {
          "anyOf": [
            {
              "minLength": 1,
              "type": "string"
            },
            {
              "type": "object"
            }
          ],
          "description": "The axis to sit on: \"X\", \"Y\" or \"Z\", \"o:<ids>/origin/<item>\" (a placement's origin axis), a construction axis's name, or an axis definition object."
        },
        "body": {
          "description": "The body a face name is on.",
          "type": "string"
        },
        "circle": {
          "anyOf": [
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
              ]
            },
            {
              "type": "string"
            }
          ],
          "description": "The centre of a round end: a point [x, y, z] on its wall, rim or centre, or the round face's name."
        },
        "corner": {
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
          "description": "An edge origin: a point near one end of the edge, for the corner there."
        },
        "curve": {
          "description": "With sketch: a circle, arc or ellipse curve id whose centre the origin snaps to.",
          "minLength": 1,
          "type": "string"
        },
        "edge": {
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
          "description": "A point [x, y, z] on an edge of a planar face."
        },
        "end": {
          "description": "A circle's end: the name of the face across its rim there.",
          "type": "string"
        },
        "face": {
          "anyOf": [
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
              ]
            },
            {
              "type": "string"
            }
          ],
          "description": "The centre of a planar face, or a round end of a round face: a point on it [x, y, z], or its name."
        },
        "faces": {
          "allOf": [
            {
              "items": {
                "$ref": "#/$defs/WorldPoint"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            }
          ],
          "description": "Two distinct parallel planar faces of one occurrence, a world point on each. Defines the midplane, independent of their order. Do not also give another reference, x or z."
        },
        "frame": {
          "description": "An explicit frame {origin: [x, y, z], z: [x, y, z], x?: [x, y, z]}.",
          "type": "object"
        },
        "occurrence": {
          "description": "The occurrence the origin is on, by id or name. Default: found from the point, or the named face's or sketch's component.",
          "type": [
            "number",
            "string"
          ]
        },
        "on": {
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
          "description": "An edge origin: a point on the face to use."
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
          "description": "The placement picked, as occurrence ids from the top of the assembly down to occurrence: says which copy of a sub-assembly placed more than once."
        },
        "plane": {
          "anyOf": [
            {
              "minLength": 1,
              "type": "string"
            },
            {
              "type": "object"
            }
          ],
          "description": "The plane to sit on: \"XY\", \"XZ\" or \"YZ\" (the design's own), \"o:<ids>/origin/<item>\" (a placement's origin plane), a construction plane's name, or a plane definition object."
        },
        "point": {
          "anyOf": [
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
              ]
            },
            {
              "minLength": 1,
              "type": "string"
            }
          ],
          "description": "A point [x, y, z], or with sketch a sketch point id (e.g. \"c1.center\", \"p1\", \"origin\")."
        },
        "sketch": {
          "description": "A sketch on the component, by id or name, paired with point or curve.",
          "type": [
            "number",
            "string"
          ]
        },
        "snap": {
          "allOf": [
            {
              "anyOf": [
                {
                  "$ref": "#/$defs/BetweenFacesSnap"
                },
                {
                  "type": "null"
                }
              ]
            }
          ],
          "description": "With `faces`: an optional snap reference on the same occurrence whose resolved point is projected onto the midplane."
        },
        "x": {
          "anyOf": [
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
              ]
            },
            {
              "type": "string"
            },
            {
              "type": "object"
            },
            {
              "type": "null"
            }
          ],
          "description": "The frame's turn about z: a direction [x, y, z], a face's name or {face: [x, y, z]}. Null is omitted."
        },
        "z": {
          "anyOf": [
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
              ]
            },
            {
              "type": "null"
            }
          ],
          "description": "The frame's z axis, a direction [x, y, z], where it is not the face's normal. Null is omitted."
        }
      },
      "type": "object"
    }
  ],
  "description": "A joint origin: the name of a joint origin made with joint.origin, or an object that says where it is, in world coordinates. Give one of face, circle, edge, point, sketch (with point or curve), plane or axis (a point [x, y, z]; for face and circle also a face's name; a plane or axis by name or definition object), faces (two points, one on each of two faces of one part: the plane midway between them, with optional `snap` projected onto that midplane), or a frame {origin, z, x?}."
}
```

#### Value pair 6: ` /$defs/JointValue `

**0.52.0**

Not present.

**0.53.0**

```json
{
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
}
```

#### Value pair 8: ` /$defs/WorldPoint `

**0.52.0**

Not present.

**0.53.0**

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
```

#### Value pair 9: ` /properties/placement `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "Where the one tool goes against the target: 1 to 32 assembly constraints between a\nreference on the target and one on the tool. The boolean uses a copy of the tool moved to\nwhere they put it, worked out again on every rebuild; the tool body stays where it is.\nNeeds exactly one tool. Default: the tool is combined where it is.",
  "items": {
    "$ref": "#/$defs/CombineConstraintParam"
  },
  "maxItems": 32,
  "minItems": 1,
  "type": [
    "array",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/dof ` | **Not present** | `` {"description": "With `placement`: how many degrees of freedom the rules leave the tool (0: fully placed).", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
