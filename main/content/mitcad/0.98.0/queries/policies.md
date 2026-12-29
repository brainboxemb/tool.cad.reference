{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "policies",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/policies.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/policies.json)

Design policy

## Native reference text

Design policy

| Query | Fields | Result |
|---|---|---|
| `policies` | | every owner: `component`, `name`, `policy`, `violations` (count) |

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

## Drawing Only designs

**The preset and the policy.** The preset's id is `drawing` (label
*Drawing Only*), beside `hybrid`, `assembly` and `part`, wherever a
preset is named: `DesignPreset::DrawingOnly`, a new design
(`new_design_document_from_preset`, `new_design_document_with`, a
project's `new_design`), `set_policy` and the `policy` query's `preset`,
the `presets` the `policy` query lists, a project's design policy
(`default`, `allowed`) and `project_policy::BUILT_IN`. A new design of it
is the root alone, active, with `Policy::DRAWING_ONLY`: the nine settings
false and `drawing_only` true. `drawing_only` is a field of the policy
outside the nine settings, as `movement` is: the file and an own preset
write it only while it is true; the `policy` query, the `policies` query
and the `components` query give it always (`policy.drawing_only`), and
`set_policy`'s `policy` takes it (`{"drawing_only": true}`). An owner with
it allows no `sketches`, `features` or `components` whatever those say
(`Policy::allows`): every sketch and feature placed in it is a violation,
construction planes, axes and points and assembly features too (under
`features`), and every component placed in it (under `components`). What
a linked Drawing Only design brings with its link (its base feature, its
sketches and construction geometry read with it) belongs to the link. The
refusal says it in words: "… holds drawings only (its policy): it takes
no sketches, features, construction geometry or components. Add model
geometry in the design the drawings are for, or change …'s policy."

## Movement levels of components

**Existing moves stay.** Moves and Captured Positions that a component
holds while its movement is not `free` are listed by the `policy` query
under `"movement": {"value": "joints", "count": 1, "items": [{"type",
"uid", "name", "component", "component_name", "others"}]}` and counted in
`policies`' violation counts; nothing removes them, and they recompute
unchanged.
