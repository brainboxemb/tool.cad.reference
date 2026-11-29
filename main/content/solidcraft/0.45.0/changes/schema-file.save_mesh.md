{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "file.save_mesh — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-file.save_mesh.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/file.save_mesh.md)

[Current command](../commands/file.save_mesh.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/warnings/description ` | `` "With `slicer` or `lay_on_print_faces` only: a warning for each body that has a print face but\nwas saved as it lies." `` | `` "With `slicer` or `lay_on_print_faces` only: a warning for each body that has a print face but\nwas saved as it lies, and for each face the mesh path left short of its smallest angle or\nchord tolerance (led by its body's name)." `` |

Native metadata comparison only; runtime compatibility is not verified.
