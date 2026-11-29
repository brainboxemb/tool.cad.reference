{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "model.faces — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-model.faces.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/model.faces.md)

[Current command](../commands/model.faces.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/ModelFace/properties/sheet_face/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/ModelFace/properties/sheet_face/description `

**0.43.0**

```json
"For a folded sheet's face: `sheet:<body>:<panel>:<side>`, where the panel is `base` or a\nflange's tag `F<feature>.<k>` and the side is `top`, `bottom`, `rim.<edge>`, `bend.inner`\nor `bend.outer`. It is taken wherever a face name is, and holds while sizes change and\nflanges come and go."
```

**0.45.0**

```json
"For a flat-model sheet's face: `sheet:<body>:<panel>:<side>`, the side `top`, `bottom`,\n`rim.<edge>`, `bend.inner` or `bend.outer`. It is taken wherever a face name is. A sheet\nmade from surfaces has none: its faces' names are the model's, after what made each."
```

Native metadata comparison only; runtime compatibility is not verified.
