{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "occurrence.move — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-occurrence.move.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/occurrence.move.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/StringList ` | **Not present** | ` {"anyOf": [{"type": "string"}, {"items": {"type": "string"}, "maxItems": 10000, "type": "array"}], "description": "A name, or a list of names."} ` |
| ` /$defs/UntilContact ` | See value pair 2 | See value pair 2 |
| ` /allOf ` | See value pair 3 | See value pair 3 |
| ` /dependentRequired ` | **Not present** | ` {"until_contact": ["translate"]} ` |
| ` /properties/keep_joints/description ` | See value pair 5 | See value pair 5 |
| ` /properties/until_contact ` | See value pair 6 | See value pair 6 |

#### Value pair 2: ` /$defs/UntilContact `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "`occurrence.move`'s `until_contact`: what the occurrence stops at.",
  "properties": {
    "against": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies or occurrences (ids or names) it may meet. Default: every other solid body."
    },
    "clearance": {
      "description": "Stop this far short of touching, in mm. Default: 0.",
      "format": "double",
      "maximum": 1000000.0,
      "minimum": 0.0,
      "type": [
        "number",
        "null"
      ]
    },
    "tolerance": {
      "description": "How close to the stop the move ends, in mm: it ends on the clear side, at most this far\nfrom it. Above 0, at most 1. Default: 0.01.",
      "exclusiveMinimum": 0,
      "maximum": 1,
      "type": [
        "number",
        "null"
      ]
    }
  },
  "type": "object"
}
```

#### Value pair 3: ` /allOf `

**0.61.0**

```json
[
  {
    "not": {
      "required": [
        "matrix",
        "translate"
      ]
    }
  },
  {
    "not": {
      "required": [
        "matrix",
        "axis"
      ]
    }
  },
  {
    "not": {
      "required": [
        "matrix",
        "angle"
      ]
    }
  },
  {
    "not": {
      "required": [
        "matrix",
        "origin"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to",
        "translate"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to",
        "axis"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to",
        "angle"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to",
        "origin"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to",
        "matrix"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to",
        "base_transform"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to_matrix",
        "translate"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to_matrix",
        "axis"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to_matrix",
        "angle"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to_matrix",
        "origin"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to_matrix",
        "matrix"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to_matrix",
        "base_transform"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to",
        "to_matrix"
      ]
    }
  }
]
```

**0.73.0**

```json
[
  {
    "not": {
      "required": [
        "matrix",
        "translate"
      ]
    }
  },
  {
    "not": {
      "required": [
        "matrix",
        "axis"
      ]
    }
  },
  {
    "not": {
      "required": [
        "matrix",
        "angle"
      ]
    }
  },
  {
    "not": {
      "required": [
        "matrix",
        "origin"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to",
        "translate"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to",
        "axis"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to",
        "angle"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to",
        "origin"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to",
        "matrix"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to",
        "base_transform"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to_matrix",
        "translate"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to_matrix",
        "axis"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to_matrix",
        "angle"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to_matrix",
        "origin"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to_matrix",
        "matrix"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to_matrix",
        "base_transform"
      ]
    }
  },
  {
    "not": {
      "required": [
        "to",
        "to_matrix"
      ]
    }
  },
  {
    "not": {
      "required": [
        "until_contact",
        "axis"
      ]
    }
  },
  {
    "not": {
      "required": [
        "until_contact",
        "angle"
      ]
    }
  },
  {
    "not": {
      "required": [
        "until_contact",
        "origin"
      ]
    }
  },
  {
    "not": {
      "required": [
        "until_contact",
        "matrix"
      ]
    }
  },
  {
    "not": {
      "required": [
        "until_contact",
        "to"
      ]
    }
  },
  {
    "not": {
      "required": [
        "until_contact",
        "to_matrix"
      ]
    }
  },
  {
    "not": {
      "required": [
        "until_contact",
        "base_transform"
      ]
    }
  },
  {
    "not": {
      "required": [
        "until_contact",
        "keep_joints"
      ]
    }
  }
]
```

#### Value pair 5: ` /properties/keep_joints/description `

**0.61.0**

```json
"`true` keeps the joints that hold the occurrence (#24112): its rigid joints are changed in\nplace (same names, same partners) to hold it where the move puts it, as `joint.edit`'s\n`translate_world` would. A move by translation only; a joint that is not a plain rigid one\ntoward the fixed parts refuses the move (what the part carries follows it). One undo step.\nDefault: `false` (the joints put it back, `reverted`)."
```

**0.73.0**

```json
"`true` keeps the joints that hold the occurrence (#24112): its rigid joints are changed in\nplace (same names, same partners) to hold it where the move puts it, as `joint.edit`'s\n`translate_world` would. A move by translation only; a joint that is not a plain rigid one\ntoward the fixed parts refuses the move (what the part carries follows it). An offset that\nfollows an expression keeps it, with the shift added to it. One undo step.\nDefault: `false` (the joints put it back, `reverted`)."
```

#### Value pair 6: ` /properties/until_contact `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/UntilContact"
    },
    {
      "type": "null"
    }
  ],
  "description": "Stop at contact (#32341): `translate` gives the direction and the longest travel, and the\noccurrence moves along it only as far as it can before one of its bodies comes within\n`clearance` of another body, found on each moving body's exact swept volume, so nothing is\npassed through. A body it touches, or is within `clearance` of, where it starts stops it\nonly where the move brings them closer, so it can slide along that body or away from it; a\nbody it overlaps where it starts does not stop it, so a plug partly in its socket can be\npushed home. Expressions\nin `translate` are not kept. A translation only, captured: not with `axis`, `angle`,\n`origin`, `matrix`, `to`, `to_matrix`, `base_transform`, `keep_joints` or\n`capture: false`. The reply's `until_contact` says how far it moved and what stopped it."
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/angle_note ` | **Not present** | `` {"description": "When `angle` or `to.angle` was a plain number: that it was read as radians, the turn in\ndegrees, and how to give degrees instead.", "type": ["string", "null"]} `` |
| ` /properties/until_contact ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/UntilContactResult"}, {"type": "null"}], "description": "With `until_contact`: how far the occurrence moved and what stopped it."} `` |

#### Value pair 1: ` /$defs `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "BodyPair": {
    "description": "Two bodies, by world name.",
    "properties": {
      "a": {
        "type": "string"
      },
      "b": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "a",
      "b"
    ],
    "type": "object"
  },
  "UntilContactResult": {
    "description": "What `occurrence.move` with `until_contact` did.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "overlapping_at_start": {
        "description": "Pairs overlapping where it started: they did not stop it.",
        "items": {
          "$ref": "#/$defs/BodyPair"
        },
        "type": "array"
      },
      "requested_mm": {
        "description": "The length of `translate`: the longest it could have moved, in mm.",
        "format": "double",
        "type": "number"
      },
      "stopped_by": {
        "anyOf": [
          {
            "$ref": "#/$defs/BodyPair"
          },
          {
            "type": "null"
          }
        ],
        "description": "The pair it stopped at: a body of the occurrence (`a`) and the body it met (`b`). `null`\nwhen it met nothing and moved the whole of `translate`."
      },
      "touching_at_start": {
        "description": "Pairs touching, or within `clearance`, where it started: they stopped it only where the\nmove brought them closer.",
        "items": {
          "$ref": "#/$defs/BodyPair"
        },
        "type": "array"
      },
      "travel_mm": {
        "description": "How far it moved along `translate`, in mm: 0 when joints put it back (`reverted`).",
        "format": "double",
        "type": "number"
      },
      "unchecked": {
        "description": "Pairs whose distance could not be measured (a mesh or open body): they did not stop it.",
        "items": {
          "$ref": "#/$defs/BodyPair"
        },
        "type": "array"
      }
    },
    "required": [
      "travel_mm",
      "requested_mm",
      "stopped_by",
      "touching_at_start",
      "overlapping_at_start",
      "unchecked"
    ],
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
