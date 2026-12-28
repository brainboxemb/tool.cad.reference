{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "file.insert_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-file.insert_step.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.insert_step.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/path/description ` | `` "The file to insert: `.step`, `.stp`, `.igs`, `.iges`, `.fcstd` or `.3dm` (any case), not\nblank and fewer than 4096 UTF-8 bytes; also accepts files an installed importer reads." `` | `` "The file to insert: `.step`, `.stp`, `.stpz` or `.step.gz` (a packed STEP file), `.igs`,\n`.iges`, `.fcstd` or `.3dm` (any case), not blank and fewer than 4096 UTF-8 bytes; also\naccepts files an installed importer reads." `` |

Native metadata comparison only; runtime compatibility is not verified.
