{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "route.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-route.check.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.check.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/RouteGuideParam ` | See value pair 1 | See value pair 1 |
| ` /not ` | **Not present** | ` {"properties": {"guide": {"type": "object"}, "wall": {"type": "object"}}, "required": ["wall", "guide"]} ` |
| ` /properties/cut_length/description ` | ` "The length the cable is cut to, in mm (above 0). With it, the spare length at every pose\nis reported, and the deepest slack loop a span forms with it." ` | `` "The length the cable is cut to, in mm (above 0). Reports spare length and the deepest\nslack loop relative to the anchor polyline. Does not set the solver's `lengths`." `` |
| ` /properties/guide ` | See value pair 4 | See value pair 4 |
| ` /properties/od/description ` | ` "The cable's outside diameter, in mm (above 0). The wall holds the cable's centreline\nhalf this distance from its surface. Defaults to the saved route's diameter." ` | `` "The cable's outside diameter, in mm (above 0). A `wall` or `guide` holds the cable's\ncentreline half this distance from its surface. Defaults to the saved route's diameter." `` |

#### Value pair 1: ` /$defs/RouteGuideParam `

**0.73.0**

Not present.

**0.74.0**

```json
{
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
}
```

#### Value pair 4: ` /properties/guide `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/RouteGuideParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "A support with a rounded right-angle corner, infinite along the edge. It moves with\n`occurrence` for this check only: it changes neither the saved route nor its Cable body.\nThe bends, self-contact and `solved_against` read the shape solved against the guide;\n`shape.wall` reports contact or failure. Needs `lengths` and an `od`. Not with `wall`."
}
```

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/RouteShape/properties/wall/description ` | `` "With a `wall`: what the cable did at every pose the motion reached." `` | `` "With a `wall` or `guide`: what the cable did at every pose the motion reached." `` |
| ` /$defs/RouteShapeSample/oneOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/RouteWallSample/description ` | `` "One pose's wall, when `route.check` was given one." `` | `` "One pose's support, when `route.check` was given a `wall` or `guide`." `` |
| ` /$defs/RouteWallSample/oneOf ` | See value pair 4 | See value pair 4 |
| ` /properties/excess_mm/description ` | `` "With `cut_length`: the spare length at every sample, in mm (negative: the cable cannot\nreach that far)." `` | `` "With `cut_length`: the cut minus the anchor polyline length in mm. A positive value\ndoes not mean the cable can reach around a guide: see `shape.samples`." `` |
| ` /properties/shape/description ` | See value pair 6 | See value pair 6 |

#### Value pair 2: ` /$defs/RouteShapeSample/oneOf `

**0.73.0**

```json
[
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
```

**0.74.0**

```json
[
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
```

#### Value pair 4: ` /$defs/RouteWallSample/oneOf `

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

**0.74.0**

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
```

#### Value pair 6: ` /properties/shape/description `

**0.73.0**

```json
"With lengths (the call's or the saved route's): the shape the cable takes at every pose\n— the curve of least bending through the anchors that holds the lengths — and its bends.\nWith a `wall`: the shape leans on it, and `shape.wall` says what the cable did."
```

**0.74.0**

```json
"With lengths (the call's or the saved route's): the shape the cable takes at every pose\n— the curve of least bending through the anchors that holds the lengths — and its bends.\nWith a `wall` or `guide`, `shape.wall` says what the cable did."
```

Native metadata comparison only; runtime compatibility is not verified.
