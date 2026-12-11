{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "appearance.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-appearance.list.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/appearance.list.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/ImportedFace ` | See value pair 1 | See value pair 1 |
| ` /$defs/LookInDesign/description ` | ` "A look the design uses, and the bodies, faces and components it is given to." ` | ` "A look the design shows: the bodies, faces and components it is given to, and the bodies and\nfaces that show it without being given it (a physical material's look, an imported colour)." ` |
| ` /$defs/LookInDesign/properties/bodies/description ` | **Not present** | ` "Bodies the look is given to." ` |
| ` /$defs/LookInDesign/properties/components/description ` | ` "Components, by id." ` | ` "Components the look is given to, by id." ` |
| ` /$defs/LookInDesign/properties/faces/description ` | **Not present** | ` "Faces the look is given to." ` |
| ` /$defs/LookInDesign/properties/imported_bodies ` | **Not present** | ` {"description": "Bodies with no look in this design that show the colour they were imported with.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/LookInDesign/properties/imported_faces ` | **Not present** | ` {"description": "Faces that show the colour the file gave them.", "items": {"$ref": "#/$defs/ImportedFace"}, "type": "array"} ` |
| ` /$defs/LookInDesign/properties/material_bodies ` | **Not present** | ` {"description": "Bodies with no look of their own, nor their component's, that show their physical\nmaterial's look.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/LookInDesign/properties/sources ` | **Not present** | `` {"description": "Where the look comes from, each source once, in this order: `assigned` (given in this\ndesign: `bodies`, `faces`, `components`), `material`, `imported`.", "items": {"$ref": "#/$defs/LookSourceReply"}, "type": "array"} `` |
| ` /$defs/LookInDesign/required ` | ` ["name", "color", "opacity", "bodies", "faces", "components"] ` | ` ["name", "color", "opacity", "sources", "bodies", "faces", "components", "material_bodies", "imported_bodies", "imported_faces"] ` |
| ` /$defs/LookSourceReply ` | See value pair 11 | See value pair 11 |

#### Value pair 1: ` /$defs/ImportedFace `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "A face that shows the colour its file gave it.",
  "properties": {
    "body": {
      "type": "string"
    },
    "face": {
      "description": "The face's zero-based index, as `model.faces` counts them.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "body",
    "face"
  ],
  "type": "object"
}
```

#### Value pair 11: ` /$defs/LookSourceReply `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "Where a look in the design comes from.",
  "oneOf": [
    {
      "const": "assigned",
      "description": "Given to bodies, faces or components in this design.",
      "type": "string"
    },
    {
      "const": "material",
      "description": "A body's physical material.",
      "type": "string"
    },
    {
      "const": "imported",
      "description": "The file a body was imported from.",
      "type": "string"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
