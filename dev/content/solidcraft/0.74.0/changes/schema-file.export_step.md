{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "file.export_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-file.export_step.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export_step.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /description ` | `` "Export bodies as a STEP file. By default a design with components and no `bodies` selection\nexports as an assembly, otherwise as one product. The file is STEP whatever the path's extension." `` | `` "Export bodies as a STEP file. By default a design with components exports as an assembly, with\n`bodies` only of the components those are in, and a design without as one product. The file is\nSTEP whatever the path's extension." `` |

Native metadata comparison only; runtime compatibility is not verified.
