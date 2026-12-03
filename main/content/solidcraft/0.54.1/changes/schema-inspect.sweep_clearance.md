{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "inspect.sweep_clearance — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-inspect.sweep_clearance.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/inspect.sweep_clearance.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "Direction3": {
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
        "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
      },
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      },
      "IgnoreList": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "items": {
                    "type": "string"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                }
              ]
            },
            "maxItems": 10000,
            "type": "array"
          }
        ],
        "description": "Names, and [a, b] pairs of names."
      },
      "StringList": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 10000,
            "type": "array"
          }
        ],
        "description": "A name, or a list of names."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Slide an occurrence along a direction, or drive one of its joints, in steps, and report at\neach step which bodies it overlaps or comes closer to than `clearance`. The design is not\nchanged: every position is tried on a copy. Give `direction` or `joint`, not both.",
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
        "description": "What the occurrence is checked against: bodies, or occurrences (each means the bodies\nunder it), by name. Default: every other body."
      },
      "clearance": {
        "default": null,
        "description": "A pair counts as in contact when it overlaps or is closer than this, in mm: 0 to\n1 000 000 (default 0: overlaps only).",
        "exclusiveMaximum": 1000000000.0,
        "maximum": 1000000.0,
        "minimum": 0,
        "type": [
          "number",
          "null"
        ]
      },
      "contact_tolerance": {
        "default": null,
        "description": "Refine the position of each pair's first contact by bisection between the last position\nthat was clear and the first that was not, until the interval is no longer than this, in mm\n(or degrees for a joint that turns).",
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": 0,
        "maximum": 1000000.0,
        "type": [
          "number",
          "null"
        ]
      },
      "direction": {
        "anyOf": [
          {
            "$ref": "#/$defs/Direction3"
          },
          {
            "type": "null"
          }
        ],
        "description": "The direction of a pure translation, `[x, y, z]`: `from`, `to` and `step` are then\ndistances along it, in mm, from where the occurrence is."
      },
      "from": {
        "description": "Where the sweep starts (a distance along `direction`, or a joint value).",
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "ignore_after_contact": {
        "anyOf": [
          {
            "$ref": "#/$defs/IgnoreList"
          },
          {
            "type": "null"
          }
        ],
        "description": "Bodies, occurrences or `[a, b]` pairs of them that are not reported after their first\ncontact: such a pair is not tried again once it touched."
      },
      "joint": {
        "anyOf": [
          {
            "$ref": "#/$defs/IdOrName"
          },
          {
            "type": "null"
          }
        ],
        "description": "The joint to drive instead: its id or name. `from`, `to` and `step` are then values of\nits first coordinate, as `joint.drive` takes them (degrees for an angle, mm for a distance)."
      },
      "occurrence": {
        "$ref": "#/$defs/IdOrName",
        "description": "The occurrence that moves: its id or name."
      },
      "step": {
        "description": "The distance between two tried positions, above 0; the last is `to`, even when it is not\na whole number of steps away. At most 1000 positions.",
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": 0,
        "type": "number"
      },
      "to": {
        "description": "Where the sweep ends.",
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      }
    },
    "required": [
      "occurrence",
      "from",
      "to",
      "step"
    ],
    "title": "SweepClearanceParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "SweepPair": {
        "description": "One pair over the sweep.",
        "properties": {
          "a": {
            "description": "The body of the moving occurrence.",
            "type": "string"
          },
          "at": {
            "description": "The first position, along the sweep, where `min_clearance` is reached.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "b": {
            "description": "The other body.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "first_contact": {
            "description": "Where they first touch: the first tried position in contact, refined by bisection with\n`contact_tolerance` (the middle of the last interval); `null` when they never touch.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "min_clearance": {
            "description": "The least distance between them over the positions tried, in mm (0 when they overlap or\ntouch); `null` when no position could be measured.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "overlap_intervals": {
            "description": "The runs of consecutive tried positions where they overlap or are closer than `clearance`:\n`[first, last]` in sweep order.",
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "type": "array"
          },
          "unchecked_steps": {
            "description": "How many positions could not be measured for this pair.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "a",
          "b",
          "min_clearance",
          "at",
          "overlap_intervals",
          "first_contact",
          "unchecked_steps"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `inspect.sweep_clearance` returns.",
    "properties": {
      "elapsed_ms": {
        "description": "How long it took (ms).",
        "format": "double",
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "measurements": {
        "description": "How many pair measurements were made in all (a pair at a position, bisection included).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "pairs": {
        "description": "The pairs tested (a body of the moving occurrence and another body), the nearest first.",
        "items": {
          "$ref": "#/$defs/SweepPair"
        },
        "type": "array"
      },
      "pairs_culled": {
        "description": "How many pairs were left out because their swept boxes stay apart by more than the\nclearance.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "pairs_tested": {
        "description": "How many pairs were tested: those whose swept boxes meet.",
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
      "refinement_truncated": {
        "description": "Present, true, when the measurements ran out before every `first_contact` was refined to\n`contact_tolerance`.",
        "type": "boolean"
      },
      "steps": {
        "description": "How many positions the sweep tried.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "pairs",
      "steps",
      "pairs_tested",
      "pairs_culled",
      "measurements",
      "elapsed_ms"
    ],
    "title": "SweepClearance",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
