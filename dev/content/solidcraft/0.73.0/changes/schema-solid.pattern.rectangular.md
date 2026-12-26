{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.pattern.rectangular — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-solid.pattern.rectangular.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.pattern.rectangular.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FaceRef ` | See value pair 1 | See value pair 1 |
| ` /$defs/FaceRefs ` | **Not present** | ` {"description": "The faces, 1 to 4096.", "items": {"$ref": "#/$defs/FaceRef"}, "maxItems": 4096, "minItems": 1, "type": "array"} ` |
| ` /$defs/PatternDistanceParam/enum ` | ` ["count_spacing", "count_extent", "spacing_extent", "count_list"] ` | ` ["count_spacing", "count_extent", "count_total", "spacing_extent", "count_list"] ` |
| ` /description ` | `` "Copy features, bodies or components in a row, or a grid with a second direction. Give one of\n`features`, `bodies` or `components`. One undo step." `` | `` "Copy features, bodies, components or picked faces in a row, or a grid with a second direction.\nGive one of `features`, `bodies`, `components` or `faces`. One undo step." `` |
| ` /properties/body ` | **Not present** | `` {"description": "The body `faces` are on. Default: the one body the points lie on.", "type": ["string", "null"]} `` |
| ` /properties/components/description ` | ` "The components to place more of, by id or name. The reply then lists the new occurrences." ` | `` "The components to place more of, by id or name, each from its first placement. The reply\nthen lists the new occurrences. Not with `occurrences`." `` |
| ` /properties/distance1/description ` | See value pair 7 | See value pair 7 |
| ` /properties/extent1/description ` | `` "The distance from the first copy to the last along the first direction, greater than\nzero, for `count_extent` and `spacing_extent`." `` | `` "The distance from the first copy to the last along the first direction, greater than\nzero, for `count_extent` and `spacing_extent`; occupied length for `count_total`." `` |
| ` /properties/faces ` | See value pair 9 | See value pair 9 |
| ` /properties/occurrences/description ` | See value pair 10 | See value pair 10 |

#### Value pair 1: ` /$defs/FaceRef `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/Point3"
    },
    {
      "properties": {
        "point": {
          "$ref": "#/$defs/Point3"
        }
      },
      "required": [
        "point"
      ],
      "type": "object"
    },
    {
      "maxLength": 512,
      "minLength": 1,
      "type": "string"
    }
  ],
  "description": "A face: a point in mm on it ([x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}), or its name as model.faces lists it (at most 512 bytes of UTF-8)."
}
```

#### Value pair 7: ` /properties/distance1/description `

**0.61.0**

```json
"What sets the first direction's copies: `count_spacing` (the default: `count1` and\n`spacing1`), `count_extent` (`count1` and `extent1`; the spacing is the extent divided by\none less than the count) or `spacing_extent` (`spacing1` and `extent1`; as many copies as\nfit, none past the extent's end) or `count_list` (`count1` and `spacing_list1`)."
```

**0.73.0**

```json
"What sets the first direction's copies: `count_spacing` (the default: `count1` and\n`spacing1`), `count_extent` (`count1` and `extent1`; the spacing is the extent divided by\none less than the count) or `spacing_extent` (`spacing1` and `extent1`; as many copies as\nfit, none past the extent's end), `count_list` (`count1` and `spacing_list1`), or\n`count_total` (`count1` and `extent1`, including seed width; body or feature seeds)."
```

#### Value pair 9: ` /properties/faces `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/FaceRefs"
    },
    {
      "type": "null"
    }
  ],
  "description": "The faces of a pocket, hole or boss of one body, by a point on each or their names: what\nthey close in is copied, and each copy cut from or joined to that body. Where the picked\nfaces alone do not close, the rest of the pocket or boss is taken too and the reply warns.\nNot with `features`, `bodies`, `components`, `occurrences` or `join`."
}
```

#### Value pair 10: ` /properties/occurrences/description `

**0.61.0**

```json
"Exact component placement paths from the root to place again. A new pattern whose paths are\neach the first, root-level placement of a different component is a pattern of those\ncomponents (a timeline feature), unless the active component is placed moved or turned.\nOtherwise they are all placed once, as free placements, and the reply warns."
```

**0.73.0**

```json
"Exact component placement paths from the root to place again. A new pattern whose paths are\neach a root-level placement (two of one component too), or all inside one subassembly's first\nplacement, none a copy a pattern places, is a pattern of those components (a timeline feature whose copies follow the placements picked),\nunless the active component is placed moved or turned. Otherwise they are all placed once,\nas free placements, and the reply warns. Not with `components`."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FeatureNotice/properties/contact/description ` | `` "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold)." `` | `` "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold)." `` |
| ` /$defs/PickedEdge ` | See value pair 2 | See value pair 2 |
| ` /anyOf ` | See value pair 3 | See value pair 3 |

#### Value pair 2: ` /$defs/PickedEdge `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
}
```

#### Value pair 3: ` /anyOf `

**0.61.0**

```json
[
  {
    "description": "With `features` or `bodies`.",
    "properties": {
      "bodies": {
        "description": "Every body after the feature.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "body_name_start": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "body_name_template": {
        "type": [
          "string",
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
        "description": "How long the feature took to evaluate, in milliseconds.",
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
      "removed_bodies": {
        "description": "Bodies that are gone.",
        "items": {
          "type": "string"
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
    "type": "object"
  },
  {
    "description": "/// With `components` or `occurrences`.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "occurrences": {
        "description": "The new occurrences' ids.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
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
      "warning": {
        "description": "Why the copies were placed once, as free placements, with no pattern feature.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "occurrences"
    ],
    "type": "object"
  }
]
```

**0.73.0**

```json
[
  {
    "description": "With `features` or `bodies`.",
    "properties": {
      "bodies": {
        "description": "Every body after the feature.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "body_name_start": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "body_name_template": {
        "type": [
          "string",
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
    "type": "object"
  },
  {
    "description": "/// With `components` or `occurrences`.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "occurrences": {
        "description": "The new occurrences' ids.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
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
      "warning": {
        "description": "Why the copies were placed once, as free placements, with no pattern feature.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "occurrences"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
