{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "component.capture_position — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-component.capture_position.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/component.capture_position.md)

[Current command](../commands/component.capture_position.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "AngleExpr": {
    "anyOf": [
      {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      {
        "maxLength": 4096,
        "minLength": 1,
        "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
        "type": "string"
      }
    ],
    "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
  },
  "CapturedJointParam": {
    "additionalProperties": false,
    "description": "One non-rigid joint snapshot in explicit [`CapturePositionParams::joints`] (used by `timeline.redefine`).",
    "properties": {
      "exprs": {
        "default": [],
        "description": "Optional expressions per DOF.",
        "items": {
          "type": [
            "string",
            "null"
          ]
        },
        "type": "array"
      },
      "joint": {
        "description": "The non-rigid joint, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "values": {
        "default": [],
        "description": "Captured DOF values (mm for translations, radians for angles).",
        "items": {
          "format": "double",
          "type": "number"
        },
        "type": "array"
      }
    },
    "required": [
      "joint"
    ],
    "type": "object"
  },
  "CapturedMoveParam": {
    "additionalProperties": false,
    "description": "One occurrence move in explicit [`CapturePositionParams::moves`] (used by `timeline.redefine`).",
    "properties": {
      "angle": {
        "anyOf": [
          {
            "$ref": "#/$defs/AngleExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Optional rotation angle (degrees if numeric, or angle expression like `\"30 deg\"`)."
      },
      "occurrence": {
        "description": "The occurrence, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "origin": {
        "description": "Optional rotation pivot [x, y, z] as length numbers or expressions.",
        "items": {
          "$ref": "#/$defs/LengthExpr"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": [
          "array",
          "null"
        ]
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
        "description": "Optional placement path from root to `occurrence` for nested `world` moves."
      },
      "rotate_axis": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "type": "null"
          }
        ],
        "description": "Optional rotation axis `[x, y, z]` (default `[0, 0, 1]`)."
      },
      "rotation": {
        "default": null,
        "description": "Optional column-major 4×4 pure rotation matrix (`col 3 == [0, 0, 0, 1]`).",
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 4,
          "minItems": 4,
          "type": "array"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": [
          "array",
          "null"
        ]
      },
      "space": {
        "anyOf": [
          {
            "$ref": "#/$defs/MoveSpace"
          },
          {
            "type": "null"
          }
        ],
        "description": "Frame for `translate` and `rotate_axis`: `local` (default) or `world`."
      },
      "translate": {
        "description": "Translation [x, y, z] as length numbers (design unit) or expressions.",
        "items": {
          "$ref": "#/$defs/LengthExpr"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": [
          "array",
          "null"
        ]
      }
    },
    "required": [
      "occurrence"
    ],
    "type": "object"
  },
  "LengthExpr": {
    "anyOf": [
      {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      {
        "maxLength": 4096,
        "minLength": 1,
        "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
        "type": "string"
      }
    ],
    "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
  },
  "MoveSpace": {
    "description": "Which frame `occurrence.move` reads its move in: `local` or `world`.",
    "enum": [
      "local",
      "world"
    ],
    "type": "string"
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

#### Value pair 2: ` /description `

**0.49.0**

```json
"Make every pending occurrence move the occurrence's placement, and save every moving joint's\ncurrent values for Revert Position. The exploded view is shown, never captured: it stays\nshown, and the design keeps its placements."
```

**0.50.0**

```json
"Make every pending occurrence move a timeline `CapturePosition` feature and save every moving\njoint's current values for Revert Position, or record explicit moves and joints (`timeline.redefine`).\nThe exploded view is shown, never captured: it stays shown, and the design keeps its placements."
```

#### Value pair 3: ` /properties `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "joints": {
    "description": "Explicit non-rigid joint snapshots to record instead of reading current joints.",
    "items": {
      "$ref": "#/$defs/CapturedJointParam"
    },
    "type": [
      "array",
      "null"
    ]
  },
  "moves": {
    "description": "Explicit occurrence moves to record instead of draining pending moves.",
    "items": {
      "$ref": "#/$defs/CapturedMoveParam"
    },
    "type": [
      "array",
      "null"
    ]
  },
  "name": {
    "default": null,
    "description": "Optional timeline feature name.",
    "type": [
      "string",
      "null"
    ]
  }
}
```

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/feature ` | **Not present** | ` {"description": "The timeline feature created, when at least one move or joint was captured.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
