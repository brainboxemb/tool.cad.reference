{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "construct.plane.along_path — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-construct.plane.along_path.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/construct.plane.along_path.md)

[Current command](../commands/construct.plane.along_path.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs/PathPlaneOrientation ` | See value pair 1 | See value pair 1 |
| ` /properties/chain ` | See value pair 2 | See value pair 2 |
| ` /properties/orientation ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/PathPlaneOrientation `

**0.56.0**

Not present.

**0.57.0**

```json
{
  "description": "Which way a plane along a path stands.",
  "oneOf": [
    {
      "const": "across",
      "description": "Square to the path.",
      "type": "string"
    },
    {
      "const": "along",
      "description": "Holding the path's tangent, square to the path's own plane: against an upright wall\nbeside a body's edge, facing out of the material.",
      "type": "string"
    }
  ]
}
```

#### Value pair 2: ` /properties/chain `

**0.56.0**

Not present.

**0.57.0**

```json
{
  "description": "Whether an edge path brings the edges that continue it tangentially, so `t` runs along\nthe whole chain (the edges Fillet's Tangent chain takes). A sketch curve path ignores it.\nDefault: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 3: ` /properties/orientation `

**0.56.0**

Not present.

**0.57.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/PathPlaneOrientation"
    },
    {
      "type": "null"
    }
  ],
  "description": "Which way the plane stands: `across` the path, square to it (the default), or `along`\nit, holding the path's tangent (its x axis) and square to the path's own plane, facing out\nof the way the path turns. On a body's edge beside an upright wall (a face within 60° of\nthe plane's normal) it touches the wall and faces out of the material as the wall does, on\na hole's rim too. A straight path has no plane of its own, so `along` needs a curved path\nor a chain of edges."
}
```

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/component ` | **Not present** | `` {"description": "The component an extrude made with `operation: new_component`. Left out otherwise.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
