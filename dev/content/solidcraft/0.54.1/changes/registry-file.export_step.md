{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "file.export_step — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-file.export_step.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/file.export_step.md)

[Current command](../commands/file.export_step.md)

## Registry fields

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.53.0**

```json
"path; bodies?: [names] (default: every body; a design with components then exports as a STEP assembly) → {path, bytes, format}: STEP, whatever the path's extension"
```

**0.54.1**

```json
"path; bodies?: [names] (default: every body; a design with components then exports as a STEP assembly); face_names?: {body: {persistent_face_name: export_name}}; for an assembly, list the placed bodies for flat export → {path, bytes, format, warnings?, skipped?}: STEP, whatever the path's extension"
```

Native metadata comparison only; runtime compatibility is not verified.
