{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "center_of_mass",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/center_of_mass.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/center_of_mass.json)

Center of Mass

## Native reference text

Center of Mass

| Query | Fields | Result |
|---|---|---|
| `center_of_mass` | | `center_of_mass` (mm, design coordinates; null without bodies of a material), `mass` (kg), `volume` (mm³), `bodies` (counted, one per placement), `without_material` (how many placements of bodies without a material were left out, mitcad#1817), `marker`: `{"visible": bool}`, or null without a marker |

### Queries > Analysis queries

| Query | Fields | Result |
|---|---|---|
| `datums` | `origin` (also the origin datums) | per datum: `uid`, `name`, `type` and its geometry; `display_size` where set; a construction plane's or axis's `drawn` (where the application draws it: `rect` or `segment`, `source`, `size`; [Display size of construction planes and axes](#display-size-of-construction-planes-and-axes-mitcad1748)) |
| `datum` | `uid` (`F3` or `xy`) | `type` `plane`: `origin`, `normal`, `x_axis`, `y_axis`; `axis`: `origin`, `direction`; `point`: `point`; `display_size` and `drawn` as `datums` gives them |
| `properties` | `bodies` (default all), `components` ([Physical Properties' extent](#physical-properties-extent-mitcad1095)), `density`, `densities` {uid: g/cm³} | `bodies`, one entry per placement of a body ([placed bodies](#physical-properties-extent-mitcad1095)): `uid`, `name`, `occurrence` (a body of a component), `material`, `density`, `no_material`: true when no material is set for it anywhere (the built-in default gives `material`, `density` and `mass`; mitcad#1816), `component`, `component_name` and `component_bodies` (the body's component, its name and its own body count; not for the root's bodies), `path` (the occurrence path by uids, `O1/O4`; not for the root's bodies), `part` (a placed part's body: its definition with the values and the body's index as text, the same for equal parts), `volume`, `area`, `mass`, `center_of_mass` (design coordinates), `inertia` (3 × 3, at the centre of mass, along the design's axes), `principal_moments`, `principal_axes`, `bbox` {`min`, `max`, `size`} along the design's axes, `faces`, `edges`, `vertices`; `total`: `volume`, `area`, `mass`, `center_of_mass`, `inertia`, `bbox`, `faces`, `edges`, `vertices`; with `components` also `components`: `uid`, `name`, `occurrence` |
| `measure` | `a`, `b` (optional) selections | `a`, `b`: `kind` and `volume`, `area`, `length`, `point`, `circle` {`center`, `axis`, `radius`, `sweep`}, `axis` {`origin`, `direction`} (*Measure with axes*), `plane` {`origin`, `normal`} of a planar face or a datum plane (the middle of the face on its plane, the normal out of the material; mitcad#714) as they apply; with `b` also `between`: `main` (`"offset"` or `"distance"`), `main_points` (the main dimension's two endpoints), `distance` (the finite shapes' minimum), `on_a`, `on_b`, `inside`, `angle` (null unless both have a normal, a direction or an axis), `offset` (only for two parallel planes, *Measure in the design*), `axis_distance`, `axis_points`, `center_distance` (*Measure with axes*) |
| `interference` | `bodies` (default all; each a body uid, every placement of the body, or `{"body", "occurrence"}`, the body where that occurrence path places it, by ids or names; [mitcad#2685](#interference-where-the-design-places-the-bodies-mitcad2685)), or `name` (a kept interference check: its bodies, all when it has none; [mitcad#2664](#interference-checks-kept-in-the-document-mitcad2664)), `min_volume` (mm³, default 1e-6) | `bodies` (count of the placements checked), `pairs`: `a`, `b` (body uids), `names`, `volume`, and where a component places either body `occurrences` (the two paths by ids, `""` for a root body) and `occurrence_names` (the same by names); `warning` (text for an agent) when no `bodies` were given and the design's bodies make more than 1000 pairs ([Long analyses bounded](#long-analyses-bounded-mitcad2577)) |
| `section` | `plane`, `bodies` (default all), `world` (default false) | `plane`, per body `edges`, `faces`, `length`, `area`, `clip`, and the totals with `cut`, `kept` and `removed` ([Section Analysis past every body](#section-analysis-past-every-body-mitcad824)) |
| `compare_step` | `file`, `bodies`, `step_body` (name or index), `samples`, `fuzzy`, `max_deviation`, `max_relative`, `booleans_above` (mm, default 0: the volume booleans are left out when every point was sampled and none lies farther than this from the other side; of nearly coincident bodies they are slow, mitcad#2373) | `step_bodies`, `volume`, `step_volume`, `volume_only_mitcad`, `volume_only_step`, `relative_difference`, `max_deviation`, `mitcad_to_step` and `step_to_mitcad` {`max`, `rms`, `at`, `samples`} (exact distances of points sampled on one side's faces from the other side's faces, edges and vertices; each face's projection is set up once for all the points, so that lofted faces of hundreds of spans take seconds, not minutes, mitcad#2595), `bounds_difference`; with limits `pass` and `exceeded` |

- Units: mm, mm², mm³, g/cm³, kg, kg mm², radians. Density:
  `densities[uid]`, else the body's material (its own, else the nearest
  component default up the occurrence path that places it), else
  `density` for bodies without one. A body with none of these has no
  material (mitcad#1817): `material` null, `no_material` true, no
  `density`, `mass`, `inertia` or `principal_moments` (its volume, area,
  center and box as any body's), and the total then has no `mass`,
  `inertia` or `center_of_mass` but `no_material`, how many such entries
  it counts; the text answer says `no material` and `no mass`. Never
  steel unasked.

### Queries > Physical Properties' extent

The `properties` query places the bodies as the design places them and
also gives each body's overall size and its topology, and their totals
(`physical_extent.rs`):

- **Placed bodies** (mitcad#1110): a body counts once per occurrence that
  places it, as the [Center of Mass](commands-2.md#center-of-mass) query counts it.
  `bodies` has one entry per placement, in the document's order of the
  bodies and the assembly's order of the occurrences; the entry of a
  body of a component has `occurrence`, the path's name (`Arm:2`,
  `Frame:1/Arm:2`), and the root's bodies have none. Each entry's
  `center_of_mass`, `inertia` and `principal_axes` are in the design's
  coordinates, moved and turned by its occurrence (mass, volume, area and
  the principal moments do not change with a rigid placement), and its
  `material` and `density` are what the body has on that occurrence
  path: its own material, else the nearest component default up the
  path, else the root's, else none (`no_material`, no mass, mitcad#1817).
  Each body's properties are computed
  once per density. A body asked for in `bodies` and also in a component
  of `components` counts once per occurrence. The total adds every entry,
  so a component placed twice counts twice; over every body (neither
  `bodies` nor `components`, every body of a material) its `mass`,
  `volume` and `center_of_mass`
  are the `center_of_mass` query's. A body that no occurrence places (a
  component placed nowhere) has one entry, in its own coordinates; the
  `center_of_mass` query leaves it out.

Tests: `physical_properties_tests` (core/model-tests/analysis: two boxes,
one in a turned component, along the design's axes; the counts; a
component's bodies with its sub-component's; a component placed twice
and moved, an entry per occurrence with the total the `center_of_mass`
query's; an occurrence in a component with a default material), the
unit test of the turned inertia tensor in `physical_extent.rs`, `cli.analysis`
(`tools/cli/tests/analysis.json`, on the OCCT kernel), the Physical
Properties steps of `tools/ui-modify-test.sh` and
`tools/ui-windows-workflow-test.ps1`.

## Center of Mass

- **Display state**, as the Origin folder is ([Visibility and
  display](commands.md#visibility-and-display)): the commands recompute nothing, a
  project does not version them, and the design file keeps the marker in
  its display state, `"display": {"center_of_mass": {"visible": false}}`
  (left out without a marker). The `document` query's `display` has
  `center_of_mass` (`{"visible": bool}`) while there is a marker.

## How volumes and areas are computed

Every volume, area, centre of mass, mass and inertia a query gives comes
from one integration of the body's faces in the geometry facade (the
analysis library's `volume_properties` and `surface_properties`,
mitcad#140): the `bodies` and `instances` queries' `volume`, `area` and
`center`, `properties` (Physical Properties: `volume`, `area`, `mass`,
`center_of_mass`, `inertia`), `measure`'s `volume` and `area`,
`section`'s `area`, `interference`'s `volume`, the BOM's and the
reports' masses and volumes, the print estimates ([Print analysis](commands-2.md#print-analysis) and
the Make tab's), the design checks (`"volume"`, `"area"`) and the
imports' reports. So the same body gives the same value everywhere.
