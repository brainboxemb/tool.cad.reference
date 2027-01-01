{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "center_of_mass",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/center_of_mass.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/center_of_mass.json)

Center of Mass

## Native reference text

Center of Mass

| Query | Fields | Result |
|---|---|---|
| `center_of_mass` | | `center_of_mass` (mm, design coordinates; null without bodies of a material), `mass` (kg), `volume` (mm³, of the bodies counted), `bodies` (counted, one per placement), `without_material` (how many placements of bodies without a material were left out), `marker`: `{"visible": bool}`, or null without a marker |

## Physical Properties

| Query | Fields | Result |
|---|---|---|
| `properties` | `bodies` (default all), `components` ([Placed bodies, boxes and topology](#placed-bodies-boxes-and-topology)), `density`, `densities` {uid: g/cm³}, `temperature` (`C` or `F`, the preferred unit when left out) | `bodies`, one entry per placement of a body: `uid`, `name`, `occurrence` (a body of a component), `material`, `density`, `no_material`: true when no material is set for it anywhere (the built-in default gives `material`, `density` and `mass`), `component`, `component_name` and `component_bodies` (the body's component, its name and its own body count; not for the root's bodies), `path` (the occurrence path by uids, `O1/O4`; not for the root's bodies), `part` (a placed part's body: its definition with the values and the body's index as text, the same for equal parts), `volume`, `area`, `mass`, `center_of_mass` (design coordinates), `inertia` (3 × 3, at the centre of mass, along the design's axes), `principal_moments`, `principal_axes`, `bbox` {`min`, `max`, `size`} along the design's axes, `faces`, `edges`, `vertices`, `material_properties` and `material_properties_by_units` (a body with a material, [Units, decimals and material values](#units-decimals-and-material-values)); `total`: `volume`, `area`, `mass`, `center_of_mass`, `inertia`, `bbox`, `faces`, `edges`, `vertices`; with `components` also `components`: `uid`, `name`, `occurrence`; `units`, and `decimals` and `thousands_separator` when the design sets them |

- Units: mm, mm², mm³, g/cm³, kg, kg mm², radians. Density:
  `densities[uid]`, else the body's material (its own, else the nearest
  component default up the occurrence path that places it), else
  `density` for bodies without one. A body with none of these has no
  material: `material` null, `no_material` true, no `density`, `mass`,
  `inertia` or `principal_moments` (its volume, area, center and box as
  any body's), and the total then has no `mass`, `inertia` or
  `center_of_mass` but `no_material`, how many such entries it counts;
  the text answer says `no material` and `no mass`. Never steel unasked.

### Physical Properties > Placed bodies, boxes and topology

The `properties` query places the bodies as the design places them and
also gives each body's overall size and its topology, and their totals
(`physical_extent.rs`):

- **Placed bodies**: a body counts once per occurrence that places it, as
  the [Center of Mass](#center-of-mass) query counts it. `bodies` has one
  entry per placement, in the document's order of the bodies and the
  assembly's order of the occurrences; the entry of a body of a component
  has `occurrence`, the path's name (`Arm:2`, `Frame:1/Arm:2`), and the
  root's bodies have none. Each entry's `center_of_mass`, `inertia` and
  `principal_axes` are in the design's coordinates, moved and turned by
  its occurrence (mass, volume, area and the principal moments do not
  change with a rigid placement), and its `material` and `density` are
  what the body has on that occurrence path: its own material, else the
  nearest component default up the path, else the root's, else none
  (`no_material`, no mass). Each body's properties are computed once per
  density. A body asked for in `bodies` and also in a component of
  `components` counts once per occurrence. The total adds every entry, so
  a component placed twice counts twice; over every body (neither `bodies`
  nor `components`) when every body has a material, its `mass`, `volume`
  and `center_of_mass` are the `center_of_mass` query's. A body that no
  occurrence places (a component placed nowhere) has one entry, in its own
  coordinates; the `center_of_mass` query leaves it out. One in a component
  that [Remove Component](assemblies.md#remove-component-remove_component)
  took out has an entry only when `bodies` names it.

- **Measured once**: a body's integrals are kept with its
  shape (`analysis::BodyIntegrals`) whatever the density, and its rigid
  copies (a pattern's, a moved body's) take them, moved
  (`geometry::Shape::shared_integrals`). The box of a turned placement is
  the kernel's `Kernel::placed_bounding_box`: exact, of the trimmed faces as
  they are turned, without a named copy of the body, and kept with the shape
  for each rotation, so that placements turned alike and the next query
  measure nothing. Only a changed body or a new rotation is measured again;
  a translation, a material or a mass override is not. The same holds for
  `center_of_mass`, the selection card's readouts and the text answer. Both
  queries first have the kernel measure the bodies on all cores
  (`Kernel::measure_ahead`: a body on each core, one of more faces than a
  core's share of them all first and alone, its faces on all cores) and then
  ask for them one after another.

Tests: `physical_properties_tests` (core/model-tests/analysis: a
component's bodies with its sub-component's; a component placed twice
and moved, an entry per occurrence with the total the `center_of_mass`
query's; nested placements, with and without a material; an occurrence in a
component with a default material), `core.physical_properties_assembly`
(`core/tests/test_physical_properties_assembly.cpp`: 250 places of 50 bodies
on the real kernel, the passes over their faces counted, first asked, asked
again and after edits, against every place measured on its own; it prints
the times of both), `core.physical_properties_heavy` (100 different lofted
and threaded bodies, moved and turned, and 50 repeated: each integrated
once, and at most half of their faces searched for the boxes), the
unit test of the turned inertia tensor in `physical_extent.rs`, the Physical
Properties steps of `tools/ui-modify-more-test.sh` and
`tools/ui-windows-workflow-test.ps1`.

### Physical Properties > How volumes and areas are computed

Every volume, area, centre of mass, mass and inertia a query gives comes
from one integration of the body's faces in the geometry facade (the
analysis library's `volume_properties` and `surface_properties`): the
`bodies` and `instances` queries' `volume`, `area` and `center`,
`properties` (Physical Properties: `volume`, `area`, `mass`,
`center_of_mass`, `inertia`), `measure`'s `volume` and `area`,
`section`'s `area`, `interference`'s `volume`, the BOM's and the reports'
masses and volumes, the print estimates ([Print
analysis](printing.md#print-analysis) and the Make tab's), the design
checks (`"volume"`, `"area"`) and the imports' reports. So the same body
gives the same value everywhere.

## Center of Mass

- **Display state**, as the Origin folder is ([Visibility and
  display](app-and-agents.md#visibility-and-display)): the commands recompute nothing, and
  the design file keeps the marker, versioned in a project, in
  its display state, `"display": {"center_of_mass": {"visible": false}}`
  (left out without a marker). The `document` query's `display` has
  `center_of_mass` (`{"visible": bool}`) while there is a marker.

## Mass property overrides

- **`properties`.** A body with its own override has `mass`,
  `center_of_mass`, `inertia`, `principal_moments` and `principal_axes`
  from it (the last three left out when the inertia is unavailable), no
  `no_material`, `calculated` (`mass` when it has a material,
  `center_of_mass`, `inertia`) and `mass_override`: `target`, `stored`,
  `manual` (`mass`, `center`, `inertia`: what was given),
  `unavailable` and, when a linked design gives it, `inherited` (the
  linked `component` and its `name`). A body a component's or an occurrence's override stands
  for keeps its own values and has `covered_by`, the index in
  `overrides`: one entry per overridden placement with `target`,
  `stored`, `manual`, `unavailable`, `inherited`, `path` (by uids), `occurrence` (by
  names), `bodies` (how many it covers), `mass`, `center_of_mass` and
  `inertia` (design coordinates), `principal_moments`, `principal_axes`
  and `calculated` (when each covered body has a mass). Each body has
  `counted_mass`: what it adds to the total (a covering override's mass
  on its first body, 0 on the others). The `total` combines the bodies
  not covered that have a mass and the `overrides` (geometric `volume`
  and `area` stay the bodies'), with `overridden` (how many count),
  `no_material` only for bodies neither with a material nor covered,
  then also `known_mass` and `known_center_of_mass` (of what has a
  mass), and `unavailable` (`center`, `inertia`) with those left out.
  `components` entries have `path`, the stored `component_override`
  and `occurrence_override`, and `component_inherited` and
  `occurrence_inherited`, what a linked design gives the same targets.

- **`center_of_mass`.** The same resolution over every body: `bodies`
  counts covered placements too, `without_material` only those neither
  with a material nor covered, `overridden`, and `center_unavailable`
  (the center null) when an override's center could not be had.
