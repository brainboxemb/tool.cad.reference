{
  "referenceBackend": "solidcraft",
  "referenceCategory": "route",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "route.check",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/route.check.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/route.check.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/route.check.json)

## Input JSON Schema

Check a cable, hose or wire route in its current pose or along a motion, without changing the design. The route is either \`anchors\` given here, or a saved \`route\` by id or name — exactly one of the two.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` against ` | ` array ` of ([` PartRef `](#input-json-schema-type-partref)) | No | Check clearance against these parts and their descendants. Give \`od\` or use the saved route's outside diameter. Leave \`against\` out to skip clearance. |  |
| ` anchors ` | ` array \| null ` | No | The route's anchors, in order along it: 2 to 64. Give these, or a saved \`route\` — not both, and not neither. |  |
| ` budget_s ` | ` number \| null ` | No | With \`against\`: seconds the clearance check runs for, at most a day. Past them it stops with what it found, and the reply says where. Default: a work budget. | default: ` null `; format: ` "double" ` |
| ` current_pose ` | ` boolean ` | No | Take one sample where the parts are placed, ignoring uncaptured moves and exploded views. Leave out \`study\`, \`joint\`, \`from\`, \`to\`, \`index\` and \`samples\`. Otherwise give a study or a joint with both endpoints. | default: ` false ` |
| ` cut_length ` | ` number \| null ` | No | The length the cable is cut to, in mm (above 0). Reports spare length and the deepest slack loop relative to the anchor polyline. Does not set the solver's \`lengths\`. | default: ` null `; format: ` "double" ` |
| ` from ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | With \`joint\`: the value the motion starts at. |  |
| ` guide ` | [` RouteGuideParam `](#input-json-schema-type-routeguideparam) \| ` null ` | No | A support with a rounded right-angle corner, infinite along the edge. It moves with \`occurrence\` for this check only: it changes neither the saved route nor its Cable body. The bends, self-contact and \`solved\_against\` read the shape solved against the guide; \`shape.wall\` reports contact or failure. Needs \`lengths\` and an \`od\`. Not with \`wall\`. |  |
| ` index ` | ` integer \| null ` | No | With \`joint\`: which of its values is driven (0 for a revolute's angle), below the joint's value count. Default: 0. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` joint ` | [` JointRef `](#input-json-schema-type-jointref) | No | The joint to drive, with \`from\` and \`to\`. |  |
| ` lengths ` | ` array \| null ` | No | With \`anchors\`: the cable's length on each span, in mm (one a span, each at least its anchors' distance at every pose). With it, the check solves the shape a cable of those lengths takes at every pose and reports its bends (\`shape\`). A saved route uses its own. | default: ` null ` |
| ` od ` | ` number \| null ` | No | The cable's outside diameter, in mm (above 0). A \`wall\` or \`guide\` holds the cable's centreline half this distance from its surface. Defaults to the saved route's diameter. | default: ` null `; format: ` "double" ` |
| ` radius ` | ` number \| null ` | No | The smallest bend radius every anchor without its own allows, in mm (above 0). | default: ` null `; format: ` "double" ` |
| ` route ` | ` number \| string ` | No | A saved route to check, by id or name. Give this, or \`anchors\` — not both, and not neither. With \`against\` or \`solved\_against\`, the route's own outside diameter stands in when \`od\` is left out. |  |
| ` samples ` | ` number ` | No | How many points the motion is sampled at: 2 to 500 (a fraction rounds). Default: the study's steps + 1, or 100 for a joint. | minimum: ` 2 `; maximum: ` 500.0 ` |
| ` solved_against ` | ` array ` of ([` PartRef `](#input-json-schema-type-partref)) | No | Check the solved cable's body for overlap against these parts and their descendants, at each pose the motion reaches: the same shape \`shape\` reports, swept into a solid. Needs the route's \`lengths\` and an \`od\`, and cannot be given with \`against\` (call twice to compare the sketch clearance with the solved cable's overlap). Poses the motion never reached, shapes that did not solve and bodies that did not build are reported as not checked, never as clear. Every body under the parts listed is checked, up to 256 bodies in all; a body whose exact box stays apart from the cable's at a pose is cleared without a kernel query. Leave \`solved\_against\` out to skip the check. |  |
| ` study ` | ` number \| string ` | No | The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first. |  |
| ` to ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | With \`joint\`: the value the motion ends at. |  |
| ` wall ` | [` RouteWallParam `](#input-json-schema-type-routewallparam) \| ` null ` | No | A wall the cable leans on: a plane through \`point\` with \`normal\` (any length above 0), or with \`radius\` a rounded one — a cylinder of that radius about the axis \`normal\` through \`point\`, the cable outside it. Both are read where the part \`occurrence\` places them and turn with it; the cable's own side of a plane is the one \`normal\` names. The wall can push, never pull, at a touch or along a stretch. A pose the solver cannot hold has no solved shape and does not count as clear. Needs the route's \`lengths\` and an \`od\`; the bends, self-contact and \`solved\_against\` all read the leaned shape. |  |


### Structure: ` against `

- ` Array item ` — [` PartRef `](#input-json-schema-type-partref)

### Structure: ` anchors `

- ` Array item ` — [` RouteAnchorParam `](#input-json-schema-type-routeanchorparam)

### Structure: ` guide `

- ` anyOf 1 ` — [` RouteGuideParam `](#input-json-schema-type-routeguideparam)
- ` anyOf 2 ` — ` null `

### Structure: ` lengths `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` solved_against `

- ` Array item ` — [` PartRef `](#input-json-schema-type-partref)

### Structure: ` wall `

- ` anyOf 1 ` — [` RouteWallParam `](#input-json-schema-type-routewallparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type JointRef

` number \| string `

A joint's id (a number) or its name.


#### Input JSON Schema type JointValue

` number ` \| ` string `

A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as "width / 2" or "30 deg".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type PartRef

` number \| string `

An occurrence's id (a number) or its name.


#### Input JSON Schema type RouteAnchorParam

` object `

One anchor of a route: a point on a part, as Motion Trace's \`occurrence\` and \`point\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | ` number \| string ` \| ` array ` of (` integer `) | Yes | An occurrence or component id or name (0 or "root": root), or the full occurrence path (up to 64 ids; \[\] is root). When saving an anchor, the reference must resolve to one placement; use an occurrence id or full path to resolve ambiguity. An ad-hoc check uses the first placement. |  |
| ` point ` | ` array ` of (` number `) \| ` object ` | Yes | The traced point, in world coordinates (mm) where the parts are placed now: \[x, y, z\] or \{x, y, z\}, smaller than 1e7 mm from the origin. |  |
| ` direction ` | ` array \| null ` | No | The direction the cable must have at this anchor, travelling from the route's first anchor towards its last (a clip's or gland's axis), as a world direction where the anchor's point is read (\`route.create\` and \`route.edit\`: as shown; \`route.check\`: where the parts are placed, as Motion Trace reads the point); any length above 0. It turns with the part. Read only for a route with \`lengths\`. Default: the cable takes whatever direction bends it least. | default: ` null `; minItems: ` 3 `; maxItems: ` 3 ` |
| ` normal ` | ` array \| null ` | No | A flat cable's face normal at this anchor, as a world direction where the anchor's point is read, any length above 0 and not along the route there. It turns with the part. Read only on a saved route with a ribbon \`section\`: the ribbon's face looks this way here, and twists evenly to the next anchor that holds it. Default: held elsewhere (a rounded corner without one lies flat around its bend). | default: ` null `; minItems: ` 3 `; maxItems: ` 3 ` |
| ` radius ` | ` number \| null ` | No | The smallest bend radius this anchor's bend allows, in mm (above 0). A saved rounded corner needs its own radius. In an ad-hoc check, this defaults to the call's \`radius\`. | default: ` null `; format: ` "double" ` |
| ` round ` | ` boolean ` | No | Whether the cable may round past this corner at its radius, instead of passing through it. Only a corner between two spans can be rounded: the first and last anchors are the cable's ends. Default: the cable passes through. | default: ` false ` |
| ` slides ` | ` boolean ` | No | Whether the cable slides through this anchor (a ring or guide) instead of being tied there, so length can move between the spans on either side. Only a corner between two spans can slide. Read only for a route with \`lengths\`. Default: tied. | default: ` false ` |


#### Input JSON Schema type RouteGuideParam

` object `

A support face meeting a perpendicular face at a rounded edge. The guide extends indefinitely along the edge (\`along\` × \`normal\`), not just across the part's width.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` along ` | ` array ` of (` number `) | Yes | A nonzero world direction \`\[x, y, z\]\` in the support face, perpendicular to \`normal\`. Points across the edge from the support towards the far side, not along the edge. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` normal ` | ` array ` of (` number `) | Yes | The support face's outward normal towards the cable, a nonzero world direction \`\[x, y, z\]\`. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` occurrence ` | ` number \| string ` \| ` array ` of (` integer `) | Yes | The part the point is on: an occurrence's id (a number) or name (0 or "root": the root), at its first placement, or an occurrence path of ids (one instance inside sub-assemblies, at most 64). |  |
| ` point ` | ` array ` of (` number `) \| ` object ` | Yes | A world point in mm on the edge where the faces would meet before rounding. |  |
| ` radius ` | ` number ` | Yes | The guide's fillet radius in mm, not a minimum bend radius for the cable. At contact on the round, the centreline is this radius plus half the cable's \`od\` from its axis. | maximum: ` 1000000.0 `; exclusiveMinimum: ` 0 ` |


#### Input JSON Schema type RouteWallParam

` object `

A plane or cylinder the cable leans on, anchored to a part.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` normal ` | ` array \| null ` | Yes | A nonzero direction \`\[x, y, z\]\` read where \`point\` is. It points towards the cable's side of a plane or along a cylinder's axis. | default: ` null `; minItems: ` 3 `; maxItems: ` 3 ` |
| ` occurrence ` | ` number \| string ` \| ` array ` of (` integer `) | Yes | An occurrence or component id or name (0 or "root": root), or the full occurrence path (up to 64 ids; \[\] is root). When saving an anchor, the reference must resolve to one placement; use an occurrence id or full path to resolve ambiguity. An ad-hoc check uses the first placement. |  |
| ` point ` | ` array ` of (` number `) \| ` object ` | Yes | The traced point, in world coordinates (mm) where the parts are placed now: \[x, y, z\] or \{x, y, z\}, smaller than 1e7 mm from the origin. |  |
| ` radius ` | ` number \| null ` | No | A rounded wall: the cylinder of this radius (mm, above 0) about the axis \`normal\` through \`point\`, the cable outside it — the cylinder runs its whole axis, so keep the cable near the corner's plane. Without it the wall is a plane. At contact, the distance from the cylinder's axis to the cable's centreline is the sum of their radii. | default: ` null `; format: ` "double" ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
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
    "PartRef": {
      "description": "An occurrence's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "RouteAnchorParam": {
      "additionalProperties": false,
      "description": "One anchor of a route: a point on a part, as Motion Trace's `occurrence` and `point`.",
      "properties": {
        "direction": {
          "default": null,
          "description": "The direction the cable must have at this anchor, travelling from the route's first\nanchor towards its last (a clip's or gland's axis), as a world direction where the\nanchor's point is read (`route.create` and `route.edit`: as shown; `route.check`: where\nthe parts are placed, as Motion Trace reads the point); any length above 0. It turns\nwith the part. Read only for a route with\n`lengths`. Default: the cable takes whatever direction bends it least.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "normal": {
          "default": null,
          "description": "A flat cable's face normal at this anchor, as a world direction where the anchor's point\nis read, any length above 0 and not along the route there. It turns with the part. Read\nonly on a saved route with a ribbon `section`: the ribbon's face looks this way here, and\ntwists evenly to the next anchor that holds it. Default: held elsewhere (a rounded corner\nwithout one lies flat around its bend).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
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
          "description": "An occurrence or component id or name (0 or \"root\": root), or the full occurrence path (up to 64 ids; [] is root). When saving an anchor, the reference must resolve to one placement; use an occurrence id or full path to resolve ambiguity. An ad-hoc check uses the first placement."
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
        "radius": {
          "default": null,
          "description": "The smallest bend radius this anchor's bend allows, in mm (above 0). A saved rounded\ncorner needs its own radius. In an ad-hoc check, this defaults to the call's `radius`.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "round": {
          "default": false,
          "description": "Whether the cable may round past this corner at its radius, instead of passing through\nit. Only a corner between two spans can be rounded: the first and last anchors are the\ncable's ends. Default: the cable passes through.",
          "type": "boolean"
        },
        "slides": {
          "default": false,
          "description": "Whether the cable slides through this anchor (a ring or guide) instead of being tied\nthere, so length can move between the spans on either side. Only a corner between two\nspans can slide. Read only for a route with `lengths`. Default: tied.",
          "type": "boolean"
        }
      },
      "required": [
        "occurrence",
        "point"
      ],
      "type": "object"
    },
    "RouteGuideParam": {
      "additionalProperties": false,
      "description": "A support face meeting a perpendicular face at a rounded edge. The guide extends\nindefinitely along the edge (`along` × `normal`), not just across the part's width.",
      "properties": {
        "along": {
          "description": "A nonzero world direction `[x, y, z]` in the support face, perpendicular to `normal`.\nPoints across the edge from the support towards the far side, not along the edge.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "normal": {
          "description": "The support face's outward normal towards the cable, a nonzero world direction `[x, y, z]`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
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
          "description": "A world point in mm on the edge where the faces would meet before rounding."
        },
        "radius": {
          "description": "The guide's fillet radius in mm, not a minimum bend radius for the cable. At contact\non the round, the centreline is this radius plus half the cable's `od` from its axis.",
          "exclusiveMinimum": 0,
          "maximum": 1000000.0,
          "type": "number"
        }
      },
      "required": [
        "occurrence",
        "point",
        "along",
        "normal",
        "radius"
      ],
      "type": "object"
    },
    "RouteWallParam": {
      "additionalProperties": false,
      "description": "A plane or cylinder the cable leans on, anchored to a part.",
      "properties": {
        "normal": {
          "default": null,
          "description": "A nonzero direction `[x, y, z]` read where `point` is. It points towards the cable's\nside of a plane or along a cylinder's axis.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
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
          "description": "An occurrence or component id or name (0 or \"root\": root), or the full occurrence path (up to 64 ids; [] is root). When saving an anchor, the reference must resolve to one placement; use an occurrence id or full path to resolve ambiguity. An ad-hoc check uses the first placement."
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
        "radius": {
          "default": null,
          "description": "A rounded wall: the cylinder of this radius (mm, above 0) about the axis `normal`\nthrough `point`, the cable outside it — the cylinder runs its whole axis, so keep the\ncable near the corner's plane. Without it the wall is a plane. At contact, the distance\nfrom the cylinder's axis to the cable's centreline is the sum of their radii.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "occurrence",
        "point",
        "normal"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "not": {
        "anyOf": [
          {
            "required": [
              "study"
            ]
          },
          {
            "required": [
              "joint"
            ]
          },
          {
            "required": [
              "from"
            ]
          },
          {
            "required": [
              "to"
            ]
          },
          {
            "required": [
              "index"
            ]
          },
          {
            "required": [
              "samples"
            ]
          }
        ]
      },
      "properties": {
        "current_pose": {
          "enum": [
            true
          ]
        }
      },
      "required": [
        "current_pose"
      ]
    },
    {
      "not": {
        "required": [
          "joint"
        ]
      },
      "properties": {
        "current_pose": {
          "enum": [
            false
          ]
        }
      },
      "required": [
        "study"
      ]
    },
    {
      "not": {
        "required": [
          "study"
        ]
      },
      "properties": {
        "current_pose": {
          "enum": [
            false
          ]
        }
      },
      "required": [
        "joint",
        "from",
        "to"
      ]
    }
  ],
  "description": "Check a cable, hose or wire route in its current pose or along a motion, without changing the design.\nThe route is either `anchors` given here, or a saved `route` by id or name — exactly one\nof the two.",
  "not": {
    "properties": {
      "guide": {
        "type": "object"
      },
      "wall": {
        "type": "object"
      }
    },
    "required": [
      "wall",
      "guide"
    ]
  },
  "oneOf": [
    {
      "properties": {
        "anchors": {
          "type": "array"
        }
      },
      "required": [
        "anchors"
      ]
    },
    {
      "required": [
        "route"
      ]
    }
  ],
  "properties": {
    "against": {
      "description": "Check clearance against these parts and their descendants. Give `od` or use the saved\nroute's outside diameter. Leave `against` out to skip clearance.",
      "items": {
        "$ref": "#/$defs/PartRef"
      },
      "type": "array"
    },
    "anchors": {
      "description": "The route's anchors, in order along it: 2 to 64. Give these, or a saved `route` —\nnot both, and not neither.",
      "items": {
        "$ref": "#/$defs/RouteAnchorParam"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "budget_s": {
      "default": null,
      "description": "With `against`: seconds the clearance check runs for, at most a day. Past them it stops with\nwhat it found, and the reply says where. Default: a work budget.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "current_pose": {
      "default": false,
      "description": "Take one sample where the parts are placed, ignoring uncaptured moves and exploded views.\nLeave out `study`, `joint`, `from`, `to`, `index` and `samples`. Otherwise give a study\nor a joint with both endpoints.",
      "type": "boolean"
    },
    "cut_length": {
      "default": null,
      "description": "The length the cable is cut to, in mm (above 0). Reports spare length and the deepest\nslack loop relative to the anchor polyline. Does not set the solver's `lengths`.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "from": {
      "$ref": "#/$defs/JointValue",
      "description": "With `joint`: the value the motion starts at."
    },
    "guide": {
      "anyOf": [
        {
          "$ref": "#/$defs/RouteGuideParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "A support with a rounded right-angle corner, infinite along the edge. It moves with\n`occurrence` for this check only: it changes neither the saved route nor its Cable body.\nThe bends, self-contact and `solved_against` read the shape solved against the guide;\n`shape.wall` reports contact or failure. Needs `lengths` and an `od`. Not with `wall`."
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
    "lengths": {
      "default": null,
      "description": "With `anchors`: the cable's length on each span, in mm (one a span, each at least its\nanchors' distance at every pose). With it, the check solves the shape a cable of those\nlengths takes at every pose and reports its bends (`shape`). A saved route uses its own.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "od": {
      "default": null,
      "description": "The cable's outside diameter, in mm (above 0). A `wall` or `guide` holds the cable's\ncentreline half this distance from its surface. Defaults to the saved route's diameter.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "radius": {
      "default": null,
      "description": "The smallest bend radius every anchor without its own allows, in mm (above 0).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "route": {
      "description": "A saved route to check, by id or name. Give this, or `anchors` — not both, and not\nneither. With `against` or `solved_against`, the route's own outside diameter stands in\nwhen `od` is left out.",
      "type": [
        "number",
        "string"
      ]
    },
    "samples": {
      "description": "How many points the motion is sampled at: 2 to 500 (a fraction rounds). Default: the study's steps + 1, or 100 for a joint.",
      "maximum": 500.0,
      "minimum": 2,
      "type": "number"
    },
    "solved_against": {
      "description": "Check the solved cable's body for overlap against these parts and their descendants, at\neach pose the motion reaches: the same shape `shape` reports, swept into a solid. Needs\nthe route's `lengths` and an `od`, and cannot be given with `against` (call twice to\ncompare the sketch clearance with the solved cable's overlap). Poses the motion never\nreached, shapes that did not solve and bodies that did not build are reported as not\nchecked, never as clear. Every body under the parts listed is checked, up to 256 bodies\nin all; a body whose exact box stays apart from the cable's at a pose is cleared without\na kernel query. Leave `solved_against` out to skip the check.",
      "items": {
        "$ref": "#/$defs/PartRef"
      },
      "type": "array"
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
    },
    "wall": {
      "anyOf": [
        {
          "$ref": "#/$defs/RouteWallParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "A wall the cable leans on: a plane through `point` with `normal` (any length above 0),\nor with `radius` a rounded one — a cylinder of that radius about the axis `normal`\nthrough `point`, the cable outside it. Both are read where the part `occurrence` places\nthem and turn with it; the cable's own side of a plane is the one `normal` names. The\nwall can push, never pull, at a touch or along a stretch. A pose the solver cannot hold\nhas no solved shape and does not count as clear. Needs the route's `lengths` and an `od`;\nthe bends, self-contact and `solved_against` all read the leaned shape."
    }
  },
  "title": "RouteCheckParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`route.check\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchors ` | ` integer ` | Yes | How many anchors the route lists. | minimum: ` 0 `; format: ` "uint" ` |
| ` length ` | [` RouteLength `](#output-json-schema-type-routelength) | Yes | The route's length envelope over the motion. |  |
| ` lengths_mm ` | ` array ` of (` number `) | Yes | The straight polyline's length through the anchors at every sample, in mm: the anchors' reach, not the cable along its bends (\`routed\_mm\` is that). \`length\`, \`worst\`, \`shortest\`, \`excess\_mm\` and \`slack\_loop\` read it. |  |
| ` routed_mm ` | ` array ` of (` number \| null `) | Yes | The cable's length along the path the route lays at every sample, in mm, bends included: with lengths, the shape solved at the pose (\`null\` where it did not solve); with corners marked \`round\`, the centreline with them rounded (\`null\` where the arcs do not fit); with neither, the polyline, which is then the route's own path. |  |
| ` samples ` | ` integer ` | Yes | How many samples were taken. One for \`current\_pose\`, at sample 0. | minimum: ` 0 `; format: ` "uint" ` |
| ` shortest ` | [` RoutePose `](#output-json-schema-type-routepose) | Yes | The pose where the route is shortest. |  |
| ` stopped_at ` | ` integer \| null ` | Yes | The sample where the motion stopped short, or \`null\`: the check ends there. | minimum: ` 0 `; format: ` "uint" ` |
| ` stopped_by_contact ` | [` ContactStop `](#output-json-schema-type-contactstop) \| ` null ` | Yes | Where contact stopped the joints, or \`null\`. |  |
| ` stopped_by_loop ` | [` LoopStop `](#output-json-schema-type-loopstop) \| ` null ` | Yes | Where a loop stopped the joints, or \`null\`. |  |
| ` turns ` | ` array ` of ([` RouteTurn `](#output-json-schema-type-routeturn)) | Yes | The turn at each anchor the route bends through: every anchor but the first and last. |  |
| ` worst ` | [` RoutePose `](#output-json-schema-type-routepose) | Yes | The pose where the route is longest. |  |
| ` clearance ` | [` RouteClearance `](#output-json-schema-type-routeclearance) \| ` null ` | No | With \`against\`: the tube's clearance to the parts listed. |  |
| ` excess_mm ` | ` array \| null ` | No | With \`cut\_length\`: the cut minus the anchor polyline length in mm. A positive value does not mean the cable can reach around a guide: see \`shape.samples\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` ribbon ` | [` RouteRibbon `](#output-json-schema-type-routeribbon) \| ` null ` | No | With a saved route whose \`section\` is a ribbon: how the flat cable lies along the route as laid along its anchors at every pose the motion reached: each rounded corner's bend (edgewise or over its face) and the twist between the anchors that hold its face. |  |
| ` rounded ` | [` RouteRounded `](#output-json-schema-type-routerounded) \| ` null ` | No | With a \`round\` anchor: the corners it marks, at every pose the motion reached — whether their arcs fit on the spans, and the centreline length with them rounded. The polyline report above is unchanged. |  |
| ` shape ` | [` RouteShape `](#output-json-schema-type-routeshape) \| ` null ` | No | With lengths (the call's or the saved route's): the shape the cable takes at every pose — the curve of least bending through the anchors that holds the lengths — and its bends. With a \`wall\` or \`guide\`, \`shape.wall\` says what the cable did. |  |
| ` slack_loop ` | [` RouteSlackLoop `](#output-json-schema-type-routeslackloop) \| ` null ` | No | With \`cut\_length\`: the deepest slack loop any span forms at any pose, every span checked as if it held all the spare length (the worst case), or \`null\`: no spare length anywhere. |  |
| ` solved_interference ` | [` RouteSolvedInterference `](#output-json-schema-type-routesolvedinterference) \| ` null ` | No | With \`solved\_against\`: the solved cable's body against the parts listed, at every pose the motion reached. Poses not reached, shapes not solved and bodies not built are reported as not checked, never as clear. |  |


### Structure: ` clearance `

- ` anyOf 1 ` — [` RouteClearance `](#output-json-schema-type-routeclearance)
- ` anyOf 2 ` — ` null `

### Structure: ` excess_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` lengths_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` ribbon `

- ` anyOf 1 ` — [` RouteRibbon `](#output-json-schema-type-routeribbon)
- ` anyOf 2 ` — ` null `

### Structure: ` rounded `

- ` anyOf 1 ` — [` RouteRounded `](#output-json-schema-type-routerounded)
- ` anyOf 2 ` — ` null `

### Structure: ` routed_mm `

- ` Array item ` — ` number \| null `: format: ` "double" `

### Structure: ` shape `

- ` anyOf 1 ` — [` RouteShape `](#output-json-schema-type-routeshape)
- ` anyOf 2 ` — ` null `

### Structure: ` slack_loop `

- ` anyOf 1 ` — [` RouteSlackLoop `](#output-json-schema-type-routeslackloop)
- ` anyOf 2 ` — ` null `

### Structure: ` solved_interference `

- ` anyOf 1 ` — [` RouteSolvedInterference `](#output-json-schema-type-routesolvedinterference)
- ` anyOf 2 ` — ` null `

### Structure: ` stopped_by_contact `

- ` anyOf 1 ` — [` ContactStop `](#output-json-schema-type-contactstop)
- ` anyOf 2 ` — ` null `

### Structure: ` stopped_by_loop `

- ` anyOf 1 ` — [` LoopStop `](#output-json-schema-type-loopstop)
- ` anyOf 2 ` — ` null `

### Structure: ` turns `

- ` Array item ` — [` RouteTurn `](#output-json-schema-type-routeturn)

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


#### Output JSON Schema type RouteBend

` object `

A bend of the solved cable.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | Where on the cable, as a world point at that pose. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` radius_mm ` | ` number ` | Yes | The bend's radius, in mm. | format: ` "double" ` |
| ` sample ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` span ` | ` integer ` | Yes | The span it is on (between anchors \`span\` and \`span\` + 1). | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteClearance

` object `

Sampled clearance between the straight-span tube and the chosen parts. With \`against\` given the report is always present. Without a measurement it omits the gap, pose, part and point.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| null ` | No | The nearest point on that part, world, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` at_sample ` | ` integer \| null ` | No | The pose of the smallest gap. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` min_mm ` | ` number \| null ` | No | The smallest sampled surface gap in mm, less the tube and part chord tolerances and clamped to zero. A positive gap does not rule out a clash between samples, at a rounded bend or slack loop, or when one closed surface lies entirely inside the other. | format: ` "double" ` |
| ` part ` | ` string \| null ` | No | The part the tube came nearest to, by name. |  |
| ` stopped_at ` | ` integer \| null ` | No | The first sample skipped due to the work or time budget, if the budget ran out. | minimum: ` 0 `; format: ` "uint" ` |


#### Output JSON Schema type RouteDisplacement

` object `

The cable's displacement from its accepted installation at one solved pose.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max_mm ` | ` number ` | Yes | The largest distance in mm from an accepted node to its nearest point on the pose's polyline. | format: ` "double" ` |
| ` sample ` | ` integer ` | Yes | The first sample where the displacement reaches its maximum. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteJointValues

` object `

One driven joint's values at a pose, as the motion asked for them and as it reached them.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` values ` | ` array ` of (` number `) | Yes | Its values, one a degree of freedom. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteLength

` object `

The route's length over the motion.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max_mm ` | ` number ` | Yes | The largest length the route needs, in mm. | format: ` "double" ` |
| ` min_mm ` | ` number ` | Yes | The smallest length the route needs, in mm. | format: ` "double" ` |
| ` swing_mm ` | ` number ` | Yes | How much the needed length changes over the motion, in mm: max − min, what every cycle flexes the cable by. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteOverlap

` string `

What the solved cable's body and a part's body come to at one pose. \`no\_overlap\` is the bodies' interiors certified apart (pure contact counts: it says nothing about a positive gap); \`overlap\` is a shared volume above the app's noise floor, as \`inspect.interference\` takes it; \`uncertain\` is a pair the kernel could not decide, or a shared volume under that noise floor — real, but too small to count, and not a certified separation; \`unchecked\` is a pair the check did not reach (a body that did not build, or its work or time budget ran out). enum: ` ["overlap", "no_overlap", "uncertain", "unchecked"] `


#### Output JSON Schema type RoutePose

` object `

A pose of the motion, by its sample, with the route's length there.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` length_mm ` | ` number ` | Yes | The route's length there, in mm. | format: ` "double" ` |
| ` sample ` | ` integer ` | Yes | The sample, 0 first. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteRibbon

` object `

A flat cable along its route over the motion. Its face is held at the anchors with a \`normal\`, and at each rounded corner along the whole bend (flat around it without a normal); between those it twists evenly, the shorter way round.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bends ` | ` array ` of ([` RouteRibbonBend `](#output-json-schema-type-routeribbonbend)) | Yes | Each rounded corner's bend, at the pose it leans most from a flat bend. |  |
| ` edgewise ` | ` boolean ` | Yes | Whether any corner bends the ribbon edgewise at any pose laid. |  |
| ` max_deg_per_mm ` | ` number \| null ` | Yes | The fastest twist anywhere at any pose laid, degrees a mm, or \`null\`: no pose was laid. | format: ` "double" ` |
| ` thickness_mm ` | ` number ` | Yes | The ribbon's thickness, mm. | format: ` "double" ` |
| ` twists ` | ` array ` of ([` RouteRibbonTwist `](#output-json-schema-type-routeribbontwist)) | Yes | The twist between each two neighbouring anchors that hold the face, at the pose it twists fastest. |  |
| ` unlaid ` | ` array ` of ([` RouteRibbonUnlaid `](#output-json-schema-type-routeribbonunlaid)) | Yes | The poses where the ribbon could not be laid, with why: not checked, never clear. |  |
| ` width_mm ` | ` number ` | Yes | The ribbon's width, mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteRibbonBend

` object `

How one rounded corner bends a flat cable.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchor ` | ` integer ` | Yes | The corner's anchor (0 first). | minimum: ` 0 `; format: ` "uint" ` |
| ` at_sample ` | ` integer ` | Yes | The pose where it leans most. | minimum: ` 0 `; format: ` "uint" ` |
| ` edgewise ` | ` boolean ` | Yes | Whether the bend is edgewise: the face leans more than 1 degree from a flat bend, which a flat cable takes only by creasing. |  |
| ` edgewise_deg ` | ` number ` | Yes | How far the ribbon's face leans from a flat bend, degrees: 0 bends it over its face (about its width), 90 wholly in its own plane. | format: ` "double" ` |
| ` folds ` | ` boolean ` | Yes | Whether the radius is under half the ribbon's thickness, which folds it. |  |
| ` radius_mm ` | ` number ` | Yes | The bend's radius, mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteRibbonTwist

` object `

A flat cable's twist between two anchors that hold its face.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at_sample ` | ` integer ` | Yes | The pose where it twists fastest. | minimum: ` 0 `; format: ` "uint" ` |
| ` deg_per_mm ` | ` number ` | Yes | The twist over that length, degrees a mm, unsigned. | format: ` "double" ` |
| ` from_anchor ` | ` integer ` | Yes | The anchor it twists from (0 first). | minimum: ` 0 `; format: ` "uint" ` |
| ` length_mm ` | ` number ` | Yes | The ribbon's length between them, mm. | format: ` "double" ` |
| ` to_anchor ` | ` integer ` | Yes | The anchor it twists to. | minimum: ` 0 `; format: ` "uint" ` |
| ` twist_deg ` | ` number ` | Yes | The twist, degrees, right hand about the direction of travel (from the first anchor to the last), in (-180, 180\]. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteRibbonUnlaid

` object `

A pose where a flat cable could not be laid along its route.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` reason ` | ` string ` | Yes | Why. |  |
| ` sample ` | ` integer ` | Yes | The pose. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteRounded

` object `

The corners \`round\` marks, at every pose the motion reached: whether their tangent arcs fit on the spans, and the centreline length with them rounded. The samples cover the poses the motion reached: one that stopped short ends at the pose where it stopped, which is not necessarily the pose asked for.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` corners ` | ` array ` of (` integer `) | Yes | The anchors marked \`round\`, by their place in \`anchors\`. |  |
| ` samples ` | ` array ` of ([` RouteRoundedSample `](#output-json-schema-type-routeroundedsample)) | Yes | One entry per pose the motion reached, in order. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` length ` | [` RouteLength `](#output-json-schema-type-routelength) \| ` null ` | No | The rounded length's envelope, present only when the arcs fit at every pose reached. |  |


#### Output JSON Schema type RouteRoundedSample

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

One pose's rounding of the corners \`round\` marks.

- ` oneOf 1 ` — ` object `: The arcs fit. \`length\_mm\` is the centreline length with the corners rounded, at the radii given: not the cable's required cut length, and not a promise that the whole cable meets its bend limit where a corner is left unrounded.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` length_mm ` — ` number ` (required in this object): The centreline length with the rounded corners, in mm. format: ` "double" `
    - ` result ` — ` "fits" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): The pose, as \`lengths\_mm\` numbers them. minimum: ` 0 `; format: ` "uint" `
- ` oneOf 2 ` — ` object `: The arcs fit, but a rounded corner's radius is less than half the cable's outside diameter (the call's \`od\` or the saved route's own): the cable cannot bend that tight without folding its inner side on itself, so the pose has no length (#32658).
    - ` corner ` — ` integer ` (required in this object): The corner, by its place in \`anchors\`. minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` min_radius_mm ` — ` number ` (required in this object): Half the cable's outside diameter: the least radius it bends to, in mm. format: ` "double" `
    - ` radius_mm ` — ` number ` (required in this object): The corner's radius, in mm. format: ` "double" `
    - ` result ` — ` "folds" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
- ` oneOf 3 ` — ` object `: A span is short of the straight the arcs take from its two ends.
    - ` deficit_mm ` — ` number ` (required in this object): How much the span is short, in mm. format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` result ` — ` "short_span" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` span ` — ` integer ` (required in this object): The span: the anchors \`span\` and \`span\` + 1. minimum: ` 0 `; format: ` "uint" `
- ` oneOf 4 ` — ` object `: A corner cannot be rounded at all.
    - ` corner ` — ` integer ` (required in this object): The anchor, by its place in \`anchors\`. minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` reason ` — [` RouteUnrounded `](#output-json-schema-type-routeunrounded) (required in this object)
    - ` result ` — ` "unrounded_corner" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
- ` oneOf 5 ` — ` object `: The numbers cannot settle a span: its straight is within their tolerance of what the arcs need, so the arcs may just fit, or be short by less than that.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` result ` — ` "unresolved_span" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` span ` — ` integer ` (required in this object): The span: the anchors \`span\` and \`span\` + 1. minimum: ` 0 `; format: ` "uint" `
    - ` within_mm ` — ` number ` (required in this object): How close the span's straight is to what the arcs need, at most: the tolerance the numbers settle the span at — the lengths' rounding, plus the arcs' own error where a turn near a fold-back magnifies it — in mm. format: ` "double" `
- ` oneOf 6 ` — ` object `: The numbers cannot settle a corner's turn.
    - ` corner ` — ` integer ` (required in this object): The anchor, by its place in \`anchors\`. minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` reason ` — [` RouteUnresolved `](#output-json-schema-type-routeunresolved) (required in this object)
    - ` result ` — ` "unresolved_corner" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `

#### Output JSON Schema type RouteSelfContact

` object `

Where the cable comes nearest itself.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | Midway between the two nearest points, as a world point at that pose. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` distance_mm ` | ` number ` | Yes | Centreline to centreline, in mm. | format: ` "double" ` |
| ` sample ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteShape

` object `

The shape a cable of set lengths takes along the motion: the curve of least bending through the anchors, holding each tied span's length (across a sliding anchor, only the sum), and leaving an anchor along its direction where it has one. Each pose is solved from the one before, so a loop stays on its side.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` samples ` | ` array ` of ([` RouteShapeSample `](#output-json-schema-type-routeshapesample)) | Yes | Every pose the motion reached. |  |
| ` tightest ` | [` RouteBend `](#output-json-schema-type-routebend) \| ` null ` | Yes | The tightest bend over the poses solved, or \`null\`: none of them bends the cable. Poses not solved (too short, straightened, unsettled) are in \`samples\` only: read them there before taking \`null\` for a straight cable. |  |
| ` displacement ` | [` RouteDisplacement `](#output-json-schema-type-routedisplacement) \| ` null ` | No | The largest displacement over all solved poses. The check measures from each node of the accepted installation to the nearest point on each solved pose's polyline. It does not check the reverse direction, so it can miss a detour between nodes. Omitted if the accepted installation is missing or unreadable, or if no pose solved. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` followed_accepted ` | ` boolean \| null ` | No | With a saved route: whether the chain followed the installation the user accepted (\`route.accept\`). \`true\`: the first pose was seeded from it; \`false\`: the route holds an acceptance but it could not seed (its saved centreline does not read back — re-accept it), so the solve started cold. Omitted when there is no accepted installation. |  |
| ` poses_below_radius ` | ` integer \| null ` | No | With \`radius\`: how many poses bend the cable tighter than it. | minimum: ` 0 `; format: ` "uint" ` |
| ` self_contact ` | [` RouteSelfContact `](#output-json-schema-type-routeselfcontact) \| ` null ` | No | With an outside diameter (the call's \`od\` or the saved route's): the nearest the cable comes to itself, where two parts of it more than two diameters apart along it lie nearer than the diameter, or \`null\`: nowhere on the poses solved (\`samples\` lists the others). |  |
| ` wall ` | ` array \| null ` | No | With a \`wall\` or \`guide\`: what the cable did at every pose the motion reached. |  |


#### Output JSON Schema type RouteShapeSample

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

One pose's shape.

- ` oneOf 1 ` — ` object `: Solved: the tightest bend's radius, in mm (\`null\`: straight).
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` result ` — ` "solved" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` tightest_mm ` — ` number \| null ` (required in this object): format: ` "double" `
- ` oneOf 2 ` — ` object `: A span (or a run joined by sliding anchors, \`first\` to \`last\`) falls short of reaching its anchors or wrapping the guide by \`deficit\_mm\`.
    - ` deficit_mm ` — ` number ` (required in this object): format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` first ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` last ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` result ` — ` "too_short" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
- ` oneOf 3 ` — ` object `: The solve did not settle; \`residual\_mm\` is how far a span's end still missed its anchor.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` residual_mm ` — ` number ` (required in this object): format: ` "double" `
    - ` result ` — ` "unsettled" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
- ` oneOf 4 ` — ` object `: Span \`span\` is pulled straight, so the cable cannot leave anchor \`anchor\` along that anchor's direction: it needs more length to turn there.
    - ` anchor ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` result ` — ` "straightened" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` span ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
- ` oneOf 5 ` — ` object `: The wall the cable would lean on cannot be held as asked: the reason. The pose has no solved shape — the wall block says the same.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` reason ` — ` string ` (required in this object)
    - ` result ` — ` "wall_refused" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `

#### Output JSON Schema type RouteSlackLoop

` object `

The deepest slack loop the spare length of a \`cut\_length\` cable can form.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at_sample ` | ` integer ` | Yes | The pose the loop is deepest at. | minimum: ` 0 `; format: ` "uint" ` |
| ` depth_mm ` | ` number ` | Yes | How far the loop reaches from the span's line, in mm. | format: ` "double" ` |
| ` span ` | ` integer ` | Yes | The span the loop is deepest on: the anchors \`span\` and \`span\` + 1. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteSolvedInterference

` object `

With \`solved\_against\`: the solved cable's body against the parts listed, at every pose the motion reached — the same shape \`shape\` reports, swept into a solid. The body is swept along arcs fitted to that solved centreline, as the Cable feature's body is, so the bend report's radii and this body's surface come from one solved shape, at the fit's own precision. The sketch tube's \`clearance\` answers a different question (the tube on the anchor polyline) and can stand clear where this reports an overlap.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` decided ` | ` integer ` | Yes | How many pose-and-part pairs were decided: an overlap or a certified no-overlap. | minimum: ` 0 `; format: ` "uint" ` |
| ` samples ` | ` array ` of ([` RouteSolvedSample `](#output-json-schema-type-routesolvedsample)) | Yes | Every pose the motion reached, in order. Poses past \`stopped\_at\` were never visited: they are absent here too. |  |
| ` undecided ` | ` integer ` | Yes | How many were left without a verdict: uncertain or unchecked. A reply with a nonzero \`undecided\` never says the cable stands clear. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteSolvedSample

` object `

The solved cable's check at one pose the motion reached.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` parts ` | ` array ` of ([` RouteSolvedVerdict `](#output-json-schema-type-routesolvedverdict)) | Yes | One entry a checked part, in the order \`solved\_against\` lists them. Empty when \`unbuilt\` says why no body stands. |  |
| ` reached ` | ` array ` of ([` RouteJointValues `](#output-json-schema-type-routejointvalues)) | Yes | The joint values the pose reached: a pose the motion stopped short of holds at its stop, and the cable is read there. |  |
| ` requested ` | ` array ` of ([` RouteJointValues `](#output-json-schema-type-routejointvalues)) | Yes | The joint values the pose asked for. |  |
| ` sample ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` unbuilt ` | ` string \| null ` | No | Why no cable body stands at this pose, or \`null\`: one was built and checked. The shape that did not solve is also in \`shape.samples\`; the reason here stands on its own. |  |


#### Output JSON Schema type RouteSolvedVerdict

` object `

What the solved cable's body comes to against one checked part at one pose.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body on that part. |  |
| ` part ` | ` string ` | Yes | The part's occurrence, by name. |  |
| ` result ` | [` RouteOverlap `](#output-json-schema-type-routeoverlap) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | ` string \| null ` | No | Why the pair was left without a verdict, when it was. |  |
| ` volume_mm3 ` | ` number \| null ` | No | The volume the two bodies share, in mm³, when one was measured: an overlap, or the sliver an \`uncertain\` verdict names. | format: ` "double" ` |


#### Output JSON Schema type RouteTurn

` object `

The turn at one anchor the route bends through.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchor ` | ` integer ` | Yes | The anchor, by its place in \`anchors\` (0 first). | minimum: ` 0 `; format: ` "uint" ` |
| ` at_sample ` | ` integer ` | Yes | The sample where that largest turn is. | minimum: ` 0 `; format: ` "uint" ` |
| ` max_deg ` | ` number ` | Yes | The largest turn the route makes at the anchor over the motion, in degrees: the change of travel direction, 0 for a route that runs straight through, 180 for one that folds back. | format: ` "double" ` |
| ` arc_mm ` | ` number \| null ` | No | The length of the bend's arc at \`radius\_mm\`, in mm, or \`null\` with it. | format: ` "double" ` |
| ` bulge_mm ` | ` number \| null ` | No | The bend's sagitta: how far the arc dips from the chord joining its ends, in mm — how much the bend cuts inside the polyline corner — or \`null\` with it. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` folds ` | ` boolean ` | No | Present, and \`true\`, when \`radius\_mm\` is less than half the cable's outside diameter (the call's \`od\` or the saved route's own): the cable cannot bend that tight without folding its inner side on itself (#32658). |  |
| ` radius_mm ` | ` number \| null ` | No | The bend radius the anchor allows, in mm, or \`null\`: none was given. | format: ` "double" ` |


#### Output JSON Schema type RouteUnresolved

` "reversal" ` \| ` "coincident" `

Why a corner's turn cannot be settled.

- ` oneOf 1 ` — ` "reversal" `: The turn is too close to a fold-back for the numbers to read.
- ` oneOf 2 ` — ` "coincident" `: The anchors are too close, at the pose's size, to tell a short span from none.

#### Output JSON Schema type RouteUnrounded

` "fold_back" ` \| ` "coincident" `

Why a corner cannot be rounded.

- ` oneOf 1 ` — ` "fold_back" `: The route folds straight back at the anchor: no arc rounds a reversal.
- ` oneOf 2 ` — ` "coincident" `: The anchor sits on its neighbour: there is no span to round.

#### Output JSON Schema type RouteWallSample

` object ` \| ` object ` \| ` object ` \| ` object `

One pose's support, when \`route.check\` was given a \`wall\` or \`guide\`.

- ` oneOf 1 ` — ` object `: The cable stands clear of the wall: nothing to lean on.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` result ` — ` "free" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
- ` oneOf 2 ` — ` object `: The cable leans on the wall: the stretch it rests on, in world mm at that pose — from where the cable first takes the wall to where it leaves it, the cable's centreline, a cable radius off the wall's own surface. A touch is a stretch whose ends meet. \`bend\_mm\` gives the tightest bend radius along the stretch, including its ends. Omitted when the cable is straight there. One contact is reported — the loaded one when the solve holds the wall, else the longest landing: the cable can also touch elsewhere without a reaction.
    - ` at ` — ` array ` of (` number `) (required in this object): The touch itself, or the point halfway along the cable's contact with the wall. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` bend_mm ` — ` number \| null `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` from ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` result ` — ` "contact" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` to ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
- ` oneOf 3 ` — ` object `: The support cannot be held as asked: the reason. A proven guide shortfall also reports \`too\_short\` with \`deficit\_mm\` in \`shape.samples\`. There is no solved shape.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` reason ` — ` string ` (required in this object)
    - ` result ` — ` "unsupported" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
- ` oneOf 4 ` — ` object `: The pose's shape itself did not solve (too short, unsettled, straightened): read it in \`shape.samples\`.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` result ` — ` "not_solved" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `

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
    "RouteBend": {
      "description": "A bend of the solved cable.",
      "properties": {
        "at": {
          "description": "Where on the cable, as a world point at that pose.",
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
        },
        "radius_mm": {
          "description": "The bend's radius, in mm.",
          "format": "double",
          "type": "number"
        },
        "sample": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "span": {
          "description": "The span it is on (between anchors `span` and `span` + 1).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sample",
        "span",
        "radius_mm",
        "at"
      ],
      "type": "object"
    },
    "RouteClearance": {
      "description": "Sampled clearance between the straight-span tube and the chosen parts. With `against`\ngiven the report is always present. Without a measurement it omits the gap, pose, part and point.",
      "properties": {
        "at": {
          "description": "The nearest point on that part, world, in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "at_sample": {
          "description": "The pose of the smallest gap.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "min_mm": {
          "description": "The smallest sampled surface gap in mm, less the tube and part chord tolerances and\nclamped to zero. A positive gap does not rule out a clash between samples, at a rounded\nbend or slack loop, or when one closed surface lies entirely inside the other.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "part": {
          "description": "The part the tube came nearest to, by name.",
          "type": [
            "string",
            "null"
          ]
        },
        "stopped_at": {
          "description": "The first sample skipped due to the work or time budget, if the budget ran out.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "RouteDisplacement": {
      "description": "The cable's displacement from its accepted installation at one solved pose.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_mm": {
          "description": "The largest distance in mm from an accepted node to its nearest point on the pose's polyline.",
          "format": "double",
          "type": "number"
        },
        "sample": {
          "description": "The first sample where the displacement reaches its maximum.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sample",
        "max_mm"
      ],
      "type": "object"
    },
    "RouteJointValues": {
      "description": "One driven joint's values at a pose, as the motion asked for them and as it reached them.",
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
        "values": {
          "description": "Its values, one a degree of freedom.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        }
      },
      "required": [
        "joint",
        "values"
      ],
      "type": "object"
    },
    "RouteLength": {
      "description": "The route's length over the motion.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_mm": {
          "description": "The largest length the route needs, in mm.",
          "format": "double",
          "type": "number"
        },
        "min_mm": {
          "description": "The smallest length the route needs, in mm.",
          "format": "double",
          "type": "number"
        },
        "swing_mm": {
          "description": "How much the needed length changes over the motion, in mm: max − min, what every cycle\nflexes the cable by.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "min_mm",
        "max_mm",
        "swing_mm"
      ],
      "type": "object"
    },
    "RouteOverlap": {
      "description": "What the solved cable's body and a part's body come to at one pose. `no_overlap` is the\nbodies' interiors certified apart (pure contact counts: it says nothing about a positive\ngap); `overlap` is a shared volume above the app's noise floor, as `inspect.interference`\ntakes it; `uncertain` is a pair the kernel could not decide, or a shared volume under that\nnoise floor — real, but too small to count, and not a certified separation; `unchecked` is\na pair the check did not reach (a body that did not build, or its work or time budget ran\nout).",
      "enum": [
        "overlap",
        "no_overlap",
        "uncertain",
        "unchecked"
      ],
      "type": "string"
    },
    "RoutePose": {
      "description": "A pose of the motion, by its sample, with the route's length there.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "length_mm": {
          "description": "The route's length there, in mm.",
          "format": "double",
          "type": "number"
        },
        "sample": {
          "description": "The sample, 0 first.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sample",
        "length_mm"
      ],
      "type": "object"
    },
    "RouteRibbon": {
      "description": "A flat cable along its route over the motion. Its face is held at the anchors with a\n`normal`, and at each rounded corner along the whole bend (flat around it without a normal);\nbetween those it twists evenly, the shorter way round.",
      "properties": {
        "bends": {
          "description": "Each rounded corner's bend, at the pose it leans most from a flat bend.",
          "items": {
            "$ref": "#/$defs/RouteRibbonBend"
          },
          "type": "array"
        },
        "edgewise": {
          "description": "Whether any corner bends the ribbon edgewise at any pose laid.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_deg_per_mm": {
          "description": "The fastest twist anywhere at any pose laid, degrees a mm, or `null`: no pose was laid.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "thickness_mm": {
          "description": "The ribbon's thickness, mm.",
          "format": "double",
          "type": "number"
        },
        "twists": {
          "description": "The twist between each two neighbouring anchors that hold the face, at the pose it\ntwists fastest.",
          "items": {
            "$ref": "#/$defs/RouteRibbonTwist"
          },
          "type": "array"
        },
        "unlaid": {
          "description": "The poses where the ribbon could not be laid, with why: not checked, never clear.",
          "items": {
            "$ref": "#/$defs/RouteRibbonUnlaid"
          },
          "type": "array"
        },
        "width_mm": {
          "description": "The ribbon's width, mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "width_mm",
        "thickness_mm",
        "bends",
        "twists",
        "edgewise",
        "max_deg_per_mm",
        "unlaid"
      ],
      "type": "object"
    },
    "RouteRibbonBend": {
      "description": "How one rounded corner bends a flat cable.",
      "properties": {
        "anchor": {
          "description": "The corner's anchor (0 first).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "at_sample": {
          "description": "The pose where it leans most.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "edgewise": {
          "description": "Whether the bend is edgewise: the face leans more than 1 degree from a flat bend, which a\nflat cable takes only by creasing.",
          "type": "boolean"
        },
        "edgewise_deg": {
          "description": "How far the ribbon's face leans from a flat bend, degrees: 0 bends it over its face (about\nits width), 90 wholly in its own plane.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "folds": {
          "description": "Whether the radius is under half the ribbon's thickness, which folds it.",
          "type": "boolean"
        },
        "radius_mm": {
          "description": "The bend's radius, mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "anchor",
        "radius_mm",
        "edgewise_deg",
        "edgewise",
        "folds",
        "at_sample"
      ],
      "type": "object"
    },
    "RouteRibbonTwist": {
      "description": "A flat cable's twist between two anchors that hold its face.",
      "properties": {
        "at_sample": {
          "description": "The pose where it twists fastest.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "deg_per_mm": {
          "description": "The twist over that length, degrees a mm, unsigned.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from_anchor": {
          "description": "The anchor it twists from (0 first).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "length_mm": {
          "description": "The ribbon's length between them, mm.",
          "format": "double",
          "type": "number"
        },
        "to_anchor": {
          "description": "The anchor it twists to.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "twist_deg": {
          "description": "The twist, degrees, right hand about the direction of travel (from the first anchor to the\nlast), in (-180, 180].",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "from_anchor",
        "to_anchor",
        "twist_deg",
        "length_mm",
        "deg_per_mm",
        "at_sample"
      ],
      "type": "object"
    },
    "RouteRibbonUnlaid": {
      "description": "A pose where a flat cable could not be laid along its route.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "description": "Why.",
          "type": "string"
        },
        "sample": {
          "description": "The pose.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sample",
        "reason"
      ],
      "type": "object"
    },
    "RouteRounded": {
      "description": "The corners `round` marks, at every pose the motion reached: whether their tangent arcs\nfit on the spans, and the centreline length with them rounded. The samples cover the\nposes the motion reached: one that stopped short ends at the pose where it stopped, which\nis not necessarily the pose asked for.",
      "properties": {
        "corners": {
          "description": "The anchors marked `round`, by their place in `anchors`.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "length": {
          "anyOf": [
            {
              "$ref": "#/$defs/RouteLength"
            },
            {
              "type": "null"
            }
          ],
          "description": "The rounded length's envelope, present only when the arcs fit at every pose reached."
        },
        "samples": {
          "description": "One entry per pose the motion reached, in order.",
          "items": {
            "$ref": "#/$defs/RouteRoundedSample"
          },
          "type": "array"
        }
      },
      "required": [
        "corners",
        "samples"
      ],
      "type": "object"
    },
    "RouteRoundedSample": {
      "description": "One pose's rounding of the corners `round` marks.",
      "oneOf": [
        {
          "description": "The arcs fit. `length_mm` is the centreline length with the corners rounded, at the\nradii given: not the cable's required cut length, and not a promise that the whole\ncable meets its bend limit where a corner is left unrounded.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "length_mm": {
              "description": "The centreline length with the rounded corners, in mm.",
              "format": "double",
              "type": "number"
            },
            "result": {
              "const": "fits",
              "type": "string"
            },
            "sample": {
              "description": "The pose, as `lengths_mm` numbers them.",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample",
            "length_mm"
          ],
          "type": "object"
        },
        {
          "description": "The arcs fit, but a rounded corner's radius is less than half the cable's outside\ndiameter (the call's `od` or the saved route's own): the cable cannot bend that tight\nwithout folding its inner side on itself, so the pose has no length (#32658).",
          "properties": {
            "corner": {
              "description": "The corner, by its place in `anchors`.",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "min_radius_mm": {
              "description": "Half the cable's outside diameter: the least radius it bends to, in mm.",
              "format": "double",
              "type": "number"
            },
            "radius_mm": {
              "description": "The corner's radius, in mm.",
              "format": "double",
              "type": "number"
            },
            "result": {
              "const": "folds",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample",
            "corner",
            "radius_mm",
            "min_radius_mm"
          ],
          "type": "object"
        },
        {
          "description": "A span is short of the straight the arcs take from its two ends.",
          "properties": {
            "deficit_mm": {
              "description": "How much the span is short, in mm.",
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "result": {
              "const": "short_span",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "span": {
              "description": "The span: the anchors `span` and `span` + 1.",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample",
            "span",
            "deficit_mm"
          ],
          "type": "object"
        },
        {
          "description": "A corner cannot be rounded at all.",
          "properties": {
            "corner": {
              "description": "The anchor, by its place in `anchors`.",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "reason": {
              "$ref": "#/$defs/RouteUnrounded"
            },
            "result": {
              "const": "unrounded_corner",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample",
            "corner",
            "reason"
          ],
          "type": "object"
        },
        {
          "description": "The numbers cannot settle a span: its straight is within their tolerance of what the\narcs need, so the arcs may just fit, or be short by less than that.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "result": {
              "const": "unresolved_span",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "span": {
              "description": "The span: the anchors `span` and `span` + 1.",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "within_mm": {
              "description": "How close the span's straight is to what the arcs need, at most: the tolerance\nthe numbers settle the span at — the lengths' rounding, plus the arcs' own\nerror where a turn near a fold-back magnifies it — in mm.",
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "result",
            "sample",
            "span",
            "within_mm"
          ],
          "type": "object"
        },
        {
          "description": "The numbers cannot settle a corner's turn.",
          "properties": {
            "corner": {
              "description": "The anchor, by its place in `anchors`.",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "reason": {
              "$ref": "#/$defs/RouteUnresolved"
            },
            "result": {
              "const": "unresolved_corner",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample",
            "corner",
            "reason"
          ],
          "type": "object"
        }
      ]
    },
    "RouteSelfContact": {
      "description": "Where the cable comes nearest itself.",
      "properties": {
        "at": {
          "description": "Midway between the two nearest points, as a world point at that pose.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "distance_mm": {
          "description": "Centreline to centreline, in mm.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "sample": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sample",
        "distance_mm",
        "at"
      ],
      "type": "object"
    },
    "RouteShape": {
      "description": "The shape a cable of set lengths takes along the motion: the curve of least bending through\nthe anchors, holding each tied span's length (across a sliding anchor, only the sum), and\nleaving an anchor along its direction where it has one. Each pose is solved from the one\nbefore, so a loop stays on its side.",
      "properties": {
        "displacement": {
          "anyOf": [
            {
              "$ref": "#/$defs/RouteDisplacement"
            },
            {
              "type": "null"
            }
          ],
          "description": "The largest displacement over all solved poses. The check measures from each node of\nthe accepted installation to the nearest point on each solved pose's polyline. It does\nnot check the reverse direction, so it can miss a detour between nodes. Omitted if the\naccepted installation is missing or unreadable, or if no pose solved."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "followed_accepted": {
          "description": "With a saved route: whether the chain followed the installation the user accepted\n(`route.accept`). `true`: the first pose was seeded from it; `false`: the route holds an\nacceptance but it could not seed (its saved centreline does not read back — re-accept\nit), so the solve started cold. Omitted when there is no accepted installation.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "poses_below_radius": {
          "description": "With `radius`: how many poses bend the cable tighter than it.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "samples": {
          "description": "Every pose the motion reached.",
          "items": {
            "$ref": "#/$defs/RouteShapeSample"
          },
          "type": "array"
        },
        "self_contact": {
          "anyOf": [
            {
              "$ref": "#/$defs/RouteSelfContact"
            },
            {
              "type": "null"
            }
          ],
          "description": "With an outside diameter (the call's `od` or the saved route's): the nearest the cable\ncomes to itself, where two parts of it more than two diameters apart along it lie nearer\nthan the diameter, or `null`: nowhere on the poses solved (`samples` lists the others)."
        },
        "tightest": {
          "anyOf": [
            {
              "$ref": "#/$defs/RouteBend"
            },
            {
              "type": "null"
            }
          ],
          "description": "The tightest bend over the poses solved, or `null`: none of them bends the cable. Poses\nnot solved (too short, straightened, unsettled) are in `samples` only: read them there\nbefore taking `null` for a straight cable."
        },
        "wall": {
          "description": "With a `wall` or `guide`: what the cable did at every pose the motion reached.",
          "items": {
            "$ref": "#/$defs/RouteWallSample"
          },
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "samples",
        "tightest"
      ],
      "type": "object"
    },
    "RouteShapeSample": {
      "description": "One pose's shape.",
      "oneOf": [
        {
          "description": "Solved: the tightest bend's radius, in mm (`null`: straight).",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "result": {
              "const": "solved",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "tightest_mm": {
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            }
          },
          "required": [
            "result",
            "sample",
            "tightest_mm"
          ],
          "type": "object"
        },
        {
          "description": "A span (or a run joined by sliding anchors, `first` to `last`) falls short of\nreaching its anchors or wrapping the guide by `deficit_mm`.",
          "properties": {
            "deficit_mm": {
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "first": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "last": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "result": {
              "const": "too_short",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample",
            "first",
            "last",
            "deficit_mm"
          ],
          "type": "object"
        },
        {
          "description": "The solve did not settle; `residual_mm` is how far a span's end still missed its anchor.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "residual_mm": {
              "format": "double",
              "type": "number"
            },
            "result": {
              "const": "unsettled",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample",
            "residual_mm"
          ],
          "type": "object"
        },
        {
          "description": "Span `span` is pulled straight, so the cable cannot leave anchor `anchor` along that\nanchor's direction: it needs more length to turn there.",
          "properties": {
            "anchor": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "result": {
              "const": "straightened",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "span": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample",
            "span",
            "anchor"
          ],
          "type": "object"
        },
        {
          "description": "The wall the cable would lean on cannot be held as asked: the reason. The pose has no\nsolved shape — the wall block says the same.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "reason": {
              "type": "string"
            },
            "result": {
              "const": "wall_refused",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample",
            "reason"
          ],
          "type": "object"
        }
      ]
    },
    "RouteSlackLoop": {
      "description": "The deepest slack loop the spare length of a `cut_length` cable can form.",
      "properties": {
        "at_sample": {
          "description": "The pose the loop is deepest at.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "depth_mm": {
          "description": "How far the loop reaches from the span's line, in mm.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "span": {
          "description": "The span the loop is deepest on: the anchors `span` and `span` + 1.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "span",
        "at_sample",
        "depth_mm"
      ],
      "type": "object"
    },
    "RouteSolvedInterference": {
      "description": "With `solved_against`: the solved cable's body against the parts listed, at every pose the\nmotion reached — the same shape `shape` reports, swept into a solid. The body is swept along\narcs fitted to that solved centreline, as the Cable feature's body is, so the bend report's\nradii and this body's surface come from one solved shape, at the fit's own precision. The\nsketch tube's `clearance` answers a different question (the tube on the anchor polyline) and\ncan stand clear where this reports an overlap.",
      "properties": {
        "decided": {
          "description": "How many pose-and-part pairs were decided: an overlap or a certified no-overlap.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "samples": {
          "description": "Every pose the motion reached, in order. Poses past `stopped_at` were never visited:\nthey are absent here too.",
          "items": {
            "$ref": "#/$defs/RouteSolvedSample"
          },
          "type": "array"
        },
        "undecided": {
          "description": "How many were left without a verdict: uncertain or unchecked. A reply with a nonzero\n`undecided` never says the cable stands clear.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "samples",
        "decided",
        "undecided"
      ],
      "type": "object"
    },
    "RouteSolvedSample": {
      "description": "The solved cable's check at one pose the motion reached.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "parts": {
          "description": "One entry a checked part, in the order `solved_against` lists them. Empty when `unbuilt`\nsays why no body stands.",
          "items": {
            "$ref": "#/$defs/RouteSolvedVerdict"
          },
          "type": "array"
        },
        "reached": {
          "description": "The joint values the pose reached: a pose the motion stopped short of holds at its stop,\nand the cable is read there.",
          "items": {
            "$ref": "#/$defs/RouteJointValues"
          },
          "type": "array"
        },
        "requested": {
          "description": "The joint values the pose asked for.",
          "items": {
            "$ref": "#/$defs/RouteJointValues"
          },
          "type": "array"
        },
        "sample": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "unbuilt": {
          "description": "Why no cable body stands at this pose, or `null`: one was built and checked. The shape\nthat did not solve is also in `shape.samples`; the reason here stands on its own.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "sample",
        "requested",
        "reached",
        "parts"
      ],
      "type": "object"
    },
    "RouteSolvedVerdict": {
      "description": "What the solved cable's body comes to against one checked part at one pose.",
      "properties": {
        "body": {
          "description": "The body on that part.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "part": {
          "description": "The part's occurrence, by name.",
          "type": "string"
        },
        "reason": {
          "description": "Why the pair was left without a verdict, when it was.",
          "type": [
            "string",
            "null"
          ]
        },
        "result": {
          "$ref": "#/$defs/RouteOverlap"
        },
        "volume_mm3": {
          "description": "The volume the two bodies share, in mm³, when one was measured: an overlap, or the\nsliver an `uncertain` verdict names.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "part",
        "body",
        "result"
      ],
      "type": "object"
    },
    "RouteTurn": {
      "description": "The turn at one anchor the route bends through.",
      "properties": {
        "anchor": {
          "description": "The anchor, by its place in `anchors` (0 first).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "arc_mm": {
          "description": "The length of the bend's arc at `radius_mm`, in mm, or `null` with it.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "at_sample": {
          "description": "The sample where that largest turn is.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "bulge_mm": {
          "description": "The bend's sagitta: how far the arc dips from the chord joining its ends, in mm — how\nmuch the bend cuts inside the polyline corner — or `null` with it.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "folds": {
          "description": "Present, and `true`, when `radius_mm` is less than half the cable's outside diameter (the\ncall's `od` or the saved route's own): the cable cannot bend that tight without folding its\ninner side on itself (#32658).",
          "type": "boolean"
        },
        "max_deg": {
          "description": "The largest turn the route makes at the anchor over the motion, in degrees: the change of\ntravel direction, 0 for a route that runs straight through, 180 for one that folds back.",
          "format": "double",
          "type": "number"
        },
        "radius_mm": {
          "description": "The bend radius the anchor allows, in mm, or `null`: none was given.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "anchor",
        "max_deg",
        "at_sample"
      ],
      "type": "object"
    },
    "RouteUnresolved": {
      "description": "Why a corner's turn cannot be settled.",
      "oneOf": [
        {
          "const": "reversal",
          "description": "The turn is too close to a fold-back for the numbers to read.",
          "type": "string"
        },
        {
          "const": "coincident",
          "description": "The anchors are too close, at the pose's size, to tell a short span from none.",
          "type": "string"
        }
      ]
    },
    "RouteUnrounded": {
      "description": "Why a corner cannot be rounded.",
      "oneOf": [
        {
          "const": "fold_back",
          "description": "The route folds straight back at the anchor: no arc rounds a reversal.",
          "type": "string"
        },
        {
          "const": "coincident",
          "description": "The anchor sits on its neighbour: there is no span to round.",
          "type": "string"
        }
      ]
    },
    "RouteWallSample": {
      "description": "One pose's support, when `route.check` was given a `wall` or `guide`.",
      "oneOf": [
        {
          "description": "The cable stands clear of the wall: nothing to lean on.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "result": {
              "const": "free",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample"
          ],
          "type": "object"
        },
        {
          "description": "The cable leans on the wall: the stretch it rests on, in world mm at that pose — from\nwhere the cable first takes the wall to where it leaves it, the cable's centreline, a\ncable radius off the wall's own surface. A touch is a stretch whose ends meet.\n`bend_mm` gives the tightest bend radius along the stretch, including its ends.\nOmitted when the cable is straight there. One contact is reported — the loaded one\nwhen the solve holds the wall, else the longest landing: the cable can also touch\nelsewhere without a reaction.",
          "properties": {
            "at": {
              "description": "The touch itself, or the point halfway along the cable's contact with the wall.",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "bend_mm": {
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "from": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "result": {
              "const": "contact",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "to": {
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
            "result",
            "sample",
            "at",
            "from",
            "to"
          ],
          "type": "object"
        },
        {
          "description": "The support cannot be held as asked: the reason. A proven guide shortfall also\nreports `too_short` with `deficit_mm` in `shape.samples`. There is no solved shape.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "reason": {
              "type": "string"
            },
            "result": {
              "const": "unsupported",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample",
            "reason"
          ],
          "type": "object"
        },
        {
          "description": "The pose's shape itself did not solve (too short, unsettled, straightened): read it in\n`shape.samples`.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "result": {
              "const": "not_solved",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `route.check` returns.",
  "properties": {
    "anchors": {
      "description": "How many anchors the route lists.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "clearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/RouteClearance"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `against`: the tube's clearance to the parts listed."
    },
    "excess_mm": {
      "description": "With `cut_length`: the cut minus the anchor polyline length in mm. A positive value\ndoes not mean the cable can reach around a guide: see `shape.samples`.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "length": {
      "$ref": "#/$defs/RouteLength",
      "description": "The route's length envelope over the motion."
    },
    "lengths_mm": {
      "description": "The straight polyline's length through the anchors at every sample, in mm: the anchors'\nreach, not the cable along its bends (`routed_mm` is that). `length`, `worst`,\n`shortest`, `excess_mm` and `slack_loop` read it.",
      "items": {
        "format": "double",
        "type": "number"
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
    "ribbon": {
      "anyOf": [
        {
          "$ref": "#/$defs/RouteRibbon"
        },
        {
          "type": "null"
        }
      ],
      "description": "With a saved route whose `section` is a ribbon: how the flat cable lies along the route\nas laid along its anchors at every pose the motion reached: each rounded corner's bend\n(edgewise or over its face) and the twist between the anchors that hold its face."
    },
    "rounded": {
      "anyOf": [
        {
          "$ref": "#/$defs/RouteRounded"
        },
        {
          "type": "null"
        }
      ],
      "description": "With a `round` anchor: the corners it marks, at every pose the motion reached —\nwhether their arcs fit on the spans, and the centreline length with them rounded. The\npolyline report above is unchanged."
    },
    "routed_mm": {
      "description": "The cable's length along the path the route lays at every sample, in mm, bends included:\nwith lengths, the shape solved at the pose (`null` where it did not solve); with corners\nmarked `round`, the centreline with them rounded (`null` where the arcs do not fit); with\nneither, the polyline, which is then the route's own path.",
      "items": {
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "type": "array"
    },
    "samples": {
      "description": "How many samples were taken. One for `current_pose`, at sample 0.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "shape": {
      "anyOf": [
        {
          "$ref": "#/$defs/RouteShape"
        },
        {
          "type": "null"
        }
      ],
      "description": "With lengths (the call's or the saved route's): the shape the cable takes at every pose\n— the curve of least bending through the anchors that holds the lengths — and its bends.\nWith a `wall` or `guide`, `shape.wall` says what the cable did."
    },
    "shortest": {
      "$ref": "#/$defs/RoutePose",
      "description": "The pose where the route is shortest."
    },
    "slack_loop": {
      "anyOf": [
        {
          "$ref": "#/$defs/RouteSlackLoop"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `cut_length`: the deepest slack loop any span forms at any pose, every span checked\nas if it held all the spare length (the worst case), or `null`: no spare length anywhere."
    },
    "solved_interference": {
      "anyOf": [
        {
          "$ref": "#/$defs/RouteSolvedInterference"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `solved_against`: the solved cable's body against the parts listed, at every pose\nthe motion reached. Poses not reached, shapes not solved and bodies not built are\nreported as not checked, never as clear."
    },
    "stopped_at": {
      "description": "The sample where the motion stopped short, or `null`: the check ends there.",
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
    "turns": {
      "description": "The turn at each anchor the route bends through: every anchor but the first and last.",
      "items": {
        "$ref": "#/$defs/RouteTurn"
      },
      "type": "array"
    },
    "worst": {
      "$ref": "#/$defs/RoutePose",
      "description": "The pose where the route is longest."
    }
  },
  "required": [
    "anchors",
    "samples",
    "lengths_mm",
    "routed_mm",
    "length",
    "worst",
    "shortest",
    "turns",
    "stopped_at",
    "stopped_by_loop",
    "stopped_by_contact"
  ],
  "title": "RouteChecked",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
route: a saved route, by id or name — or anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true: the cable may round past this corner at its radius, instead of passing through it (only a corner between two spans, and it needs a radius: the anchor's own or the call's)}…] (2…64, in order along the route) — one of the two, not both; radius?: the bend radius every anchor without its own allows (mm, above 0); saved rounded corners keep their own radii; od?: the cable's outside diameter (mm, above 0): it sizes the fold check of the turns and the rounded corners (a radius under half of it folds the cable), and with against: [parts] the tube around the route is checked against, or solved_against: [parts] the solved cable's body is checked for overlap. A saved route's own diameter stands in when `od` is left out (the parts the anchors sit on usually stay out: the cable passes through their glands); against: [parts] the tube around the anchor polyline is checked against (a sampled surface gap, not a collision certificate); solved_against: [parts] the body the route's lengths solve at each reached pose is checked for overlap against (every body under them, up to 256; needs the lengths; poses not reached, shapes not solved and bodies not built are reported as not checked, never as clear; not with `against` — call twice to compare); wall?: {occurrence: id|name or occurrence path, point: [x,y,z], normal: [x,y,z], radius?: mm} — a plane through `point` with `normal` on the cable's side, or with `radius` a cylinder about the axis `normal` through `point`, with the cable outside it. The wall moves with its part and can push, never pull, at a touch or along a stretch. Needs `lengths` and `od`; the bends, self-contact and `solved_against` all read the leaned shape (shape.wall says what the cable did at each pose: free | contact {at, from, to, bend_mm?} — `at` is the touch itself or halfway along the stretch from `from` to `to`; the ends coincide for a touch; the cable can also touch elsewhere without a reaction — one contact is reported | unsupported {reason} | not_solved); guide?: {occurrence: id|name or occurrence path, point: [x,y,z] on the edge before rounding, along: [x,y,z] pointing over the edge, normal: [x,y,z] out of the support face, radius: mm above 0} — the face, quarter circle and far face move with the part and extend indefinitely along the edge (`along` × `normal`). This check does not change the saved route or its Cable body. Needs `lengths` and `od`. Give `guide` or `wall`, not both. Read `shape.wall` for contact and `shape.samples` for a length deficit or a failed solve; cut_length?: the length the cable is cut to (mm, above 0): the spare length at every pose, and the deepest slack loop a span forms with it; budget_s?: seconds the clearance and overlap checks run for (above 0, at most 86400; past them they stop with what they found); current_pose: true for one sample where the parts are placed, ignoring uncaptured moves and exploded views (omit study, joint, from, to, index and samples). Otherwise give study: id|name, or joint: id|name with from and to (degrees for angles, mm for distances, or expressions) and index? (which value, default 0); samples? (2…500, default the study's steps + 1, or 100) → anchors, samples, lengths_mm (each sample's straight polyline through the anchors, not the cable along its bends), routed_mm (each sample's cable along the path the route lays, bends included: the solved shape with lengths, the rounded centreline with `round` corners, else the polyline; null where the shape does not solve or the arcs do not fit), length {min_mm, max_mm, swing_mm}, worst {sample, length_mm}, shortest {sample, length_mm}, turns [{anchor, max_deg, at_sample, radius_mm?, arc_mm?, bulge_mm?, folds?: true when the anchor's radius is less than half the cable's outside diameter (the call's `od` or the saved route's own), so the cable cannot bend there without folding its inner side}], stopped_at, stopped_by_loop, stopped_by_contact, excess_mm?, slack_loop? {span, at_sample, depth_mm}?, rounded? {corners: [the anchors marked `round`], samples: [{result: fits, sample, length_mm: the centreline with the corners rounded, at their radii} | {result: folds, sample, corner, radius_mm, min_radius_mm: the arcs fit but this corner's radius is under half the cable's outside diameter (min_radius_mm), so the cable would fold there} | {result: short_span, sample, span, deficit_mm} | {result: unrounded_corner, sample, corner, reason: fold_back|coincident} | {result: unresolved_span, sample, span, within_mm: the span's straight is within this of what the arcs need} | {result: unresolved_corner, sample, corner, reason: reversal|coincident}] (each pose the motion reached; an arc takes its straight off each span it joins, and a span between two rounded corners holds both), length? {min_mm, max_mm, swing_mm} (only when every reached pose fits)}, clearance? {min_mm, at_sample, part, at, stopped_at?} (sampled surface gap only, not a collision certificate), shape? (with lengths: the call's `lengths` for `anchors` — one a span in mm, with each anchor's direction? and slides? as `route.create` takes them — or a saved route's own: the curve of least bending through the anchors that holds the lengths, solved at every pose from the one before) {samples: [{result: solved, sample, tightest_mm} | {result: too_short, sample, first, last, deficit_mm} | {result: unsettled, sample, residual_mm} | {result: straightened, sample, span, anchor} | {result: wall_refused, sample, reason}], tightest: {sample, span, radius_mm, at} or null, poses_below_radius? (with `radius`), self_contact? (with an od: {sample, distance_mm, at} or null)}, solved_interference? (with `solved_against`) {samples: [{sample, requested: [{joint, values}], reached: [{joint, values}], unbuilt?: why no cable body stands at the pose, parts: [{part, body, result: overlap|no_overlap|uncertain|unchecked, reason?, volume_mm3?}]}] (every pose the motion reached; past `stopped_at` none were visited), decided, undecided}, ribbon? (a saved route with a ribbon `section`, laid along its anchors) {width_mm, thickness_mm, bends: [{anchor, radius_mm, edgewise_deg: how far the face leans from a flat bend (0 over its face, 90 in its own plane), edgewise: over 1°, folds: radius under half the thickness, at_sample}], twists: [{from_anchor, to_anchor, twist_deg, length_mm, deg_per_mm, at_sample}] (between neighbouring anchors that hold the face; each at its fastest pose), edgewise, max_deg_per_mm, unlaid: [{sample, reason}]} (the design is not changed)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "trace",
  "id": "route.check",
  "label": "Route Check",
  "panel": "",
  "params": "route: a saved route, by id or name — or anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true: the cable may round past this corner at its radius, instead of passing through it (only a corner between two spans, and it needs a radius: the anchor's own or the call's)}…] (2…64, in order along the route) — one of the two, not both; radius?: the bend radius every anchor without its own allows (mm, above 0); saved rounded corners keep their own radii; od?: the cable's outside diameter (mm, above 0): it sizes the fold check of the turns and the rounded corners (a radius under half of it folds the cable), and with against: [parts] the tube around the route is checked against, or solved_against: [parts] the solved cable's body is checked for overlap. A saved route's own diameter stands in when `od` is left out (the parts the anchors sit on usually stay out: the cable passes through their glands); against: [parts] the tube around the anchor polyline is checked against (a sampled surface gap, not a collision certificate); solved_against: [parts] the body the route's lengths solve at each reached pose is checked for overlap against (every body under them, up to 256; needs the lengths; poses not reached, shapes not solved and bodies not built are reported as not checked, never as clear; not with `against` — call twice to compare); wall?: {occurrence: id|name or occurrence path, point: [x,y,z], normal: [x,y,z], radius?: mm} — a plane through `point` with `normal` on the cable's side, or with `radius` a cylinder about the axis `normal` through `point`, with the cable outside it. The wall moves with its part and can push, never pull, at a touch or along a stretch. Needs `lengths` and `od`; the bends, self-contact and `solved_against` all read the leaned shape (shape.wall says what the cable did at each pose: free | contact {at, from, to, bend_mm?} — `at` is the touch itself or halfway along the stretch from `from` to `to`; the ends coincide for a touch; the cable can also touch elsewhere without a reaction — one contact is reported | unsupported {reason} | not_solved); guide?: {occurrence: id|name or occurrence path, point: [x,y,z] on the edge before rounding, along: [x,y,z] pointing over the edge, normal: [x,y,z] out of the support face, radius: mm above 0} — the face, quarter circle and far face move with the part and extend indefinitely along the edge (`along` × `normal`). This check does not change the saved route or its Cable body. Needs `lengths` and `od`. Give `guide` or `wall`, not both. Read `shape.wall` for contact and `shape.samples` for a length deficit or a failed solve; cut_length?: the length the cable is cut to (mm, above 0): the spare length at every pose, and the deepest slack loop a span forms with it; budget_s?: seconds the clearance and overlap checks run for (above 0, at most 86400; past them they stop with what they found); current_pose: true for one sample where the parts are placed, ignoring uncaptured moves and exploded views (omit study, joint, from, to, index and samples). Otherwise give study: id|name, or joint: id|name with from and to (degrees for angles, mm for distances, or expressions) and index? (which value, default 0); samples? (2…500, default the study's steps + 1, or 100) → anchors, samples, lengths_mm (each sample's straight polyline through the anchors, not the cable along its bends), routed_mm (each sample's cable along the path the route lays, bends included: the solved shape with lengths, the rounded centreline with `round` corners, else the polyline; null where the shape does not solve or the arcs do not fit), length {min_mm, max_mm, swing_mm}, worst {sample, length_mm}, shortest {sample, length_mm}, turns [{anchor, max_deg, at_sample, radius_mm?, arc_mm?, bulge_mm?, folds?: true when the anchor's radius is less than half the cable's outside diameter (the call's `od` or the saved route's own), so the cable cannot bend there without folding its inner side}], stopped_at, stopped_by_loop, stopped_by_contact, excess_mm?, slack_loop? {span, at_sample, depth_mm}?, rounded? {corners: [the anchors marked `round`], samples: [{result: fits, sample, length_mm: the centreline with the corners rounded, at their radii} | {result: folds, sample, corner, radius_mm, min_radius_mm: the arcs fit but this corner's radius is under half the cable's outside diameter (min_radius_mm), so the cable would fold there} | {result: short_span, sample, span, deficit_mm} | {result: unrounded_corner, sample, corner, reason: fold_back|coincident} | {result: unresolved_span, sample, span, within_mm: the span's straight is within this of what the arcs need} | {result: unresolved_corner, sample, corner, reason: reversal|coincident}] (each pose the motion reached; an arc takes its straight off each span it joins, and a span between two rounded corners holds both), length? {min_mm, max_mm, swing_mm} (only when every reached pose fits)}, clearance? {min_mm, at_sample, part, at, stopped_at?} (sampled surface gap only, not a collision certificate), shape? (with lengths: the call's `lengths` for `anchors` — one a span in mm, with each anchor's direction? and slides? as `route.create` takes them — or a saved route's own: the curve of least bending through the anchors that holds the lengths, solved at every pose from the one before) {samples: [{result: solved, sample, tightest_mm} | {result: too_short, sample, first, last, deficit_mm} | {result: unsettled, sample, residual_mm} | {result: straightened, sample, span, anchor} | {result: wall_refused, sample, reason}], tightest: {sample, span, radius_mm, at} or null, poses_below_radius? (with `radius`), self_contact? (with an od: {sample, distance_mm, at} or null)}, solved_interference? (with `solved_against`) {samples: [{sample, requested: [{joint, values}], reached: [{joint, values}], unbuilt?: why no cable body stands at the pose, parts: [{part, body, result: overlap|no_overlap|uncertain|unchecked, reason?, volume_mm3?}]}] (every pose the motion reached; past `stopped_at` none were visited), decided, undecided}, ribbon? (a saved route with a ribbon `section`, laid along its anchors) {width_mm, thickness_mm, bends: [{anchor, radius_mm, edgewise_deg: how far the face leans from a flat bend (0 over its face, 90 in its own plane), edgewise: over 1°, folds: radius under half the thickness, at_sample}], twists: [{from_anchor, to_anchor, twist_deg, length_mm, deg_per_mm, at_sample}] (between neighbouring anchors that hold the face; each at its fastest pose), edgewise, max_deg_per_mm, unlaid: [{sample, reason}]} (the design is not changed)",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | input: modified, output: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | input: modified, output: modified |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
