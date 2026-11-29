{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "file.export_urdf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-file.export_urdf.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/file.export_urdf.md)

[Current command](../commands/file.export_urdf.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/effort/description ` | ` "Each joint's effort limit, a positive number. Default: 1000." ` | `` "The effort limit of joints with none saved (`joint.dynamics`), a positive number. Default: 1000." `` |
| ` /properties/mesh_prefix/description ` | `` "Put before each mesh file name in the URDF, such as `package://robot/meshes/`. Default: none." `` | `` "Put before each mesh file name in the URDF, such as `meshes/` or\n`package://robot/meshes/`; a folder in it is where the meshes are written, made if missing.\nDefault: none." `` |
| ` /properties/mimic ` | **Not present** | `` {"default": null, "description": "Write motion links as `<mimic>`. Default: false (each joint free).", "type": ["boolean", "null"]} `` |
| ` /properties/path/description ` | `` "The `.urdf` file to write; the meshes go in its folder." `` | `` "The `.urdf` file to write; the meshes go in its folder unless `mesh_prefix` names another." `` |
| ` /properties/place_meshes ` | **Not present** | `` {"default": null, "description": "Write the meshes where `mesh_prefix` points, making its folder if missing; false keeps\nevery mesh next to the `.urdf` whatever the prefix says. Default: false.", "type": ["boolean", "null"]} `` |
| ` /properties/velocity/description ` | ` "Each joint's velocity limit, a positive number. Default: 10." ` | `` "The velocity limit of joints with none saved (`joint.dynamics`), a positive number. Default: 10." `` |

Native metadata comparison only; runtime compatibility is not verified.
