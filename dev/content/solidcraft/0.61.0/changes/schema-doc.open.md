{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "doc.open — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-doc.open.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/doc.open.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/read_only/description ` | `` "For a design: saving to its own file is refused (`file.save_as` keeps the changes\nelsewhere). Default: false." `` | `` "For a design: saving to its own file is refused (`file.save_as` keeps the changes\nelsewhere); `read_only: true` sets a clean already-open tab read-only when reused, or opens\na separate tab if it has unsaved edits. Default: false." `` |
| ` /properties/reuse_import/description ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/reuse_import/description `

**0.57.0**

```json
"For a STEP or IGES file: false recomputes the import without reading or writing the local\nsaved-model cache. Default: true."
```

**0.61.0**

```json
"For a STEP or IGES file: false recomputes the import without reading or writing the local\nsaved-model cache. For a design whose file keeps no model this build takes: false rebuilds\nit without reading or writing the model this build kept for it. Default: true."
```

Native metadata comparison only; runtime compatibility is not verified.
