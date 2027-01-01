{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "placement_features",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/placement_features.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/placement_features.json)

Queries \> Features that insert, move or join

## Upstream example (not replay-verified)

```json
{
  "picks": [
    {
      "occurrence": "O1"
    },
    {
      "body": "F2.b0",
      "occurrence": "O2"
    }
  ],
  "query": "placement_features"
}
```

## Native reference text

Queries > Features that insert, move or join

| Query | Fields | Result |
|---|---|---|
| `placement_features` | `picks`: each `occurrence` (a path from the root; `""` or left out for the root) and optionally `body` | `features`: the uids of the features that insert, move or join one of the picks, each once, in Timeline order (below); `entries`: the occurrences among the picks that have a Timeline entry, in Timeline order |

## Queries

Other queries: `sketch` ([Sketch queries](sketch-geometry.md#sketch-queries)),
[analysis](construction-measure.md), [components](assemblies.md#component-commands-and-queries),
`dxf_info` ([DXF](import-export.md#dxf-into-sketches)), `cache` ([Caches](#caches)),
`tangent_chains` ([Tangent chains](#tangent-chains)), `placement_features`
([Features that insert, move or
join](#features-that-insert-move-or-join)), `discard_history`
([Discard History](#discard-history)), `feature_inputs` ([Feature
inputs](#feature-inputs)), `policy`, `policies`, `sketch_supports`
([Design policy](#design-policy)), `project_policy` ([A project's policy
and presets](#a-projects-policy-and-presets)), `measurements` and
`annotations`
([Measurement objects](construction-measure.md#measurement-objects), [Annotations](drawing-annotations.md#annotations)).

### Queries > Features that insert, move or join

The `placement_features` query lists the Timeline features that insert,
move or join what is picked in the 3D view, so that the Timeline can mark
them beside the feature that made a picked body (`BrowserController::showOwners`,
`app/COMMANDS.md` "Timeline marks of the occurrences picked in the view").
Nothing changes.

```json
{"query": "placement_features",
 "picks": [{"occurrence": "O1/O4", "body": "F2.b0"}, {"occurrence": "O2"}]}
→ {"features": ["F5", "F9", "F12"], "entries": ["O2"]}
```
