{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "surface.extend — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-surface.extend.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/surface.extend.md)

[Current command](../commands/surface.extend.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/AngleExpr ` | See value pair 1 | See value pair 1 |
| ` /properties/angle ` | See value pair 2 | See value pair 2 |
| ` /properties/mode/description ` | See value pair 3 | See value pair 3 |
| ` /properties/mode/enum ` | ` ["natural", "tangent", "curvature"] ` | ` ["natural", "tangent", "curvature", "law"] ` |

#### Value pair 1: ` /$defs/AngleExpr `

**0.50.0**

Not present.

**0.52.0**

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
  "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
}
```

#### Value pair 2: ` /properties/angle `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/AngleExpr"
    },
    {
      "type": "null"
    }
  ],
  "description": "Law mode only: the strip's angle to the surface at the edge, strictly between -90 and 90\ndeg; 0 is tangent to the surface, positive turns toward the side the face's normal points\nto. Default: 0 deg."
}
```

#### Value pair 3: ` /properties/mode/description `

**0.50.0**

```json
"How the surface continues: natural, the surface itself continued; tangent, tangent to it across the edge (G1); curvature, keeping its curvature across the edge too (G2). Default: natural."
```

**0.52.0**

```json
"How the surface continues: natural, the surface itself continued; tangent, tangent to it across the edge (G1); curvature, keeping its curvature across the edge too (G2); law, a ruled strip built from the picked edges themselves (one chain; trimmed edges too) leaving them at `angle` to the surface. Default: natural."
```

Native metadata comparison only; runtime compatibility is not verified.
