{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.holes — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.holes.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.holes.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/within ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "MeasureRegion": {
    "additionalProperties": false,
    "description": "The world-coordinate box used to filter measured bodies.",
    "properties": {
      "max": {
        "$ref": "#/$defs/Point3"
      },
      "min": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "min",
      "max"
    ],
    "type": "object"
  },
  "Point3": {
    "anyOf": [
      {
        "items": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      {
        "properties": {
          "x": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "y": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "z": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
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
    "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
  }
}
```

#### Value pair 2: ` /properties/within `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "$ref": "#/$defs/MeasureRegion",
  "description": "Only the holes whose entry point lies in this world-coordinate box (mm), its boundary\nincluded, as `inspect.measure`'s `within` writes it: `{min: [x, y, z], max: [x, y, z]}`.\n`groups` and `quantity` then count those holes only. Default: every hole."
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/Hole/properties/stages ` | See value pair 1 | See value pair 1 |
| ` /$defs/Hole/properties/thread/description ` | ` "The thread, when the feature that made the hole tapped it." ` | ` "The thread from a tapped hole or a modeled thread cut into its wall." ` |
| ` /$defs/HoleGroup/properties/stages ` | **Not present** | `` {"description": "The whole axial profile, as the first member's `stages`; absent when the fields above\ndescribe all of it.", "items": {"$ref": "#/$defs/HoleStage"}, "type": "array"} `` |
| ` /$defs/HoleStage ` | See value pair 4 | See value pair 4 |
| ` /$defs/HoleThread/description ` | ` "A tapped hole's thread, as its feature records it." ` | `` "A tapped hole's thread: its designation, class and whether it is modelled as its feature\nrecords them, its hand as the thread turns in the model (see `hand`)." `` |
| ` /$defs/HoleThread/properties/designation/description ` | `` "The designation as written (`M6`, `1/4-20 UNC`); one given as a text parameter or\nexpression, the size it comes to now." `` | `` "The designation as written (`M6`, `1/4-20 UNC`); one given as a text parameter or\nexpression, the size it comes to now. A body mirror's copy keeps it as written, `-LH`\nincluded, though its `hand` is the other one." `` |
| ` /$defs/HoleThread/properties/hand/description ` | See value pair 7 | See value pair 7 |
| ` /properties/outside_within ` | **Not present** | `` {"description": "With `within`: how many holes lie outside the box, so are not in `holes`. Absent without it.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |

#### Value pair 1: ` /$defs/Hole/properties/stages `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The whole axial profile, from the entry on: listed only when `diameter`, `counterbore`\nand `countersink` don't describe all of it (a further step, a chamfer at the far end).",
  "items": {
    "$ref": "#/$defs/HoleStage"
  },
  "type": "array"
}
```

#### Value pair 4: ` /$defs/HoleStage `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "One stage of a hole's axial profile.",
  "properties": {
    "angle_deg": {
      "description": "A cone's included angle, in degrees.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "diameter": {
      "description": "Its diameter at `from`, in mm.",
      "format": "double",
      "type": "number"
    },
    "end_diameter": {
      "description": "A cone's diameter at `to`, in mm.",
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
      "description": "The depth from the entry where it starts, in mm.",
      "format": "double",
      "type": "number"
    },
    "kind": {
      "description": "`cylinder` or `cone`.",
      "type": "string"
    },
    "to": {
      "description": "The depth from the entry where it ends, in mm.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "kind",
    "from",
    "to",
    "diameter"
  ],
  "type": "object"
}
```

#### Value pair 7: ` /$defs/HoleThread/properties/hand/description `

**0.61.0**

```json
"`right`, `left` or `both`; `left` for a designation that ends in `LH`."
```

**0.73.0**

```json
"`right`, `left` or `both`: the hand the thread turns in the model. `left` for a designation\nthat ends in `LH`, except on a body mirror's copy, which turns the other way (the copy of\nan `M6-LH` hole is right-hand, as `model.threads` records it)."
```

Native metadata comparison only; runtime compatibility is not verified.
