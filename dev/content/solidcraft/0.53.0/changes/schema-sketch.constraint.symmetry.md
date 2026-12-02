{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.constraint.symmetry — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-sketch.constraint.symmetry.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/sketch.constraint.symmetry.md)

[Current command](../commands/sketch.constraint.symmetry.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/SymmetryMode ` | See value pair 1 | See value pair 1 |
| ` /properties/a/description ` | ` "The first point or curve (lines mirror their ends, circles and arcs their centres). It\nstays; the second moves onto its mirror image." ` | ` "The first point or curve (circles and arcs mirror their centres). It stays; the second\nmoves onto its mirror image." ` |
| ` /properties/mode ` | **Not present** | `` {"$ref": "#/$defs/SymmetryMode", "default": "endpoints", "description": "Defaults to `endpoints`. Use `lines` with two lines and a symmetry line or sketch axis."} `` |

#### Value pair 1: ` /$defs/SymmetryMode `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "The geometry to mirror when the operands are lines.",
  "oneOf": [
    {
      "const": "endpoints",
      "description": "Mirror both endpoint pairs.",
      "type": "string"
    },
    {
      "const": "lines",
      "description": "Mirror the lines while leaving the endpoints free to slide along them.",
      "type": "string"
    }
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/constraints/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/constraints/description `

**0.52.0**

```json
"The constraints added: one Symmetric for two points, two for two lines, a Symmetric and an\nEqual for two circles or arcs; about a point, one Midpoint constraint for each pair, on\na new construction line (reported in `created`)."
```

**0.53.0**

```json
"The constraints added: one Symmetric for two points, two for two lines in endpoints mode,\none SymmetricLines in lines mode, or a Symmetric and an Equal for two circles or arcs.\nAbout a point, one Midpoint constraint for each pair, on\na new construction line (reported in `created`)."
```

Native metadata comparison only; runtime compatibility is not verified.
