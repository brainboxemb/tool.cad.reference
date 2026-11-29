{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "file.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-file.export.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/file.export.md)

[Current command](../commands/file.export.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/mimic ` | **Not present** | `` {"default": null, "description": "URDF only: write motion links as `<mimic>`. Default: false, each joint free.", "type": ["boolean", "null"]} `` |
| ` /properties/place_meshes ` | **Not present** | `` {"default": null, "description": "URDF only: write the meshes where `mesh_prefix` points, making the folder. Default: false,\nnext to the `.urdf` whatever the prefix says.", "type": ["boolean", "null"]} `` |

#### Value pair 1: ` /description `

**0.48.1**

```json
"Export bodies, or the whole design, to a file. `format` names the format; without it the\npath's extension does. STL, OBJ and 3MF take `quality` (and 3MF `objects`); URDF takes\n`mesh_prefix`, `effort` and `velocity` and exports the whole assembly; SDF takes `name`,\n`static`, `model_uris` and `quality` and writes a model folder; design JSON the complete\ndocument."
```

**0.49.0**

```json
"Export bodies, or the whole design, to a file. `format` names the format; without it the\npath's extension does. STL, OBJ and 3MF take `quality` (and 3MF `objects`); URDF takes\n`mesh_prefix`, `effort`, `velocity`, `mimic`, `place_meshes` and `images` and exports the whole\nassembly; SDF takes `name`, `static`, `model_uris` and `quality` and writes a model folder;\ndesign JSON the complete document."
```

Native metadata comparison only; runtime compatibility is not verified.
