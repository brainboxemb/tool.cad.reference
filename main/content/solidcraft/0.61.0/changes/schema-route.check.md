{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "route.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-route.check.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.check.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/RouteAnchorParam/properties/direction ` | See value pair 1 | See value pair 1 |
| ` /$defs/RouteAnchorParam/properties/slides ` | See value pair 2 | See value pair 2 |
| ` /$defs/RouteWallParam ` | See value pair 3 | See value pair 3 |
| ` /properties/lengths ` | See value pair 4 | See value pair 4 |
| ` /properties/od/description ` | See value pair 5 | See value pair 5 |
| ` /properties/route/description ` | `` "A saved route to check, by id or name. Give this, or `anchors` — not both, and not\nneither. With `against`, the route's own outside diameter stands in when `od` is left out." `` | `` "A saved route to check, by id or name. Give this, or `anchors` — not both, and not\nneither. With `against` or `solved_against`, the route's own outside diameter stands in\nwhen `od` is left out." `` |
| ` /properties/solved_against ` | See value pair 7 | See value pair 7 |
| ` /properties/wall ` | See value pair 8 | See value pair 8 |

#### Value pair 1: ` /$defs/RouteAnchorParam/properties/direction `

**0.57.0**

Not present.

**0.61.0**

```json
{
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
}
```

#### Value pair 2: ` /$defs/RouteAnchorParam/properties/slides `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "default": false,
  "description": "Whether the cable slides through this anchor (a ring or guide) instead of being tied\nthere, so length can move between the spans on either side. Only a corner between two\nspans can slide. Read only for a route with `lengths`. Default: tied.",
  "type": "boolean"
}
```

#### Value pair 3: ` /$defs/RouteWallParam `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "additionalProperties": false,
  "description": "A planar wall the cable leans on, anchored to a part.",
  "properties": {
    "normal": {
      "default": null,
      "description": "The plane's normal, `[x, y, z]` of any length above 0, naming the cable's own side of\nthe wall. Read where `point` is.",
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
      "description": "A rounded wall: the cylinder of this radius (mm, above 0) about the axis `normal`\nthrough `point`, the cable outside it — the cylinder runs its whole axis, so keep the\ncable near the corner's plane. Without it the wall is a plane. A rounded wall props the\ncable's bend open where it touches: the cable's centreline keeps at least the wall's\nradius there, plus the cable's own.",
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
```

#### Value pair 4: ` /properties/lengths `

**0.57.0**

Not present.

**0.61.0**

```json
{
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
}
```

#### Value pair 5: ` /properties/od/description `

**0.57.0**

```json
"The cable's outside diameter, in mm (above 0). An explicit `od` requires `against`.\nThe tube around the route is checked against these parts. The parts the route's anchors sit on usually\nstay out of that list: the cable passes through their glands."
```

**0.61.0**

```json
"The cable's outside diameter, in mm (above 0). An explicit `od` requires `against` or\n`solved_against`.\nThe tube around the route is checked against these parts. The parts the route's anchors sit on usually\nstay out of that list: the cable passes through their glands."
```

#### Value pair 7: ` /properties/solved_against `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "Check the solved cable's body for overlap against these parts and their descendants, at\neach pose the motion reaches: the same shape `shape` reports, swept into a solid. Needs\nthe route's `lengths` and an `od`, and cannot be given with `against` (call twice to\ncompare the sketch clearance with the solved cable's overlap). Poses the motion never\nreached, shapes that did not solve and bodies that did not build are reported as not\nchecked, never as clear. Leave `solved_against` out to skip the check.",
  "items": {
    "$ref": "#/$defs/PartRef"
  },
  "type": "array"
}
```

#### Value pair 8: ` /properties/wall `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/RouteWallParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "A wall the cable leans on: a plane through `point` with `normal` (any length above 0),\nor with `radius` a rounded one — a cylinder of that radius about the axis `normal`\nthrough `point`, the cable outside it. Both are read where the part `occurrence` places\nthem and turn with it; the cable's own side of a plane is the one `normal` names. The\nsolve at each pose the motion reaches finds the cable's equilibrium leaning on the wall:\none touch, pushed and never pulled. Where the cable would take the wall along a stretch\n(a contact interval), the pose says so and is never passed off as clear. A rounded wall\nprops the cable's bend open where it touches: the cable's centreline keeps at least the\nwall's radius there, plus the cable's own. Needs the route's `lengths` and an `od`; the\nbends, the self-contact and `solved_against` all read the leaned shape."
}
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/RouteBend ` | See value pair 1 | See value pair 1 |
| ` /$defs/RouteJointValues ` | See value pair 2 | See value pair 2 |
| ` /$defs/RouteOverlap ` | See value pair 3 | See value pair 3 |
| ` /$defs/RouteSelfContact ` | See value pair 4 | See value pair 4 |
| ` /$defs/RouteShape ` | See value pair 5 | See value pair 5 |
| ` /$defs/RouteShapeSample ` | See value pair 6 | See value pair 6 |
| ` /$defs/RouteSolvedInterference ` | See value pair 7 | See value pair 7 |
| ` /$defs/RouteSolvedSample ` | See value pair 8 | See value pair 8 |
| ` /$defs/RouteSolvedVerdict ` | See value pair 9 | See value pair 9 |
| ` /$defs/RouteWallSample ` | See value pair 10 | See value pair 10 |
| ` /properties/shape ` | See value pair 11 | See value pair 11 |
| ` /properties/solved_interference ` | See value pair 12 | See value pair 12 |

#### Value pair 1: ` /$defs/RouteBend `

**0.57.0**

Not present.

**0.61.0**

```json
{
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
}
```

#### Value pair 2: ` /$defs/RouteJointValues `

**0.57.0**

Not present.

**0.61.0**

```json
{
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
}
```

#### Value pair 3: ` /$defs/RouteOverlap `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "What the solved cable's body and a part's body come to at one pose. `no_overlap` is the\nbodies' interiors certified apart (pure contact counts: it says nothing about a positive\ngap); `overlap` is a shared volume above the app's noise floor, as `inspect.interference`\ntakes it; `uncertain` is a pair the kernel could not decide, or a shared volume under that\nnoise floor — real, but too small to count, and not a certified separation; `unchecked` is\na pair the check did not reach (a body that did not build, or its work or time budget ran\nout).",
  "enum": [
    "overlap",
    "no_overlap",
    "uncertain",
    "unchecked"
  ],
  "type": "string"
}
```

#### Value pair 4: ` /$defs/RouteSelfContact `

**0.57.0**

Not present.

**0.61.0**

```json
{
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
}
```

#### Value pair 5: ` /$defs/RouteShape `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "The shape a cable of set lengths takes along the motion: the curve of least bending through\nthe anchors, holding each tied span's length (across a sliding anchor, only the sum), and\nleaving an anchor along its direction where it has one. Each pose is solved from the one\nbefore, so a loop stays on its side.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "followed_accepted": {
      "description": "With a saved route: whether the chain followed the installation the user accepted\n(`route.accept`). `true`: the first pose was seeded from it; `false`: the route holds an\nacceptance but it could not seed (its saved centreline does not read back — re-accept\nit), so the solve started cold; `null`: the route holds no acceptance.",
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
      "description": "With a `wall`: what the cable did at every pose the motion reached.",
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
}
```

#### Value pair 6: ` /$defs/RouteShapeSample `

**0.57.0**

Not present.

**0.61.0**

```json
{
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
      "description": "A span (or a run of spans joined by sliding anchors, `first` to `last`) is shorter than\nits anchors are apart: the cable cannot reach, by `deficit_mm`.",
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
}
```

#### Value pair 7: ` /$defs/RouteSolvedInterference `

**0.57.0**

Not present.

**0.61.0**

```json
{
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
}
```

#### Value pair 8: ` /$defs/RouteSolvedSample `

**0.57.0**

Not present.

**0.61.0**

```json
{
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
}
```

#### Value pair 9: ` /$defs/RouteSolvedVerdict `

**0.57.0**

Not present.

**0.61.0**

```json
{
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
}
```

#### Value pair 10: ` /$defs/RouteWallSample `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "One pose's wall, when `route.check` was given one.",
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
}
```

#### Value pair 11: ` /properties/shape `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/RouteShape"
    },
    {
      "type": "null"
    }
  ],
  "description": "With lengths (the call's or the saved route's): the shape the cable takes at every pose\n— the curve of least bending through the anchors that holds the lengths — and its bends.\nWith a `wall`: the shape leans on it, and `shape.wall` says what the cable did."
}
```

#### Value pair 12: ` /properties/solved_interference `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/RouteSolvedInterference"
    },
    {
      "type": "null"
    }
  ],
  "description": "With `solved_against`: the solved cable's body against the parts listed, at every pose\nthe motion reached. Poses not reached, shapes not solved and bodies not built are\nreported as not checked, never as clear."
}
```

Native metadata comparison only; runtime compatibility is not verified.
