{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "form_limit",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/form_limit.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/form_limit.json)

Feature definitions \> form \> Form queries

## Upstream example (not replay-verified)

```json
{
  "levels": 2,
  "query": "form_limit",
  "uid": "F3"
}
```

## Native reference text

Feature definitions > form > Form queries

| Query | Fields | Result |
|---|---|---|
| `form_limit` | `uid` (a Form) or `cage` (a cage as the definition has it), `levels` (1 to 5, default 3) | a triangle mesh of the limit surface without the kernel: `positions` and `normals` (flat x, y, z), `triangles` (flat, three indices each, counter-clockwise seen from outside), `faces` (each triangle's cage face id), `closed` |

#### Feature definitions > form > Form commands

Every edit but `form.create` names its Form (`"form": "F3"`) and the
vertices, edges and faces by their ids in the whole cage. On a symmetric
cage an edit keeps the halves equal: a mirrored vertex moves its stored
one by the mirror image of the motion, a vertex on the plane moves along
the plane only, and extrusions and edge loops are made on the whole cage
with their mirror images and the stored half cut from the result. An
edit is one undo step (`Extrude in Form1`, `Insert Edge Loop in Form1`,
...); one that is refused (an id the cage does not have, a cage the edit
would leave invalid) or whose Form would then fail to evaluate leaves the
document as it was. With `preview` nothing changes: the answer has
`preview`, the edited `cage` (as `form_cage` gives it) and its `limit`
mesh (as `form_limit` gives it, 3 steps), for an editor's drag.
