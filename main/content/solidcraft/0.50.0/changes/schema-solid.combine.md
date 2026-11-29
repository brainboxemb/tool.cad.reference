{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "solid.combine — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-solid.combine.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/solid.combine.md)

[Current command](../commands/solid.combine.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/FaceRef ` | See value pair 1 | See value pair 1 |
| ` /$defs/LengthExpr ` | See value pair 2 | See value pair 2 |
| ` /$defs/OffsetEdges ` | **Not present** | ` {"description": "What a grown tool's convex edges become: sharp (the default) extends the grown faces until they meet; round rounds each convex edge with the offset as its radius.", "enum": ["sharp", "round"], "type": "string"} ` |
| ` /$defs/Point3 ` | See value pair 4 | See value pair 4 |
| ` /$defs/ToolFaces ` | **Not present** | ` {"description": "The tool faces that move, one entry on each: a point on the face or its name.", "items": {"$ref": "#/$defs/FaceRef"}, "maxItems": 1000, "minItems": 1, "type": "array"} ` |
| ` /properties/offset ` | See value pair 6 | See value pair 6 |
| ` /properties/offset_edges ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/OffsetEdges"}, {"type": "null"}], "description": "With `offset`: what the grown tool's convex edges become. Default: sharp."} `` |
| ` /properties/offset_faces ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/ToolFaces"}, {"type": "null"}], "description": "With `offset`: points on the tool faces that move; the other faces, and tools with none\nof them, cut as they are. Default: every face of every tool."} `` |
| ` /properties/offset_radius ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "With `offset_edges: round`: the radius of the rounds. Default: the offset's size."} `` |

#### Value pair 1: ` /$defs/FaceRef `

**0.49.0**

Not present.

**0.50.0**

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

#### Value pair 2: ` /$defs/LengthExpr `

**0.49.0**

Not present.

**0.50.0**

```json
{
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
}
```

#### Value pair 4: ` /$defs/Point3 `

**0.49.0**

Not present.

**0.50.0**

```json
{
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
```

#### Value pair 6: ` /properties/offset `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/LengthExpr"
    },
    {
      "type": "null"
    }
  ],
  "description": "A cut only: how far each tool is grown along its faces' outward normals before it cuts\n(negative: shrunk, for a press fit), so the cut leaves that clearance round it. The tool\nbodies themselves are not changed. Default: 0."
}
```

Native metadata comparison only; runtime compatibility is not verified.
