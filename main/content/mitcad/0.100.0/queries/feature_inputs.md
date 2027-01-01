{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "feature_inputs",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/feature_inputs.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/feature_inputs.json)

Feature inputs

## Upstream example (not replay-verified)

```json
{
  "query": "feature_inputs",
  "uid": "F4"
}
```

## Native reference text

Feature inputs

| Query | Fields | Result |
|---|---|---|
| `feature_inputs` | `uid` (the feature) | `uid`, `name`, `stored` (whether the feature's last build kept inputs), `edges` (the picked edges, one polyline each: `[[x, y, z], …]`, millimetres in the feature's component; empty when none are kept) |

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

### Feature definitions > weld

A straight weld is its section extruded along its joint edge, a round one
(a round tube's end) the section revolved about the circle's axis, one
along any other curve (a spline, an ellipse) the section swept along the
edge. The parts keep their ids and are not modified, but by a solid groove
weld's preparation and a solid fillet weld's `penetration`. A fillet wrapped
round a corner of the joint is wrapped there with its part outside the first
part. The weld's result keeps its joint edges, its welds
along them and their totals in its inputs (`feature_inputs` lists the
welds' runs as polylines in `edges`), which the [`welds`](#welds) query,
the lists and drawings read; welds are not kept in the result store (their
runs are made again on opening).

## Welds on drawing views

- **Cosmetic beads on drawing views.** A cosmetic bead has no body for
  the view to project, so the weld keeps its outline (`feature_inputs`'
  `weld.bead`: polylines in the first part's coordinates: each corner of a
  weld's section carried along it, but the corner on the joint edge, which
  is the part's own edge, and those the bead itself covers; the highest place
  of a convex face; the section at each end of a weld, not where a
  corner's wrap goes on or the weld closes round; the corners' wraps; the
  spots' circles), and every view that shows the first part draws it,
  placed as that part is: with the visible pen where it is seen, dashed
  where the parts hide it (only in a view that shows hidden lines), and
  not at all where a section view cuts it away: its lines end exactly there
  (on a first part left whole in the section it is drawn whole, unless the
  section takes all of that part away). A piece of a line (1 mm on
  the sheet at most) is hidden when the segment from its middle towards
  the eye crosses a shown body's faces (a toe lying on a face that faces
  the eye is seen). A weld whose first part is of another component is
  drawn where the view shows that part through the occurrences its link
  names below the weld's component. Solid beads are drawn as the bodies
  they are.

## Support Regions: support_regions

**Shown in the view.** The build keeps the outlines of the marked areas
(each state's apart, the borders between a marked triangle and one not
marked alike) as the feature's inputs: `feature_inputs` answers them as
`edges` (polylines in the body's component's coordinates), which the
view draws while the feature is selected or hovered on the timeline
([Feature inputs](core.md#feature-inputs)). A preview of the
feature answers them as `support_outlines` (the same polylines; only for
a Support Regions feature), which its panel draws while it is open.

## Infill Zones: infill_zones

**Shown in the view.** The build keeps contour lines of the zones as the
feature's inputs (`feature_inputs`, `edges`), of every zone but the first
when there are several (the first is most often the whole part); a preview
gives them as `support_outlines`. The timeline's entry has `infill_zones`
(`{body, densities}`).
