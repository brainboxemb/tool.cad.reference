{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "solid.fillet — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-solid.fillet.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.fillet.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /properties/between_faces/description ` | See value pair 1 | See value pair 1 |
| ` /properties/tangent_chain/description ` | `` "Round each picked edge's tangent chain with it. Defaults to true except with `between_faces`,\nwhich rounds exactly the shared edges." `` | `` "Round each picked edge's tangent chain with it. Defaults to true except with `between_faces`,\nwhich requires tangent propagation off." `` |

#### Value pair 1: ` /properties/between_faces/description `

**0.73.0**

```json
"Round only the edges shared by two adjacent faces on one solid. Saves the edges.\nOmit `faces`, `edges` and `edge_radii`. Tangent propagation must be off."
```

**0.74.0**

```json
"Round only the edges shared by two faces on one solid, saving those edges. If a\nsingle straight Chamfer separates two planar faces, replace its bevel with a\nconstant, exact round instead. This saves both faces and the bevel.\nOmit `faces`, `edges` and `edge_radii`. Tangent propagation must be off."
```

Native metadata comparison only; runtime compatibility is not verified.
