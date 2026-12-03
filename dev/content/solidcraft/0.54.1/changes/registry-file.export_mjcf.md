{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "file.export_mjcf — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-file.export_mjcf.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/file.export_mjcf.md)

[Current command](../commands/file.export_mjcf.md)

## Registry fields

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.53.0**

```json
"path → {path, format, files, bodies, joints, equalities, warnings}: the whole assembly as a MuJoCo model, at its current joint values, with STL meshes written next to it; docs/mjcf.md"
```

**0.54.1**

```json
"path; expand_linked?: bool (default false: each linked component is one welded body; true: the bodies, joints, motion-link equality constraints, joint dynamics and mass overrides of the designs linked components name are read, through the folders you may use, and put in the model, each element named behind its placement path; a design that cannot be read, links back to one being expanded or is nested more than 8 levels deep stays one welded body, with its reason in report); pose?: current|reference (default current: each joint at its current value; reference: every joint at its zero moved into its limits, motion links applied) → {path, format, files, bodies, joints, equalities, warnings, report?: {expanded, skipped, welded} (with expand_linked or pose)}: the whole assembly as a MuJoCo model, at its current joint values (or the reference pose), with STL meshes written next to it; docs/mjcf.md"
```

Native metadata comparison only; runtime compatibility is not verified.
