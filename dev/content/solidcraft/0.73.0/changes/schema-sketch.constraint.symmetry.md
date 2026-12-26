{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.constraint.symmetry — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.constraint.symmetry.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.constraint.symmetry.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/mode/description ` | `` "Defaults to `endpoints`. Use `lines` with two lines and a symmetry line or sketch axis." `` | `` "Use `lines` with two lines and a symmetry line or sketch axis. Left out: `endpoints`,\nexcept that two lines whose ends cannot mirror (such as lines that keep different\nlengths) are tried as `lines` before the call is refused." `` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/constraints/description ` | See value pair 1 | See value pair 1 |
| ` /properties/note ` | **Not present** | ` {"description": "Says so when the mode was left out and the lines were mirrored because their ends could not.", "type": ["string", "null"]} ` |

#### Value pair 1: ` /properties/constraints/description `

**0.61.0**

```json
"The constraints added: one Symmetric for two points, two for two lines in endpoints mode,\none SymmetricLines in lines mode, or a Symmetric and an Equal for two circles or arcs.\nAbout a point, one Midpoint constraint for each pair, on\na new construction line (reported in `created`)."
```

**0.73.0**

```json
"The constraints added: one Symmetric for two points, two for two lines in endpoints mode,\none SymmetricLines in lines mode (and when the mode was left out and the ends could not\nmirror), or a Symmetric and an Equal for two circles or arcs.\nAbout a point, one Midpoint constraint for each pair, on\na new construction line (reported in `created`)."
```

Native metadata comparison only; runtime compatibility is not verified.
