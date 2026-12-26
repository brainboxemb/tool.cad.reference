{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "route.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-route.check.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.check.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/RouteAnchorParam/properties/normal ` | See value pair 1 | See value pair 1 |
| ` /$defs/RouteWallParam/description ` | ` "A planar wall the cable leans on, anchored to a part." ` | ` "A plane or cylinder the cable leans on, anchored to a part." ` |
| ` /$defs/RouteWallParam/properties/normal/description ` | `` "The plane's normal, `[x, y, z]` of any length above 0, naming the cable's own side of\nthe wall. Read where `point` is." `` | `` "A nonzero direction `[x, y, z]` read where `point` is. It points towards the cable's\nside of a plane or along a cylinder's axis." `` |
| ` /$defs/RouteWallParam/properties/radius/description ` | See value pair 4 | See value pair 4 |
| ` /anyOf ` | See value pair 5 | See value pair 5 |
| ` /description ` | `` "Check a cable, hose or wire route along a motion, on a copy: the design is not changed.\nThe route is either `anchors` given here, or a saved `route` by id or name — exactly one\nof the two." `` | `` "Check a cable, hose or wire route in its current pose or along a motion, without changing the design.\nThe route is either `anchors` given here, or a saved `route` by id or name — exactly one\nof the two." `` |
| ` /properties/current_pose ` | See value pair 7 | See value pair 7 |
| ` /properties/od/description ` | See value pair 8 | See value pair 8 |
| ` /properties/solved_against/description ` | See value pair 9 | See value pair 9 |
| ` /properties/wall/description ` | See value pair 10 | See value pair 10 |

#### Value pair 1: ` /$defs/RouteAnchorParam/properties/normal `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
}
```

#### Value pair 4: ` /$defs/RouteWallParam/properties/radius/description `

**0.61.0**

```json
"A rounded wall: the cylinder of this radius (mm, above 0) about the axis `normal`\nthrough `point`, the cable outside it — the cylinder runs its whole axis, so keep the\ncable near the corner's plane. Without it the wall is a plane. A rounded wall props the\ncable's bend open where it touches: the cable's centreline keeps at least the wall's\nradius there, plus the cable's own."
```

**0.73.0**

```json
"A rounded wall: the cylinder of this radius (mm, above 0) about the axis `normal`\nthrough `point`, the cable outside it — the cylinder runs its whole axis, so keep the\ncable near the corner's plane. Without it the wall is a plane. At contact, the distance\nfrom the cylinder's axis to the cable's centreline is the sum of their radii."
```

#### Value pair 5: ` /anyOf `

**0.61.0**

Not present.

**0.73.0**

```json
[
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
]
```

#### Value pair 7: ` /properties/current_pose `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": false,
  "description": "Take one sample where the parts are placed, ignoring uncaptured moves and exploded views.\nLeave out `study`, `joint`, `from`, `to`, `index` and `samples`. Otherwise give a study\nor a joint with both endpoints.",
  "type": "boolean"
}
```

#### Value pair 8: ` /properties/od/description `

**0.61.0**

```json
"The cable's outside diameter, in mm (above 0). An explicit `od` requires `against` or\n`solved_against`.\nThe tube around the route is checked against these parts. The parts the route's anchors sit on usually\nstay out of that list: the cable passes through their glands."
```

**0.73.0**

```json
"The cable's outside diameter, in mm (above 0). The wall holds the cable's centreline\nhalf this distance from its surface. Defaults to the saved route's diameter."
```

#### Value pair 9: ` /properties/solved_against/description `

**0.61.0**

```json
"Check the solved cable's body for overlap against these parts and their descendants, at\neach pose the motion reaches: the same shape `shape` reports, swept into a solid. Needs\nthe route's `lengths` and an `od`, and cannot be given with `against` (call twice to\ncompare the sketch clearance with the solved cable's overlap). Poses the motion never\nreached, shapes that did not solve and bodies that did not build are reported as not\nchecked, never as clear. Leave `solved_against` out to skip the check."
```

**0.73.0**

```json
"Check the solved cable's body for overlap against these parts and their descendants, at\neach pose the motion reaches: the same shape `shape` reports, swept into a solid. Needs\nthe route's `lengths` and an `od`, and cannot be given with `against` (call twice to\ncompare the sketch clearance with the solved cable's overlap). Poses the motion never\nreached, shapes that did not solve and bodies that did not build are reported as not\nchecked, never as clear. Every body under the parts listed is checked, up to 256 bodies\nin all; a body whose exact box stays apart from the cable's at a pose is cleared without\na kernel query. Leave `solved_against` out to skip the check."
```

#### Value pair 10: ` /properties/wall/description `

**0.61.0**

```json
"A wall the cable leans on: a plane through `point` with `normal` (any length above 0),\nor with `radius` a rounded one — a cylinder of that radius about the axis `normal`\nthrough `point`, the cable outside it. Both are read where the part `occurrence` places\nthem and turn with it; the cable's own side of a plane is the one `normal` names. The\nsolve at each pose the motion reaches finds the cable's equilibrium leaning on the wall:\none touch, pushed and never pulled. Where the cable would take the wall along a stretch\n(a contact interval), the pose says so and is never passed off as clear. A rounded wall\nprops the cable's bend open where it touches: the cable's centreline keeps at least the\nwall's radius there, plus the cable's own. Needs the route's `lengths` and an `od`; the\nbends, the self-contact and `solved_against` all read the leaned shape."
```

**0.73.0**

```json
"A wall the cable leans on: a plane through `point` with `normal` (any length above 0),\nor with `radius` a rounded one — a cylinder of that radius about the axis `normal`\nthrough `point`, the cable outside it. Both are read where the part `occurrence` places\nthem and turn with it; the cable's own side of a plane is the one `normal` names. The\nwall can push, never pull, at a touch or along a stretch. A pose the solver cannot hold\nhas no solved shape and does not count as clear. Needs the route's `lengths` and an `od`;\nthe bends, self-contact and `solved_against` all read the leaned shape."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/RouteDisplacement ` | See value pair 1 | See value pair 1 |
| ` /$defs/RouteRibbon ` | See value pair 2 | See value pair 2 |
| ` /$defs/RouteRibbonBend ` | See value pair 3 | See value pair 3 |
| ` /$defs/RouteRibbonTwist ` | See value pair 4 | See value pair 4 |
| ` /$defs/RouteRibbonUnlaid ` | See value pair 5 | See value pair 5 |
| ` /$defs/RouteRoundedSample/oneOf ` | See value pair 6 | See value pair 6 |
| ` /$defs/RouteShape/properties/displacement ` | See value pair 7 | See value pair 7 |
| ` /$defs/RouteShape/properties/followed_accepted/description ` | See value pair 8 | See value pair 8 |
| ` /$defs/RouteTurn/properties/folds ` | See value pair 9 | See value pair 9 |
| ` /$defs/RouteWallSample/oneOf ` | See value pair 10 | See value pair 10 |
| ` /properties/lengths_mm/description ` | ` "The route's length at every sample, in mm." ` | `` "The straight polyline's length through the anchors at every sample, in mm: the anchors'\nreach, not the cable along its bends (`routed_mm` is that). `length`, `worst`,\n`shortest`, `excess_mm` and `slack_loop` read it." `` |
| ` /properties/ribbon ` | See value pair 12 | See value pair 12 |
| ` /properties/routed_mm ` | See value pair 13 | See value pair 13 |
| ` /properties/samples/description ` | ` "How many samples were taken." ` | `` "How many samples were taken. One for `current_pose`, at sample 0." `` |
| ` /required ` | ` ["anchors", "samples", "lengths_mm", "length", "worst", "shortest", "turns", "stopped_at", "stopped_by_loop", "stopped_by_contact"] ` | ` ["anchors", "samples", "lengths_mm", "routed_mm", "length", "worst", "shortest", "turns", "stopped_at", "stopped_by_loop", "stopped_by_contact"] ` |

#### Value pair 1: ` /$defs/RouteDisplacement `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
}
```

#### Value pair 2: ` /$defs/RouteRibbon `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
}
```

#### Value pair 3: ` /$defs/RouteRibbonBend `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
}
```

#### Value pair 4: ` /$defs/RouteRibbonTwist `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
}
```

#### Value pair 5: ` /$defs/RouteRibbonUnlaid `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
}
```

#### Value pair 6: ` /$defs/RouteRoundedSample/oneOf `

**0.61.0**

```json
[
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
```

**0.73.0**

```json
[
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
```

#### Value pair 7: ` /$defs/RouteShape/properties/displacement `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/RouteDisplacement"
    },
    {
      "type": "null"
    }
  ],
  "description": "The largest displacement over all solved poses. The check measures from each node of\nthe accepted installation to the nearest point on each solved pose's polyline. It does\nnot check the reverse direction, so it can miss a detour between nodes. Omitted if the\naccepted installation is missing or unreadable, or if no pose solved."
}
```

#### Value pair 8: ` /$defs/RouteShape/properties/followed_accepted/description `

**0.61.0**

```json
"With a saved route: whether the chain followed the installation the user accepted\n(`route.accept`). `true`: the first pose was seeded from it; `false`: the route holds an\nacceptance but it could not seed (its saved centreline does not read back — re-accept\nit), so the solve started cold; `null`: the route holds no acceptance."
```

**0.73.0**

```json
"With a saved route: whether the chain followed the installation the user accepted\n(`route.accept`). `true`: the first pose was seeded from it; `false`: the route holds an\nacceptance but it could not seed (its saved centreline does not read back — re-accept\nit), so the solve started cold. Omitted when there is no accepted installation."
```

#### Value pair 9: ` /$defs/RouteTurn/properties/folds `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Present, and `true`, when `radius_mm` is less than half the cable's outside diameter (the\ncall's `od` or the saved route's own): the cable cannot bend that tight without folding its\ninner side on itself (#32658).",
  "type": "boolean"
}
```

#### Value pair 10: ` /$defs/RouteWallSample/oneOf `

**0.61.0**

```json
[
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
    "description": "The cable leans on the wall: the touch, in world mm at that pose — the cable's\ncentreline where it rests, a cable radius off the wall's own surface — and the cable's\nbend radius there (mm) — a rounded wall props it open, the cable keeping at least the\nwall's own radius plus the cable's. `null` where the cable is straight at the touch (no\nbend to read).",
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
      "result": {
        "const": "contact",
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
      "at"
    ],
    "type": "object"
  },
  {
    "description": "The wall cannot be held as asked: the reason. The pose has no solved shape, and is\nnever passed off as clear.",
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
```

**0.73.0**

```json
[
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
    "description": "The cable leans on the wall: the stretch it rests on, in world mm at that pose — from\nwhere the cable first takes the wall to where it leaves it, the cable's centreline, a\ncable radius off the wall's own surface. A touch is a stretch whose ends meet.\n`bend_mm` gives the tightest bend radius along the stretch, including its ends.\nOmitted when the cable is straight there.",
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
    "description": "The wall cannot be held as asked: the reason. The pose has no solved shape, and is\nnever passed off as clear.",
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
```

#### Value pair 12: ` /properties/ribbon `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/RouteRibbon"
    },
    {
      "type": "null"
    }
  ],
  "description": "With a saved route whose `section` is a ribbon: how the flat cable lies along the route\nas laid along its anchors at every pose the motion reached: each rounded corner's bend\n(edgewise or over its face) and the twist between the anchors that hold its face."
}
```

#### Value pair 13: ` /properties/routed_mm `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The cable's length along the path the route lays at every sample, in mm, bends included:\nwith lengths, the shape solved at the pose (`null` where it did not solve); with corners\nmarked `round`, the centreline with them rounded (`null` where the arcs do not fit); with\nneither, the polyline, which is then the route's own path.",
  "items": {
    "format": "double",
    "type": [
      "number",
      "null"
    ]
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
