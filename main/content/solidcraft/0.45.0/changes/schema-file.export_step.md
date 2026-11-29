{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "file.export_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-file.export_step.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/file.export_step.md)

[Current command](../commands/file.export_step.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/skipped ` | **Not present** | ` {"description": "Bodies that could not be meshed and were skipped in the export (#18780).", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/warnings/description ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/warnings/description `

**0.43.0**

```json
"With `lay_on_print_faces` only: a warning for each body that has a print face but was\nwritten as it lies."
```

**0.45.0**

```json
"STL, OBJ and 3MF: a warning for each face the mesh path left short of its smallest angle\nor chord tolerance (and each edge whose sampling stopped off it), led by its body's name.\nWith `lay_on_print_faces`, also one for each body that has a print face but was written\nas it lies."
```

Native metadata comparison only; runtime compatibility is not verified.
