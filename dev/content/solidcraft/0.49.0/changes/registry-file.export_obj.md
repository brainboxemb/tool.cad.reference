{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "file.export_obj — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/registry-file.export_obj.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/file.export_obj.md)

[Current command](../commands/file.export_obj.md)

## Registry fields

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` params ` | `` "path; bodies?: [names] (default: every body); quality?: standard\|fine\|finest (default standard) → {path, bytes, format, files, warnings?}: OBJ, with the colours of the bodies in a material library (`.mtl`) next to it" `` | `` "path; bodies?: [names] (default: every body); quality?: standard\|fine\|finest (default standard) → {path, bytes, format, files, skipped?, warnings?}: OBJ, with the colours of the bodies in a material library (`.mtl`) next to it" `` |

Native metadata comparison only; runtime compatibility is not verified.
