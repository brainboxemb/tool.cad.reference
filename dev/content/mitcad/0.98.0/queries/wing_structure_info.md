{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "wing_structure_info",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/wing_structure_info.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/wing_structure_info.json)

Wing Structure: ribs and spars made to a wing \> What does not fit

## Native reference text

Wing Structure: ribs and spars made to a wing > What does not fit

| Query | Fields | Answer |
|---|---|---|
| `wing_structure_info` | `uid`, a Wing Structure, or `def`, a definition not made yet; with both, `uid` is the feature that `def` edits | `counts`, `sides`, `ribs`, `spars`, `findings`, `unresolved` and `note`, below; for values that make no structure only `error`, a sentence, with `error_detail` and `places` where there are some, and `spars` (ids), `ribs` (the ids of rib groups) and `rib` (a rib's key) where it is about one of those. Nothing changes in the design |

### Wing Structure: ribs and spars made to a wing > Bodies, components and materials

- **Bodies** have numbers made of what they are, so that names, materials and
  later features stay with their rib when others come and go. `ribs[].body`
  and `spars[].members[].body` of `wing_structure_info` give them:
  `F2.b1000000` is the root rib of `r1`, `F2.b1001003` its rib `p1.3`,
  `F2.b1000` the spar `s1`. A joined structure is `F2.b0`.

### Wing Structure: ribs and spars made to a wing > What does not fit

```json
{"query": "wing_structure_info", "uid": "F2"}
```
