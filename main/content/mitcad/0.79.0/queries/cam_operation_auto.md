{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "cam_operation_auto",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/cam_operation_auto.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/cam_operation_auto.json)

CAM: the values of a milling operation's empty fields

## Native reference text

CAM: the values of a milling operation's empty fields

| Query | Fields | Result |
|---|---|---|
| `cam_operation_auto` | `setup` (id or name), `operation` (the id of the operation edited; a new one when left out), `changes` (the fields of `cam_operation_add`'s `operation`, a new one's with `kind` and `tool`; of `cam_operation_edit` for an edited one) | `values`: `{field: entry}` for the fields that can be worked out now |

## CAM: the Auto Bottom of an operation before it is kept

The `cam_auto_bottom` query gives the depth a milling Contour or Drill
cuts to with its Bottom left empty, as Generate, the toolpath preview and
the post resolve it (see "Automatic bottom for milling Contour and Drill"
in the CAM section), for an operation that is not added or changed yet:
the operation panels show the same depth in the empty Bottom field, read
with `cam_operation_auto` (mitcad#2813, below). Nothing is changed.

## CAM: the values of a milling operation's empty fields

The query `cam_operation_auto` gives the values a milling operation takes
for its empty fields, before anything is generated; the operation panels
show them as their Auto values. They are worked out by the code the
toolpath is computed with, so Generate, the toolpath preview and the
post cut with them. The design is unchanged.

```json
{"query": "cam_operation_auto", "setup": 1,
 "changes": {"kind": {"type": "pocket"}, "tool": 1,
             "inputs": [{"kind": "face", "body": "F1.b0", "face": "F2:bottom"}]}}
```

An entry is `{value, source}` in millimetres (work Z for the heights and
depths, millimetres per minute for the feeds, rpm for the spindle speed);
`source` is `set` for a value the operation sets. The fields and the
sources of their empty values:
