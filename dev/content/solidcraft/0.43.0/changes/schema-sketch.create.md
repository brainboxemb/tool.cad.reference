{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "sketch.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-sketch.create.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/sketch.create.md)

[Current command](../commands/sketch.create.md)

## Input: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /$defs/PointExpr3 ` | See value pair 1 | See value pair 1 |
| ` /$defs/SketchPlane/anyOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/SketchPlane/description ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/PointExpr3 `

**0.42.0**

Not present.

**0.43.0**

```json
{
  "anyOf": [
    {
      "items": {
        "$ref": "#/$defs/LengthExpr"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "$ref": "#/$defs/LengthExpr"
        },
        "y": {
          "$ref": "#/$defs/LengthExpr"
        },
        "z": {
          "$ref": "#/$defs/LengthExpr"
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
  "description": "A point: [x, y, z] or {\"x\", \"y\", \"z\"}, each a number in mm or a length expression."
}
```

#### Value pair 2: ` /$defs/SketchPlane/anyOf `

**0.42.0**

```json
[
  {
    "type": "string"
  },
  {
    "maximum": 18446744073709551615,
    "minimum": 0,
    "type": "integer"
  },
  {
    "properties": {
      "body": {
        "description": "Goes with `index`: give both or neither.",
        "minLength": 1,
        "type": "string"
      },
      "face": {
        "$ref": "#/$defs/Point3"
      },
      "fixed": {
        "type": "boolean"
      },
      "index": {
        "description": "Goes with `body`: give both or neither.",
        "minimum": 0,
        "type": "integer"
      },
      "path": {
        "items": {
          "minimum": 1,
          "type": "integer"
        },
        "maxItems": 64,
        "type": "array"
      }
    },
    "required": [
      "face"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "face"
      ]
    },
    "properties": {
      "origin": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "type": "null"
          }
        ]
      },
      "x_dir": {
        "$ref": "#/$defs/Point3"
      },
      "y_dir": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "x_dir",
      "y_dir"
    ],
    "type": "object"
  }
]
```

**0.43.0**

```json
[
  {
    "type": "string"
  },
  {
    "maximum": 18446744073709551615,
    "minimum": 0,
    "type": "integer"
  },
  {
    "properties": {
      "body": {
        "description": "Goes with `index`: give both or neither.",
        "minLength": 1,
        "type": "string"
      },
      "face": {
        "$ref": "#/$defs/Point3"
      },
      "fixed": {
        "type": "boolean"
      },
      "index": {
        "description": "Goes with `body`: give both or neither.",
        "minimum": 0,
        "type": "integer"
      },
      "path": {
        "items": {
          "minimum": 1,
          "type": "integer"
        },
        "maxItems": 64,
        "type": "array"
      }
    },
    "required": [
      "face"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "face"
      ]
    },
    "properties": {
      "origin": {
        "anyOf": [
          {
            "$ref": "#/$defs/PointExpr3"
          },
          {
            "type": "null"
          }
        ]
      },
      "x_dir": {
        "$ref": "#/$defs/Point3"
      },
      "y_dir": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "x_dir",
      "y_dir"
    ],
    "type": "object"
  }
]
```

#### Value pair 3: ` /$defs/SketchPlane/description `

**0.42.0**

```json
"A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, a picked planar face {\"face\": [x, y, z], \"body\"?, \"index\"?, \"path\"?, \"fixed\"?}, or an explicit plane {\"origin\"?, \"x_dir\", \"y_dir\"}: two directions [x, y, z] that aren't parallel and an origin in mm, numbers only (default: the origin)."
```

**0.43.0**

```json
"A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, a picked planar face {\"face\": [x, y, z], \"body\"?, \"index\"?, \"path\"?, \"fixed\"?}, or an explicit plane {\"origin\"?, \"x_dir\", \"y_dir\"}: two directions [x, y, z] that aren't parallel and an origin in mm, each coordinate a number or a length expression (default: the origin); an origin with parameters in it is kept, and the sketch follows them."
```

Native metadata comparison only; runtime compatibility is not verified.
