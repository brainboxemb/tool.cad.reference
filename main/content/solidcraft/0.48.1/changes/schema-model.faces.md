{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "model.faces — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-model.faces.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/model.faces.md)

[Current command](../commands/model.faces.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FaceCylinder/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ModelFace/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ModelFace/properties/sheet_face ` | See value pair 3 | See value pair 3 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 3: ` /$defs/ModelFace/properties/sheet_face `

**0.45.0**

```json
{
  "description": "For a flat-model sheet's face: `sheet:<body>:<panel>:<side>`, the side `top`, `bottom`,\n`rim.<edge>`, `bend.inner` or `bend.outer`. It is taken wherever a face name is. A sheet\nmade from surfaces has none: its faces' names are the model's, after what made each.",
  "type": [
    "string",
    "null"
  ]
}
```

**0.48.1**

Not present.

Native metadata comparison only; runtime compatibility is not verified.
