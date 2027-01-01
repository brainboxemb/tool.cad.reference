{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "draft_silhouette",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/draft_silhouette.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/draft_silhouette.json)

Silhouette Curve from a draft analysis

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F2.b0"
  ],
  "query": "draft_silhouette"
}
```

## Native reference text

Silhouette Curve from a draft analysis

| Query | Fields | Result |
|---|---|---|
| `draft_silhouette` | `bodies` (at least one), `pull`, `occurrence`, `flip`, as a draft analysis has them | `left_out`: the bodies that are no solids, such as mesh bodies, and either `component` and `definition`, or `reason` |

## Silhouette Curve from a draft analysis

`draft_silhouette` tells which [`silhouette_curve`](sketch-3d.md#silhouette_curve)
the bodies and the pull of a [draft analysis](#draft-analysis) start. The
analysis colors triangles; the curve is computed on the exact faces, so the
analysis' `angle` and `refinement` have no part in it. The query changes
nothing and reads no mesh.

```json
{"query": "draft_silhouette", "bodies": ["F2.b0", "F4.b0"], "flip": true}
{"component": "C0", "left_out": ["F4.b0"],
 "definition": {"type": "silhouette_curve", "bodies": ["F2.b0"], "direction": "z", "flip": true}}
```
