{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "document.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-document.list.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/document.list.md)

[Current command](../commands/document.list.md)

## Registry fields

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.52.0**

```json
"no parameters → documents: [{document_id, name, path, active, dirty}] of the open designs in tab order; active_document_id: the design every other command acts on. The command line and headless servers have one design; read-only"
```

**0.53.0**

```json
"no parameters → documents: [{document_id, name, path, active, dirty}] of the open designs in tab order; active_document_id: the design every other command acts on; start_page: true while the window's File / Start page covers the designs, so the active design is not on screen (document.activate with its id shows it). The command line and headless servers have one design and no Start page; read-only"
```

Native metadata comparison only; runtime compatibility is not verified.
