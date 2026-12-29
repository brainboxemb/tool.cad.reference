{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "project_policy",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/project_policy.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/project_policy.json)

Design policy \> A project's design policy and own presets

## Native reference text

Design policy > A project's design policy and own presets

| Query | Fields | Result |
|---|---|---|
| `project_policy` | | `policy` (the project's design policy with its `summary`, `Assembly, enforced: Assembly or Component` or `Assembly (soft)`, or null), `preset` (the root's: a built-in id, an own preset's name, or null), `preset_label`, `fits` (false only for a root that does not match an enforced policy) |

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

### Design policy > A project's design policy and own presets

| Command | Fields | Result |
|---|---|---|
| `set_project_policy` | `policy` (the project's `design_policy`, or null: none) | as the `project_policy` query |

The `policy` query of the root under a project's policy adds
`project_policy`: `enforced`, `default`, `allowed`, `allowed_text`, `fits`
and `refusal` (why the settings asked would be refused, or null); each of
its `presets` has `project_allowed` and `project_refusal`.
