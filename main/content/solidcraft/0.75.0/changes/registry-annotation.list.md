{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "annotation.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-annotation.list.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.list.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"component?: id; plane?: id; kind?: frame|datum|dimension → items: [{kind, id, plane, component, record, text, references: [{kind: face|edge, body, name, path}], status, attention, frames}]: every frame, datum and plane dimension, with the faces and edges it references by persistent name. Read-only."
```

**0.75.0**

```json
"component?: id; plane?: id; kind?: frame|datum|dimension → items: [{kind, id, plane or sketch, component, record, text, references: [{kind: face|edge, body, name, path}], status, attention, frames}]: every frame, datum and plane dimension, then every dimension of an ordinary sketch that has a tolerance or is exact (sketch: the sketch's id; not with plane given), with the faces and edges it references by persistent name. attention says why one is on no face. Read-only."
```

Native metadata comparison only; runtime compatibility is not verified.
