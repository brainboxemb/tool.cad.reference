{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "material.assign — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-material.assign.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/material.assign.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /anyOf ` | **Not present** | ` [{"required": ["material"]}, {"required": ["entry"]}] ` |
| ` /not ` | **Not present** | ` {"required": ["material", "entry"]} ` |
| ` /properties/entry ` | See value pair 3 | See value pair 3 |
| ` /required ` | ` ["bodies", "material"] ` | ` ["bodies"] ` |

#### Value pair 3: ` /properties/entry `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A library material entry's id (`library.entry.list`), in place of `material`: it is copied\ninto the design with a receipt (`library.entry.status`) and assigned in the same undo step.\nOne of SolidCraft's old built-in materials (Steel, ...) is named, not copied.",
  "type": [
    "string",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/entry ` | **Not present** | `` {"description": "The library entry given, when `entry` named the material.", "type": ["string", "null"]} `` |
| ` /properties/reused ` | **Not present** | ` {"description": "Whether an earlier copy of the entry was used; absent when nothing was copied (an old\nbuilt-in material is named, not copied).", "type": ["boolean", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
