{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "placement_features",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/placement_features.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/placement_features.json)

Queries \> The features that insert, move or join picks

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

Queries > The features that insert, move or join picks

| Query | Fields | Result |
|---|---|---|
| `placement_features` | `picks`: each `occurrence` (a path from the root; `""` or left out for the root) and optionally `body` | `features`: the uids of the features that insert, move or join one of the picks, each once, in Timeline order (below); `entries`: the occurrences among the picks that have a Timeline entry, in Timeline order |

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

### Queries > The features that insert, move or join picks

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
