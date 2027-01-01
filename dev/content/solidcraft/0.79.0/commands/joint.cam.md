{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "joint.cam",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/joint.cam.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/joint.cam.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/joint.cam.json)

## Input JSON Schema

Drive a follower from a cam: the cam's turn sets the follower's travel (a slider, a translating follower) or turn (a revolute, an oscillating one) from the cam's outline, and the follower keeps where it is. The link is read again whenever the design changes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` JointKey `](#input-json-schema-type-jointkey) | Yes | The cam's joint, a revolute one, by id or name. |  |
| ` b ` | [` JointKey `](#input-json-schema-type-jointkey) | Yes | The follower's joint, by id or name: a slider (a translating follower) or a revolute (an oscillating one). Driven by \`a\`. |  |
| ` profile ` | [` CamProfile `](#input-json-schema-type-camprofile) | Yes | The cam's outline: \{sketch, index?\} or \{edges, occurrence?\}. |  |
| ` flip ` | ` boolean \| null ` | No | Ride the cam from the other side than the one the follower is on now. Default: false. | default: ` null ` |
| ` follower ` | [` CamFollower `](#input-json-schema-type-camfollower) \| ` null ` | No | The follower's kind: knife, roller or flat (a face square to a slider's line). Default: knife. | default: ` null ` |
| ` link ` | ` integer ` | No | Replace that motion link (its index in \`joint.list\`'s \`links\`) instead of adding one. | minimum: ` 0 `; format: ` "uint64" ` |
| ` quiet ` | ` boolean \| null ` | No | Leave out \`dof\` and \`fixed\` in the reply. Default: false. | default: ` null ` |
| ` radius ` | [` CouplingSize `](#input-json-schema-type-couplingsize) | No | The roller's radius: mm, an expression, or the roller's round face (which is its tip too). Read only for a roller, which needs it. |  |
| ` tip ` | [` JointOriginArg `](#input-json-schema-type-jointoriginarg) | No | A joint origin where the follower touches: its knife's point or its roller's centre, such as \{circle: \[x, y, z\]\} on the roller. An oscillating follower needs it (unless its roller's \`radius\` is a round face); a translating follower's line runs through it, by default along its slider's axis. |  |


### Structure: ` follower `

- ` anyOf 1 ` — [` CamFollower `](#input-json-schema-type-camfollower)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type BetweenFacesSnap

` string ` \| ` object `

A snap reference on the same occurrence whose resolved point is projected onto the midplane between \`faces\`: a named joint origin or an origin object (face, circle, edge, point, sketch, plane, axis or frame), not another \`faces\`.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type CamFollower

` "knife" ` \| ` "roller" ` \| ` "flat" `

Which follower a cam drives.

- ` oneOf 1 ` — ` "knife" `: A point on the cam's outline.
- ` oneOf 2 ` — ` "roller" `: A roller of the given \`radius\`.
- ` oneOf 3 ` — ` "flat" `: A flat face, square to a slider's line.

#### Input JSON Schema type CamProfile

` object ` \| ` object `

The cam's outline, in a plane square to its axis, read again whenever the design changes: \{sketch, index?\}, a closed profile of a sketch; or \{edges, occurrence?\}, points on edges of the cam's bodies that form one closed loop. A call with \`sketch\` is the first form, whatever else it has.

- ` anyOf 1 ` — ` object `
    - ` index ` — ` integer `: Which closed profile of the sketch, counted from zero. Default: the largest. minimum: ` 0 `
    - ` sketch ` — ` number \| string ` (required in this object): The sketch, by id or name.
- ` anyOf 2 ` — ` object `
    - ` edges ` — ` array ` of ([` WorldPoint `](#input-json-schema-type-worldpoint)) (required in this object): Points on edges of the cam's bodies (world coordinates), 1 to 64, which form one closed loop. minItems: ` 1 `; maxItems: ` 64 `
        - ` Array item ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
    - ` occurrence ` — [` OccurrenceKey `](#input-json-schema-type-occurrencekey)

#### Input JSON Schema type CouplingSize

` number ` \| ` string ` \| ` object `

A length: a number (mm), an expression (text of at most 1000 bytes, kept as typed so it follows the design's parameters), or \{circle: \[x, y, z\], occurrence?\}, the round face there, by its radius, read again whenever the design changes. The circle is a point on the round face (not its centre), or the face's name as model.faces lists it.

- ` anyOf 1 ` — ` number `
- ` anyOf 2 ` — ` string `
- ` anyOf 3 ` — ` object `
    - ` circle ` — [` WorldPoint `](#input-json-schema-type-worldpoint) \| ` string ` (required in this object): A point on the round face, in world coordinates, or its name.
        - ` anyOf 1 ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `
    - ` occurrence ` — ` number \| string `: The occurrence the face is on, by id or name. Default: found from the point, or the named face's component.

#### Input JSON Schema type JointKey

` number \| string `

A joint's id (a number) or its name.


#### Input JSON Schema type JointOriginArg

` string ` \| ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified `

A joint origin: the name of a joint origin made with joint.origin, or an object that says where it is, in world coordinates. Give one of face, circle, edge, point, sketch (with point or curve), plane or axis (a point \[x, y, z\]; for face and circle also a face's name; a plane or axis by name or definition object), faces (two points, one on each of two faces of one part: the plane midway between them, with optional \`snap\` projected onto that midplane), or a frame \{origin, z, x?\}.

- ` anyOf 1 ` — ` string `: The name of a joint origin.
- ` anyOf 2 ` — ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified `
    - ` axis ` — ` string ` \| ` object `: The axis to sit on: "X", "Y" or "Z", "o:\<ids\>/origin/\<item\>" (a placement's origin axis), a construction axis's name, or an axis definition object.
        - ` anyOf 1 ` — ` string `: minLength: ` 1 `
        - ` anyOf 2 ` — ` object `
    - ` body ` — ` string `: The body the origin is on, by its name as model.bodies lists it: the origin goes on that body's placement, even where another part is as near the point (a copy's name says which copy; the body's own name, its placement nearest the point). With occurrence or path: a body of that placement. Also the body a face name is on.
    - ` circle ` — ` array ` of (` number `) \| ` object ` \| ` string `: The centre of a round end: a point \[x, y, z\] on its wall, rim or centre, or the round face's name. The usual form for a screw, pin or shaft in a hole: it follows the hole when the part changes.
        - ` anyOf 1 ` — ` array ` of (` number `) \| ` object `
            - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 2 ` — ` object `
                - Further nesting: see exact JSON Schema.
        - ` anyOf 2 ` — ` string `
    - ` corner ` — ` array ` of (` number `) \| ` object `: An edge origin: a point near one end of the edge, for the corner there.
        - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` anyOf 2 ` — ` object `
            - ` x ` — ` number ` (required in this object)
            - ` y ` — ` number ` (required in this object)
            - ` z ` — ` number ` (required in this object)
    - ` curve ` — ` string `: With sketch: a circle, arc or ellipse curve id whose centre the origin snaps to. minLength: ` 1 `
    - ` edge ` — ` array ` of (` number `) \| ` object `: A point \[x, y, z\] on an edge of a planar face: the edge's middle. On a round edge it is a point on the rim, not the centre: use circle for a hole.
        - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` anyOf 2 ` — ` object `
            - ` x ` — ` number ` (required in this object)
            - ` y ` — ` number ` (required in this object)
            - ` z ` — ` number ` (required in this object)
    - ` end ` — ` string `: A circle's end: the name of the face across its rim there.
    - ` face ` — ` array ` of (` number `) \| ` object ` \| ` string `: The centre of a planar face, or a round end of a round face: a point on it \[x, y, z\], or its name. A planar face's centre moves with the face's outline, not with a hole in it.
        - ` anyOf 1 ` — ` array ` of (` number `) \| ` object `
            - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 2 ` — ` object `
                - Further nesting: see exact JSON Schema.
        - ` anyOf 2 ` — ` string `
    - ` faces ` — ` array ` of ([` WorldPoint `](#input-json-schema-type-worldpoint)): Two distinct parallel planar faces of one occurrence, a world point on each. Defines the midplane, independent of their order. Do not also give another reference, x or z.
        - ` allOf 1 ` — ` array ` of ([` WorldPoint `](#input-json-schema-type-worldpoint)): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
    - ` frame ` — ` object `: An explicit frame \{origin: \[x, y, z\], z: \[x, y, z\], x?: \[x, y, z\]\}.
    - ` occurrence ` — ` number \| string `: The occurrence the origin is on, by id or name. Default: the placement of \`body\`, else found from the point, or the named face's or sketch's component.
    - ` on ` — ` array ` of (` number `) \| ` object `: An edge origin: a point on the face to use.
        - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` anyOf 2 ` — ` object `
            - ` x ` — ` number ` (required in this object)
            - ` y ` — ` number ` (required in this object)
            - ` z ` — ` number ` (required in this object)
    - ` past_chamfer ` — ` boolean `: For a circle on a hole's cylindrical wall: reach the flat end over widening internal cones. Default false. default: ` false `
    - ` path ` — [` OccurrencePath `](#input-json-schema-type-occurrencepath) \| ` null `: The placement picked, as occurrence ids from the top of the assembly down to occurrence: says which copy of a sub-assembly placed more than once.
        - ` anyOf 1 ` — [` OccurrencePath `](#input-json-schema-type-occurrencepath)
        - ` anyOf 2 ` — ` null `
    - ` plane ` — ` string ` \| ` object `: The plane to sit on: "XY", "XZ" or "YZ" (the design's own), "o:\<ids\>/origin/\<item\>" (a placement's origin plane), a construction plane's name, or a plane definition object.
        - ` anyOf 1 ` — ` string `: minLength: ` 1 `
        - ` anyOf 2 ` — ` object `
    - ` point ` — ` array ` of (` number `) \| ` object ` \| ` string `: A point \[x, y, z\], fixed in the part unless slot\_faces names a slot opening (use circle for a hole). Or with sketch a sketch point id (e.g. "c1.center", "p1", "origin"), which follows the sketch.
        - ` anyOf 1 ` — ` array ` of (` number `) \| ` object `
            - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 2 ` — ` object `
                - Further nesting: see exact JSON Schema.
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `
    - ` sketch ` — ` number \| string `: A sketch on the component, by id or name, paired with point or curve.
    - ` slot_faces ` — ` array ` of (` string `): With point, follow the middle of one straight slot. Name the face around the opening, then both round walls. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 16384 `
    - ` snap ` — [` BetweenFacesSnap `](#input-json-schema-type-betweenfacessnap) \| ` null `: With \`faces\`: an optional snap reference on the same occurrence whose resolved point is projected onto the midplane.
        - ` allOf 1 ` — [` BetweenFacesSnap `](#input-json-schema-type-betweenfacessnap) \| ` null `
            - ` anyOf 1 ` — [` BetweenFacesSnap `](#input-json-schema-type-betweenfacessnap)
            - ` anyOf 2 ` — ` null `
    - ` x ` — ` array ` of (` number `) \| ` object ` \| ` string ` \| ` object ` \| ` null `: The frame's turn about z: a direction \[x, y, z\], a face's name or \{face: \[x, y, z\]\}. Null is omitted.
        - ` anyOf 1 ` — ` array ` of (` number `) \| ` object `
            - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 2 ` — ` object `
                - Further nesting: see exact JSON Schema.
        - ` anyOf 2 ` — ` string `
        - ` anyOf 3 ` — ` object `
        - ` anyOf 4 ` — ` null `
    - ` z ` — ` array ` of (` number `) \| ` object ` \| ` null `: The frame's z axis, a direction \[x, y, z\], where it is not the face's normal. Null is omitted.
        - ` anyOf 1 ` — ` array ` of (` number `) \| ` object `
            - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 2 ` — ` object `
                - Further nesting: see exact JSON Schema.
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

#### Input JSON Schema type OccurrenceKey

` number \| string `

An occurrence by id or name (0 or \`root\`: the root), or the name of a component: its first occurrence.


#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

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
    "CamFollower": {
      "description": "Which follower a cam drives.",
      "oneOf": [
        {
          "const": "knife",
          "description": "A point on the cam's outline.",
          "type": "string"
        },
        {
          "const": "roller",
          "description": "A roller of the given `radius`.",
          "type": "string"
        },
        {
          "const": "flat",
          "description": "A flat face, square to a slider's line.",
          "type": "string"
        }
      ]
    },
    "CamProfile": {
      "anyOf": [
        {
          "properties": {
            "index": {
              "description": "Which closed profile of the sketch, counted from zero. Default: the largest.",
              "minimum": 0,
              "type": "integer"
            },
            "sketch": {
              "description": "The sketch, by id or name.",
              "type": [
                "number",
                "string"
              ]
            }
          },
          "required": [
            "sketch"
          ],
          "type": "object"
        },
        {
          "not": {
            "required": [
              "sketch"
            ]
          },
          "properties": {
            "edges": {
              "description": "Points on edges of the cam's bodies (world coordinates), 1 to 64, which form one closed loop.",
              "items": {
                "$ref": "#/$defs/WorldPoint"
              },
              "maxItems": 64,
              "minItems": 1,
              "type": "array"
            },
            "occurrence": {
              "$ref": "#/$defs/OccurrenceKey"
            }
          },
          "required": [
            "edges"
          ],
          "type": "object"
        }
      ],
      "description": "The cam's outline, in a plane square to its axis, read again whenever the design changes: {sketch, index?}, a closed profile of a sketch; or {edges, occurrence?}, points on edges of the cam's bodies that form one closed loop. A call with `sketch` is the first form, whatever else it has."
    },
    "CouplingSize": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "string"
        },
        {
          "properties": {
            "circle": {
              "anyOf": [
                {
                  "$ref": "#/$defs/WorldPoint"
                },
                {
                  "minLength": 1,
                  "type": "string"
                }
              ],
              "description": "A point on the round face, in world coordinates, or its name."
            },
            "occurrence": {
              "description": "The occurrence the face is on, by id or name. Default: found from the point, or the named face's component.",
              "type": [
                "number",
                "string"
              ]
            }
          },
          "required": [
            "circle"
          ],
          "type": "object"
        }
      ],
      "description": "A length: a number (mm), an expression (text of at most 1000 bytes, kept as typed so it follows the design's parameters), or {circle: [x, y, z], occurrence?}, the round face there, by its radius, read again whenever the design changes. The circle is a point on the round face (not its centre), or the face's name as model.faces lists it."
    },
    "JointKey": {
      "description": "A joint's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "JointOriginArg": {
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
              "description": "The body the origin is on, by its name as model.bodies lists it: the origin goes on that body's placement, even where another part is as near the point (a copy's name says which copy; the body's own name, its placement nearest the point). With occurrence or path: a body of that placement. Also the body a face name is on.",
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
              "description": "The centre of a round end: a point [x, y, z] on its wall, rim or centre, or the round face's name. The usual form for a screw, pin or shaft in a hole: it follows the hole when the part changes."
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
              "description": "A point [x, y, z] on an edge of a planar face: the edge's middle. On a round edge it is a point on the rim, not the centre: use circle for a hole."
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
              "description": "The centre of a planar face, or a round end of a round face: a point on it [x, y, z], or its name. A planar face's centre moves with the face's outline, not with a hole in it."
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
              "description": "The occurrence the origin is on, by id or name. Default: the placement of `body`, else found from the point, or the named face's or sketch's component.",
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
            "past_chamfer": {
              "default": false,
              "description": "For a circle on a hole's cylindrical wall: reach the flat end over widening internal cones. Default false.",
              "type": "boolean"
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
              "description": "A point [x, y, z], fixed in the part unless slot_faces names a slot opening (use circle for a hole). Or with sketch a sketch point id (e.g. \"c1.center\", \"p1\", \"origin\"), which follows the sketch."
            },
            "sketch": {
              "description": "A sketch on the component, by id or name, paired with point or curve.",
              "type": [
                "number",
                "string"
              ]
            },
            "slot_faces": {
              "description": "With point, follow the middle of one straight slot. Name the face around the opening, then both round walls.",
              "items": {
                "maxLength": 16384,
                "minLength": 1,
                "type": "string"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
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
  "description": "Drive a follower from a cam: the cam's turn sets the follower's travel (a slider, a translating\nfollower) or turn (a revolute, an oscillating one) from the cam's outline, and the follower\nkeeps where it is. The link is read again whenever the design changes.",
  "if": {
    "properties": {
      "follower": {
        "const": "roller"
      }
    },
    "required": [
      "follower"
    ]
  },
  "properties": {
    "a": {
      "$ref": "#/$defs/JointKey",
      "description": "The cam's joint, a revolute one, by id or name."
    },
    "b": {
      "$ref": "#/$defs/JointKey",
      "description": "The follower's joint, by id or name: a slider (a translating follower) or a revolute (an\noscillating one). Driven by `a`."
    },
    "flip": {
      "default": null,
      "description": "Ride the cam from the other side than the one the follower is on now. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "follower": {
      "anyOf": [
        {
          "$ref": "#/$defs/CamFollower"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "The follower's kind: knife, roller or flat (a face square to a slider's line). Default:\nknife."
    },
    "link": {
      "description": "Replace that motion link (its index in `joint.list`'s `links`) instead of adding one.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "profile": {
      "$ref": "#/$defs/CamProfile",
      "description": "The cam's outline: {sketch, index?} or {edges, occurrence?}."
    },
    "quiet": {
      "default": null,
      "description": "Leave out `dof` and `fixed` in the reply. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "radius": {
      "$ref": "#/$defs/CouplingSize",
      "description": "The roller's radius: mm, an expression, or the roller's round face (which is its tip too).\nRead only for a roller, which needs it."
    },
    "tip": {
      "$ref": "#/$defs/JointOriginArg",
      "description": "A joint origin where the follower touches: its knife's point or its roller's centre, such as\n{circle: [x, y, z]} on the roller. An oscillating follower needs it (unless its roller's\n`radius` is a round face); a translating follower's line runs through it, by default along\nits slider's axis."
    }
  },
  "required": [
    "a",
    "b",
    "profile"
  ],
  "then": {
    "required": [
      "radius"
    ]
  },
  "title": "CamParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.cam\` returns: the solve, then the motion link made and the follower's travel.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conflicts ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that disagree with the placement found through others. |  |
| ` errors ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that could not be applied (a lost origin, an expression that no longer works). |  |
| ` lift ` | [` CamLift `](#output-json-schema-type-camlift) \| ` null ` | Yes | The follower's travel over one turn of the cam; \`null\` when the link's table is not whole. |  |
| ` link ` | ` integer ` | Yes | The motion link made (or replaced), by its index in \`joint.list\`'s \`links\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` reverse ` | ` boolean ` | Yes | Whether the follower rides the cam from the side \`flip\` chose, which the cam's direction of turn decides. |  |
| ` dof ` | ` array \| null ` | No | Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with \`quiet\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fixed ` | ` array \| null ` | No | The occurrences fixed in place (grounded, or the root), by id. Left out with \`quiet\`. |  |
| ` follower_offset ` | ` number \| null ` | No | For a translating follower: how far its line passes from the cam's axis, in mm. Left out for an oscillating one. | format: ` "double" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` conflicts `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` dof `

- ` Array item ` — [` OccurrenceDof `](#output-json-schema-type-occurrencedof)

### Structure: ` errors `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` fixed `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` lift `

- ` anyOf 1 ` — [` CamLift `](#output-json-schema-type-camlift)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type CamLift

` object `

A cam's follower travel over one turn of the cam.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` number ` | Yes | Its highest value. | format: ` "double" ` |
| ` min ` | ` number ` | Yes | The follower's lowest value, in \`unit\`. | format: ` "double" ` |
| ` rise ` | ` number ` | Yes | \`max\` less \`min\`. | format: ` "double" ` |
| ` unit ` | [` ValueUnit `](#output-json-schema-type-valueunit) | Yes | \`deg\` for an oscillating follower, \`mm\` for a translating one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ConflictJoint

` object `

A joint of a conflicting loop.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ConflictKind

` "both_parts_held" ` \| ` "over_constrained_loop" ` \| ` "loop_cannot_stay_closed" `

What a conflict is.

- ` oneOf 1 ` — ` "both_parts_held" `: The joint joins two held parts (grounded, or the root): nothing can move to close it.
- ` oneOf 2 ` — ` "over_constrained_loop" `: The joint closes a loop of joints that places its parts elsewhere: the loop is over-constrained.
- ` oneOf 3 ` — ` "loop_cannot_stay_closed" `: The loop meets at the values but would have to come apart on the way to them.

#### Output JSON Schema type ConflictOccurrence

` object `

An occurrence of a conflicting loop.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The occurrence, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name (\`root\` for the root). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ConflictOrigin

` object `

An origin of a conflicting loop's joint, with the persistent names it holds.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint the origin belongs to, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrence ` | ` integer ` | Yes | The occurrence the origin is on, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrence_name ` | ` string ` | Yes | That occurrence's name. |  |
| ` references ` | ` array ` of (` string `) | Yes | The faces and edges the origin is made on, by persistent name with the feature that made each: \`Feature (F3:top)\`. |  |
| ` side ` | ` string ` | Yes | The joint's side: \`a\` or \`b\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointProblem

` object `

A joint the solve reports: its id, name and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The joint's name. |  |
| ` why ` | ` string ` | Yes | Why it conflicts or could not be applied. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` joints ` | ` array ` of ([` ConflictJoint `](#output-json-schema-type-conflictjoint)) | No | For a conflict: the joints of the loop it closes, around it, the conflicting joint last. |  |
| ` kind ` | [` ConflictKind `](#output-json-schema-type-conflictkind) \| ` null ` | No | For a conflict: what kind it is. Left out for an error, and in quiet replies. |  |
| ` message ` | ` string \| null ` | No | For a conflict: the joint's loop in words with the names of its joints and occurrences, and why it conflicts (\`why\` as before). Left out for an error, and in quiet replies. |  |
| ` occurrences ` | ` array ` of ([` ConflictOccurrence `](#output-json-schema-type-conflictoccurrence)) | No | For a conflict: the occurrences of that loop, around it. |  |
| ` origins ` | ` array ` of ([` ConflictOrigin `](#output-json-schema-type-conflictorigin)) | No | For a conflict: the origins of the loop's joints that hold persistent face or edge names, with the feature that made each. Left out when they hold none. |  |


#### Output JSON Schema type OccurrenceDof

` object `

The degrees of freedom one occurrence keeps (6 free, 0 fixed).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | Its remaining degrees of freedom. | minimum: ` 0 `; format: ` "uint" ` |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ValueUnit

` "deg" ` \| ` "mm" `

The unit of a joint value.

- ` oneOf 1 ` — ` "deg" `: Degrees: an angle.
- ` oneOf 2 ` — ` "mm" `: Millimetres: a distance.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "CamLift": {
      "description": "A cam's follower travel over one turn of the cam.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "description": "Its highest value.",
          "format": "double",
          "type": "number"
        },
        "min": {
          "description": "The follower's lowest value, in `unit`.",
          "format": "double",
          "type": "number"
        },
        "rise": {
          "description": "`max` less `min`.",
          "format": "double",
          "type": "number"
        },
        "unit": {
          "$ref": "#/$defs/ValueUnit",
          "description": "`deg` for an oscillating follower, `mm` for a translating one."
        }
      },
      "required": [
        "min",
        "max",
        "rise",
        "unit"
      ],
      "type": "object"
    },
    "ConflictJoint": {
      "description": "A joint of a conflicting loop.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    },
    "ConflictKind": {
      "description": "What a conflict is.",
      "oneOf": [
        {
          "const": "both_parts_held",
          "description": "The joint joins two held parts (grounded, or the root): nothing can move to close it.",
          "type": "string"
        },
        {
          "const": "over_constrained_loop",
          "description": "The joint closes a loop of joints that places its parts elsewhere: the loop is over-constrained.",
          "type": "string"
        },
        {
          "const": "loop_cannot_stay_closed",
          "description": "The loop meets at the values but would have to come apart on the way to them.",
          "type": "string"
        }
      ]
    },
    "ConflictOccurrence": {
      "description": "An occurrence of a conflicting loop.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The occurrence, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name (`root` for the root).",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    },
    "ConflictOrigin": {
      "description": "An origin of a conflicting loop's joint, with the persistent names it holds.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint the origin belongs to, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "occurrence": {
          "description": "The occurrence the origin is on, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "occurrence_name": {
          "description": "That occurrence's name.",
          "type": "string"
        },
        "references": {
          "description": "The faces and edges the origin is made on, by persistent name with the feature that made\neach: `Feature (F3:top)`.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "side": {
          "description": "The joint's side: `a` or `b`.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "side",
        "occurrence",
        "occurrence_name",
        "references"
      ],
      "type": "object"
    },
    "JointProblem": {
      "description": "A joint the solve reports: its id, name and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "joints": {
          "description": "For a conflict: the joints of the loop it closes, around it, the conflicting joint last.",
          "items": {
            "$ref": "#/$defs/ConflictJoint"
          },
          "type": "array"
        },
        "kind": {
          "anyOf": [
            {
              "$ref": "#/$defs/ConflictKind"
            },
            {
              "type": "null"
            }
          ],
          "description": "For a conflict: what kind it is. Left out for an error, and in quiet replies."
        },
        "message": {
          "description": "For a conflict: the joint's loop in words with the names of its joints and occurrences, and\nwhy it conflicts (`why` as before). Left out for an error, and in quiet replies.",
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "description": "The joint's name.",
          "type": "string"
        },
        "occurrences": {
          "description": "For a conflict: the occurrences of that loop, around it.",
          "items": {
            "$ref": "#/$defs/ConflictOccurrence"
          },
          "type": "array"
        },
        "origins": {
          "description": "For a conflict: the origins of the loop's joints that hold persistent face or edge names,\nwith the feature that made each. Left out when they hold none.",
          "items": {
            "$ref": "#/$defs/ConflictOrigin"
          },
          "type": "array"
        },
        "why": {
          "description": "Why it conflicts or could not be applied.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "why"
      ],
      "type": "object"
    },
    "OccurrenceDof": {
      "description": "The degrees of freedom one occurrence keeps (6 free, 0 fixed).",
      "properties": {
        "dof": {
          "description": "Its remaining degrees of freedom.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrence, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "occurrence",
        "dof"
      ],
      "type": "object"
    },
    "ValueUnit": {
      "description": "The unit of a joint value.",
      "oneOf": [
        {
          "const": "deg",
          "description": "Degrees: an angle.",
          "type": "string"
        },
        {
          "const": "mm",
          "description": "Millimetres: a distance.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `joint.cam` returns: the solve, then the motion link made and the follower's travel.",
  "properties": {
    "conflicts": {
      "description": "The joints that disagree with the placement found through others.",
      "items": {
        "$ref": "#/$defs/JointProblem"
      },
      "type": "array"
    },
    "dof": {
      "description": "Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with `quiet`.",
      "items": {
        "$ref": "#/$defs/OccurrenceDof"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "errors": {
      "description": "The joints that could not be applied (a lost origin, an expression that no longer works).",
      "items": {
        "$ref": "#/$defs/JointProblem"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fixed": {
      "description": "The occurrences fixed in place (grounded, or the root), by id. Left out with `quiet`.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "follower_offset": {
      "description": "For a translating follower: how far its line passes from the cam's axis, in mm. Left out for\nan oscillating one.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "lift": {
      "anyOf": [
        {
          "$ref": "#/$defs/CamLift"
        },
        {
          "type": "null"
        }
      ],
      "description": "The follower's travel over one turn of the cam; `null` when the link's table is not whole."
    },
    "link": {
      "description": "The motion link made (or replaced), by its index in `joint.list`'s `links`.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "reverse": {
      "description": "Whether the follower rides the cam from the side `flip` chose, which the cam's direction of\nturn decides.",
      "type": "boolean"
    }
  },
  "required": [
    "conflicts",
    "errors",
    "link",
    "lift",
    "reverse"
  ],
  "title": "CamResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
a: the cam's joint (revolute); b: the follower's joint, a slider (a translating follower) or a revolute (an oscillating one), b driven by a; profile: {sketch: id|name, index?: the profile (default: the largest)} | {edges: [[x,y,z]…] (points on edges of the cam's bodies forming one closed loop, world), occurrence?}: the cam's outline, in a plane square to its axis, read again whenever the design changes; follower?: knife|roller|flat (default knife; flat: a face square to a slider's line); radius?: the roller's radius (mm, an expression or {circle: [x,y,z], occurrence?}: the roller's round face, which is its tip too); tip?: a joint origin where the follower touches: its knife's point or its roller's centre, such as {circle: [x,y,z]} on the roller (needed for an oscillating follower; a translating one's line runs through it, by default along its slider's axis); flip?: bool (ride the cam from the other side than the one the follower is on now); link?: index (replace that motion link; profile, follower, radius and tip left out then keep that cam's definition, picked profile and round face included, and flip left out keeps the side it rides from now) → link, lift: {min, max, rise, unit} (b's travel over a turn of the cam), reverse (the side it rides from), follower_offset (mm: how far a translating follower's line passes from the cam's axis); b keeps where it is, also when the link replaces another (at the current pose)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "cam",
  "id": "joint.cam",
  "label": "Cam",
  "panel": "ASSEMBLE",
  "params": "a: the cam's joint (revolute); b: the follower's joint, a slider (a translating follower) or a revolute (an oscillating one), b driven by a; profile: {sketch: id|name, index?: the profile (default: the largest)} | {edges: [[x,y,z]…] (points on edges of the cam's bodies forming one closed loop, world), occurrence?}: the cam's outline, in a plane square to its axis, read again whenever the design changes; follower?: knife|roller|flat (default knife; flat: a face square to a slider's line); radius?: the roller's radius (mm, an expression or {circle: [x,y,z], occurrence?}: the roller's round face, which is its tip too); tip?: a joint origin where the follower touches: its knife's point or its roller's centre, such as {circle: [x,y,z]} on the roller (needed for an oscillating follower; a translating one's line runs through it, by default along its slider's axis); flip?: bool (ride the cam from the other side than the one the follower is on now); link?: index (replace that motion link; profile, follower, radius and tip left out then keep that cam's definition, picked profile and round face included, and flip left out keeps the side it rides from now) → link, lift: {min, max, rise, unit} (b's travel over a turn of the cam), reverse (the side it rides from), follower_offset (mm: how far a translating follower's line passes from the cam's axis); b keeps where it is, also when the link replaces another (at the current pose)",
  "ribbon": [
    {
      "group": "Joints",
      "in_menu": true,
      "label": "Cam",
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
| 0.79.0 (current) | unchanged | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | input: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | output: modified |
| 0.52.0 | unchanged | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | input: modified, output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
