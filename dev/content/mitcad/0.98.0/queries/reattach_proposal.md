{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "reattach_proposal",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/reattach_proposal.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/reattach_proposal.json)

Update Link's preview and Re-attach

## Native reference text

Update Link's preview and Re-attach

| Query | Fields | Result |
|---|---|---|
| `reattach_proposal` | `pick` (any JSON: a drawing's pick, a joint's origin, a feature's definition, a face's name) | `pick` with each face marked gone replaced by the face proposed for it, also inside edges' and vertices' names, or `null` when none is proposed |

## Update Link's preview and Re-attach

**Re-attach.** A face gone with a proposal
([Faces of a linked design followed when it is read
again](#faces-of-a-linked-design-followed-when-it-is-read-again)) is put
into what used it only when asked:

```json
{"query": "reattach_proposal", "pick": {"occurrence": "Brace:1", "geometry": "F3:replaced(F3:import(4))"}}
{"cmd": "reattach_feature", "uid": "F12"}
```

A drawing's annotation takes its new pick through
`edit_drawing_annotation`'s `picks`, its format, tolerance, place and
texts kept.
