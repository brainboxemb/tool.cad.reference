{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "sketch_supports",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/sketch_supports.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/sketch_supports.json)

Design policy

## Upstream example (not replay-verified)

```json
{
  "component": "C2",
  "query": "sketch_supports"
}
```

## Native reference text

Design policy

| Query | Fields | Result |
|---|---|---|
| `sketch_supports` | `component` (default: the active one) | `component`; `denied`: owners whose faces and planes its next sketch (made at the marker; while the component has no sketch or modelling feature before the marker, its first, and the first-sketch settings apply) cannot be attached to, `component`, `name`, `reason`; `denied_paths`: the occurrence paths (`O1/O4`, `""` for the root) that show them, with the reason; `sketches`: the reason the component refuses sketches, or null |

## Queries

Other queries: `sketch` ([Sketch queries](sketch-geometry.md#sketch-queries)),
[analysis](construction-measure.md), [components](assemblies.md#component-commands-and-queries),
`dxf_info` ([DXF](import-export.md#dxf-into-sketches)), `cache` ([Caches](#caches)),
`tangent_chains` ([Tangent chains](#tangent-chains)), `placement_features`
([The features that insert, move or join
picks](#the-features-that-insert-move-or-join-picks)), `discard_history`
([Discard History](#discard-history)), `feature_inputs` ([Feature
inputs](#feature-inputs)), `policy`, `policies`, `sketch_supports`
([Design policy](#design-policy)), `project_policy` ([A project's design
policy and own presets](#a-projects-design-policy-and-own-presets)), `measurements` and
`annotations`
([Measurement objects](construction-measure.md#measurement-objects), [Annotations](drawing-annotations.md#annotations)).
