{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "section_plane",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/section_plane.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/section_plane.json)

Section Analysis \> section\_plane

## Native reference text

Section Analysis > section_plane

| Query | Fields | Result |
|---|---|---|
| `section_plane` | `plane`, `occurrence`, `offset`, `flip`, `angle`, `axis`, `axis_occurrence` (as a section analysis; the optional ones with its defaults) | the plane of that definition without adding an analysis: design-space `origin`, `normal`, and the resolved `occurrence`; with an axis also `axis` (`{"origin", "direction"}` in design coordinates) and the resolved `axis_occurrence`; for a pick the picked axis as `axis` (without `axis_occurrence`) |

### Section Analysis > section_plane

```json
{"query": "section_plane", "plane": "F5", "occurrence": "O1/O3", "offset": -5, "flip": false}
```

### Section Analysis > A section through a pick

For the first two the axis points along its largest component (as an
[axis reference](core.md#references-to-geometry)) and the plane's turn about it
starts at the first of the origin planes XY, XZ and YZ (of the
reference's component) whose normal is at least 45 degrees from the
axis: that normal, made square to the axis, is the plane's. For an axis
along a model axis this is the first origin plane that contains it (XZ
for a hole along Z, XY for one along X or Y); it never depends on the
view. `angle` then turns the plane about that axis without an `axis`
field (an `axis`, when given, is used instead); `offset` and `flip` work
as for any plane. A straight edge's plane needs an `axis` for an angle,
as a plane does. The `section_plane` query returns the picked axis as
`axis` (without `axis_occurrence`), so that a panel can draw the Angle's
ring about it. A face that is neither planar nor round about an axis, or
an edge that is neither straight nor circular, is refused; an analysis
whose face or edge is gone at the marker gets the `analyses` query's
`error`, as a plane that cannot be found.

### Section Analysis > The section query and the shapes

By default the `section` query and the `section`/`clip` shapes work in
component-local coordinates. With `world:true`, the `section` query
resolves its plane in design coordinates and measures each visible
occurrence separately; entries also include `occurrence` (UID path) and
`component`. Repeated bodies contribute once per visible occurrence.
Resolve an ambiguous plane reference with `section_plane` first and pass
its fixed `origin`/`normal` to this query. A section `plane` is a plane
reference; a section's `area` is integrated as [How volumes and areas are
computed](#how-volumes-and-areas-are-computed) says. `Document::analysis`
answers it as text (`mitcad-cli`) or pretty JSON.
