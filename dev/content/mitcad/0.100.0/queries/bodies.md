{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "bodies",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/bodies.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/bodies.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `bodies` | `properties`, `volumes`, `versions`, `bbox`, `bbox_known` | `uid`, `name`, `component` (when not the root's), `visible`, `material`, `appearance`, `face_appearances` ([Appearances of faces](app-and-agents.md#appearances-of-faces)) (when set), `print_appearance` ([Print appearances](printing.md#print-appearances)) (when it has one), `kind` (`solid`, `sheet`: a surface body, faces or open shells without a closed solid, `mesh`, `empty`; for every body, by which the Browser draws a body's icon; none from a kernel that cannot tell), `mesh`: true for a mesh body ([Mesh bodies in surface operations](import-export.md#mesh-bodies-in-surface-operations)); with `"properties": true` also `volume`, `area`, `center`, `bbox` {`min`, `max`} (in the component's coordinates), `faces`, `edges` (counts); with `"volumes": true` only `volume` (cheaper); with `"versions": true` also `version`, the shape's version as 32 hexadecimal digits, which changes whenever the body's shape does (MCP's command results list the bodies a command changed); with `"bbox": true` also `bbox` without the other properties (the boxes in MCP's `changes`), measured beside each other, except for the bodies `bbox_known` names ({uid: version}) at their current versions (MCP's snapshot after a command measures only the bodies it added or changed) |

## Bindings: values from expressions

- **Queries.**
  - `bodies`: `appearance_expr`, `material_expr`, `visible_when` and
    `face_appearance_exprs` (`{face name: expression}`) when bound, with
    `dependencies` (the parameters the body's bindings use) and
    `warnings` (one line each, `appearance: there is no appearance Gloss
    Purple; the body has the default look`).
  - `timeline` and `feature`: `suppressed_when`, `dependencies` and,
    when the condition cannot be evaluated, `binding_warning`.
  - `components`: each occurrence of the tree has `visible_when`,
    `dependencies` and `warnings`.

## Names by formulas

- The `components` query's rows and the `bodies` query's rows have
  `name_formula`, `{"formula", "problem"}`, while the name has one:
  `problem` says why the name is not the formula's value now (null when
  it is), which Rename shows.

- Saved as `name_formulas` (`components` and `bodies`, formulas by uid;
  `core/model/src/file/mod.rs`); a design that has none saves none. The
  names are saved as they are, so a design opens with them. A script
  export names by the formulas after the parameters.

### Queries > Features that insert, move or join

- **`features`**: every feature that matches one of the picks, each once,
  in Timeline order (suppressed and rolled-back features too). A feature
  matches a pick when it is:
  - an **insertion** of the picked occurrence: the feature that made its
    component (a new-component operation, Component from Bodies), the base
    feature of a linked component, or the pattern whose copy the
    occurrence is;
  - a **Move/Copy** of the picked body (`move` with the body in `bodies`;
    shared by every occurrence of the body's component), or a Move/Copy
    (`move_occurrence`) or **Capture Position** of the picked occurrence;
  - a **joint** or **as-built joint** with either side on the picked
    occurrence or on an occurrence inside it, a joint with a side on the
    picked body's own geometry (a side without an occurrence), or a
    **rigid group** with the picked occurrence among its members.

## Preview

`preview` takes an `add_feature` or `edit_feature` command and evaluates
it on a copy of the document without committing it. An `add_feature`'s
`component` evaluates it in that component, as
`add_feature` would add it there; the active one when left out. The
result:

- `bodies`: all bodies at the marker after the command (`changed`: new or
  modified by it; a changed body with faces that keep the look of the body
  they came from also has `face_appearances`, as the `bodies` query's, on
  the previewed shape: [Faces keeping tool
  appearances](solid-features.md#faces-keeping-tool-appearances));
  `removed`: the bodies it removes; `warnings`: what a
  feature that succeeded built with caveats (the `status` stays `ok`).

### Preview > Several features in one preview

A `preview` of `add_feature` takes `more` (the
application's Fillet and Chamfer on the edges of several bodies, a
feature for each body): further definitions added after `def` in the same
copy of the document, each as its own `add_feature` would add it (into
`component` when given, the active component otherwise), and computed
together, so that the report's `bodies` mark every body the batch changes
and `preview_body_shape` gives each of them. Nothing is committed; OK adds
them as `add_feature` commands of their own, merged into one undo step
(`merge_undo`).

### Scripts > A preview's answer from mitcad-cli run

`mitcad-cli run <script> --preview <command.json> <answer.json>` evaluates
the `add_feature` or `edit_feature` command in `<command.json>` after the
script as a command panel previews it ([preview](#preview)), nothing
committed, and writes the preview's answer to `<answer.json>`: its
`status`, `bodies`, a pattern's `elements` and `element_points` and the
rest. The preview is cleared before `--save` and the report, which stay
as they are. A test reads there what a panel shows from the preview, such
as where a pattern's dots are ([Where a pattern's elements
are](solid-features.md#where-a-patterns-elements-are)), with the real kernel.

### Files and version history > Comparison of versions

| Field | Content |
|---|---|
| `identical`, `summary` | nothing differs; one line, `d3 20 mm -> 25 mm, +1 feature, 2 features modified` |
| `document` | field changes: `field`, `from`, `to` (null: not there), `text` |
| `parameters` | `kind` (`added`, `deleted`, `modified`), `name`, `renamed_from`, `owner`, `owner_name`, `from` and `to` (`expression`, `unit`, `value`, `text`, `comment`, `kind`, `owner`, `published`, `type`, `group` when the parameter is in one), `fields` (what differs; `form`: its form fields), `text` |
| `features` | in `to`'s order, deleted ones where they were: `kind` (also `moved`), `uid`, `name`, `type`, `from_index`, `to_index`, `moved`, `fields` (field changes), `values` (`slot`, `label`, `from_parameter`, `to_parameter`, `from`, `to` in mm or rad, `from_text`, `to_text`, `text`), `sketch` (`entities`, `constraints`, `dimensions`: `from`, `to` counts and `added`, `deleted`, `modified` ids; `moved`), `text` |
| `components`, `occurrences`, `bodies`, `groups`, `views`, `analyses`, `appearances`, `flat_patterns` | `kind`, `uid` (not for groups, views and analyses; the body's for Flat Patterns), `name`, `fields`, `text` |
| `cam` | left out when nothing of the CAM differs: `setups` (in `to`'s order, deleted ones where they were), `machines`, `nests`, `posts` and `holders`. Each change: the item's id (`cam_setup`, `cam_operation`, `cam_pattern` with one of its operations' ids, `cam_machine` with its name, `cam_tool` with its number, `cam_nest`, `cam_post`, `cam_holder`), `kind` (also `moved`), `name`, `moved`, `place` (`added after Pocket 1`), `fields` (`field`, `label`, `from`, `to`, `from_text`, `to_text`, `text`), `items` (a setup's operations and patterns, a machine's tools), `text` |
| `geometry` | with the geometry: `bodies` (those that differ: `kind`, `uid`, `name`, `volume` and `area` as `from`, `to`, `change`, `relative`, `text`), `volume`, `area` (sums), `errors` |

### Parameter commands and queries > A parameter's range tried on a copy

| Query | Fields | Result |
|---|---|---|
| `parameter_range` | `parameter` (name); optional `values` (1 to 50 numbers in mm, radians or plain numbers, as `set_parameter`'s `value`) or `steps` (2 to 50 values evenly from its min to its max, both included; 2 when neither is given), `time_limit_s` (1 to 600 seconds for all values together, default 30) | `parameter`; `current` (`value`, `text`, `body_count`, `bodies`, `failed_features`, `feature_warnings`); `values`, one per value: `value`, `text`, then `changed`, `body_count`, `body_count_change`, `bodies` (`uid`, `name`, `volume`, `bbox` {`min`, `max`}, and `volume_change` and `bbox_change` {`min`, `max`} against the same body at the current value, or `new`; `changed`), `removed_bodies` (`uid`, `name`), `failed_features` (`feature`, `name`, `error`, `new` when it does not fail at the current value), `new_warnings` (`feature`, `name`, `warning` as the feature gives it, `message` as a person reads it), `applied`, `applied_text` and `limited` when the limits held the parameter at another value; or `error` when `set_parameter` refused the value; or `timed_out`; `timing_ms` each; `timed_out`, `timing_ms` and `time_limit_s` of the whole query; changes nothing |

- `changed` is true when the body count differs, a body is new or gone,
  a volume differs by more than a millionth of it, a box corner moves
  more than 0.000 001 mm, a feature fails or stops failing, or a feature
  warns of something it does not warn of at the current value (a region found as two
  regions after a sketch change, `region r{…} found as r{…} + r{…} after
  a change in Sketch1`). Bodies are those at the timeline marker, in
  their component's coordinates, as the `bodies` query gives them;
  without measurements from the geometry kernel a body has no `volume`.

### Feature definitions > derive

- `bodies`: the bodies to copy, each once. The copies are the bodies
  `<derive>.b<j>` in the order listed, their faces named
  `<derive>:inst1(<name>)`.

#### Feature definitions > reference_faces, reference_edges > Reference Geometry in exported files

- The body is written with its name (`rename_body`) to STEP, IGES and BRep,
  its curves included, alone (`bodies`) and with the whole design.

### Editing curves in a 3D sketch > silhouette_curve

`silhouette_curve` makes the curves on faces where they turn
away from a direction (their normal is square to it), or, with an angle,
where their draft along it is that angle (an isocline). It is the natural
parting line of a body along its pull direction:

- `faces`: faces of bodies or surface bodies (`{"body", "face"}`), and
  `bodies`: whole bodies, every face of each. One of the two at least (`a
  silhouette curve needs faces or bodies`); a face or a body twice is
  refused. A mesh body has no surfaces and is refused. They are bodies of
  the feature's own component.

## Measurement objects

When the values are worked out:

- **Measured again only when changed.** The model keeps what each pair of
  picks gave, keyed by the picks as named, each picked body's shape
  version (the recompute's, which changes whenever the shape does: the
  `bodies` query's `version`), its component and placement, and each
  picked datum as placed. A command that changes none of these — a
  rename, a colour, a light bulb, a change to other bodies, an annotation
  hidden or shown — answers from what was kept; an undo back to a shape
  measured before as well. Failures are measured again each time. The
  last 256 kept are held, in memory only, or twice as many as there are
  annotations when that is more, so that every annotation's picks and
  plane's pick stay kept.

## Physical Properties

| Query | Fields | Result |
|---|---|---|
| `properties` | `bodies` (default all), `components` ([Placed bodies, boxes and topology](#placed-bodies-boxes-and-topology)), `density`, `densities` {uid: g/cm³}, `temperature` (`C` or `F`, the preferred unit when left out) | `bodies`, one entry per placement of a body: `uid`, `name`, `occurrence` (a body of a component), `material`, `density`, `no_material`: true when no material is set for it anywhere (the built-in default gives `material`, `density` and `mass`), `component`, `component_name` and `component_bodies` (the body's component, its name and its own body count; not for the root's bodies), `path` (the occurrence path by uids, `O1/O4`; not for the root's bodies), `part` (a placed part's body: its definition with the values and the body's index as text, the same for equal parts), `volume`, `area`, `mass`, `center_of_mass` (design coordinates), `inertia` (3 × 3, at the centre of mass, along the design's axes), `principal_moments`, `principal_axes`, `bbox` {`min`, `max`, `size`} along the design's axes, `faces`, `edges`, `vertices`, `material_properties` and `material_properties_by_units` (a body with a material, [Units, decimals and material values](#units-decimals-and-material-values)); `total`: `volume`, `area`, `mass`, `center_of_mass`, `inertia`, `bbox`, `faces`, `edges`, `vertices`; with `components` also `components`: `uid`, `name`, `occurrence`; `units`, and `decimals` and `thousands_separator` when the design sets them |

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

- `components`: components whose bodies count, those of their
  sub-components included, besides `bodies`. An entry is a component's
  uid or name (`"C2"`, `"Arm"`: every placement of it counts), or
  `{"component": …, "occurrence": …}` with either or both: `occurrence`
  (a path from the root by uids, `"O1/O4"`, or by names, `"Arm:1/Pin:2"`)
  takes the component only as placed there, the way the app's selection
  of a component in the view or the browser names it. The root component
  is the whole design. The answer then lists `components` (`uid`, `name`,
  and `occurrence`, the path's name, when one was given), which Physical
  Properties' window names in its title. An unknown component or
  occurrence, or an occurrence that places another component, is an
  error. With neither `bodies` nor `components`, every body counts, with
  all its placements.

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

| Query | Fields | Result |
|---|---|---|
| `center_of_mass` | | `center_of_mass` (mm, design coordinates; null without bodies of a material), `mass` (kg), `volume` (mm³, of the bodies counted), `bodies` (counted, one per placement), `without_material` (how many placements of bodies without a material were left out), `marker`: `{"visible": bool}`, or null without a marker |

### Section Analysis > The section query and the shapes

| Query | Fields | Result |
|---|---|---|
| `section` | `plane`, `bodies` (default all), `world` (default false) | `plane`, per body `edges`, `faces`, `length`, `area`, `holes` (the faces' inner loops: one for each opening or passage the plane passes through, so a ring is 1 face with 1 hole), `clip`, and the totals with `cut`, `kept` and `removed` ([Section Analysis past every body](#section-analysis-past-every-body)) |

## Draft analysis

A draft analysis is kept in the document as an [analysis](#analyses)
with `"type": "draft"` (default name `Draft1`, `Draft2`, …):

| Field | Value |
|---|---|
| `bodies` | body uids, at least one |
| `pull` | the pull direction: a plane's normal (an origin or construction plane, a planar face, a fixed plane) or a line's direction (an origin or construction axis, a straight edge, a sketch line, a fixed axis) as a [reference](core.md#references-to-geometry); `null` (the default): the design's +Z. A face or edge follows the model by its topological name (found again after a sketch change renames it, as features' references are), and the direction is taken where the reference is at the marker |
| `occurrence` | the pull reference's occurrence, a path from the root (`"O1/O3"`), as a section's `occurrence`: a component's face, edge or datum is moved through it into design coordinates; left out for the root, or inferred when the component is placed once. Assembly moves rewrite it as a section's |
| `flip` | the pull reversed (default false; written only when true) |
| `angle` | the least draft a face needs, degrees, from 0 to less than 90 (default 1) |
| `refinement` | how finely the bodies are meshed, as an export's: `"low"` (0.1 mm, 30 degrees), `"medium"` (0.03 mm, 15 degrees; the default, not written, and what an analysis of an older design has), `"high"` (0.01 mm, 8 degrees), or `{"deviation", "angle"}`: the largest distance between a triangle and the surface (mm, 0.0001 to 100) and the largest angle between neighboring triangles (radians, 0.5 to 90 degrees); the one left out is medium's. An export's `max_edge` and `face_triangles` are refused |

| Query | Fields | Result |
|---|---|---|
| `draft_analysis` | `bodies` (all at the marker when empty or left out), `pull`, `occurrence`, `flip`, `angle` (1), `refinement` (`"medium"`) as above, `deviation` (mm; replaces the refinement's surface deviation), `triangles` (true; false: the areas only) | `pull` (unit, design coordinates), `angle`, `bodies`: [{`body`, `name`, `area`, `positive_area`, `under_area`, `negative_area` (mm²), `positive_share`, `under_share`, `negative_share` (0 to 1), `triangles`: {`positive`, `under`, `negative`: [[x, y, z, x, y, z, x, y, z], …]}, `triangle_faces`: {`positive`, `under`, `negative`: [the face each triangle lies on, by its place among the body's faces, …]}, `mesh` (true for a mesh body, whose one face has every triangle; else left out)}], and `area`, the three areas and the three shares of all of them |

## Minimum radius analysis

A minimum radius analysis is kept in the document as an
[analysis](#analyses) with `"type": "min_radius"` (default name
`MinRadius1`, `MinRadius2`, …):

| Field | Value |
|---|---|
| `bodies` | body uids whose every face is analysed (default none; always written) |
| `faces` | face references (`{"body", "face"}`) of any body, analysed besides `bodies`' faces; a face of a body in `bodies` adds nothing. Faces are named by their topological names, as a Point Cloud Deviation's |
| `limit` | mm, greater than 0: the faces whose smallest radius is under it are marked; left out: none is |

| Query | Fields | Result |
|---|---|---|
| `min_radius_analysis` | `bodies`, `faces` as above (every body at the marker but a [reference wing](solid-features.md#wing-structure-ribs-and-spars) when both are empty or left out), `limit` (mm; none when left out), `deviation` (mm, the marked faces' mesh; the 3MF export's 0.03 when left out), `triangles` (true; false: the numbers only) | `smallest` (mm, the smallest radius of all, null when no face bends), `at` (where it is, design coordinates), `body`, `body_name`, `face` (its face's name), `limit`, `under_count` and `under_area` (the faces under the limit, their exact area in mm²), `bodies`: [{`body`, `name`, `faces` (how many were analysed), `smallest`, `at`, `face`, `under_count`, `under_faces` (their names), `under_area`, `triangles`: the marked faces' triangles [[x, y, z, x, y, z, x, y, z], …]}] |

## Surface quality analyses

Zebra, Curvature Map, Isocurve Analysis and Environment Map: how smoothly
faces join and how their surfaces bend. They are analyses only: no body,
feature or export changes. Each is kept in the document as an
[analysis](#analyses) and works on `bodies` (all their faces) and on
`faces` of other bodies (face references, `{"body": "F2.b0", "face":
"F2:top"}`, which follow the model by their topological names); one of
the two is needed, and a body picked whole takes in its faces.

| Type (default names) | Field | Value |
|---|---|---|
| all | `bodies` | body uids analysed whole (default none; always written) |
| all | `faces` | face references of other bodies (default none; written when there are any) |
| `zebra` (`Zebra1`, …) | `direction` | where the stripes come from: a plane's normal or a line's direction as Draft Analysis' `pull`; `null` (the default): the design's +Z |
| | `occurrence` | the direction reference's occurrence, as Draft Analysis' |
| | `stripes` | stripes over the half turn from the direction to its reverse, 2 to 200 (default 12): their density |
| | `width` | the dark share of each stripe, more than 0 and less than 1 (default 0.5) |
| `curvature` (`Curvature1`, …) | `kind` | `gaussian` (the default; 1/mm²), `mean`, `maximum` or `minimum` (the larger or smaller principal curvature; 1/mm) |
| | `limit` | the colors' full strength at this value either way, more than 0; left out: the largest magnitude found |
| `isocurve` (`Isocurves1`, …) | `count` | u and v curves per face each, 1 to 100 (default 10): their density |
| | `curvature` | each curve colored by the normal curvature along it (default false; written only when true) |
| | `limit` | with `curvature`, as a Curvature Map's (1/mm) |
| `environment` (`Environment1`, …) | `image` | a picture file reflected in the faces; left out: the application's studio picture; an empty name is refused |

| Query | Fields | Result |
|---|---|---|
| `surface_analysis` | `analysis` (a definition as above with its `type`; a kept one as the `analyses` query lists it, its `name`, `visible`, `error` and `stripe_direction` left), `deviation` (mm; the 3MF export's 0.03 when left out), `geometry` (true; false: the numbers only) | `type`, and per type: **zebra** `direction` (unit), `stripes`, `width`, `bodies`: [{`body`, `name`, `faces` (count), `triangles`: {`dark`, `light`: [[x, y, z × 3], …]}, `dark_area`, `light_area` (mm²), `dark_triangles`, `light_triangles`}], and the four totals; **curvature** `kind`, `unit` (`1/mm^2` or `1/mm`), `limit` (given, else the largest magnitude), `automatic`, `bodies`: [{`body`, `name`, `faces`, `triangles`, `mesh`: {`positions` (x, y, z after each other), `indices` (three per triangle), `values` (per vertex, null for none)}, `min`, `min_at`, `max`, `max_at`}], `triangles`, `min`, `min_at`, `max`, `max_at`; **isocurve** `count`, `curvature`, `bodies`: [{`body`, `name`, `count` (curves), `points`, `curves`: [{`face` (its index among those analysed), `along` (`u` or `v`), `at` (0 to 1), `points`, `normals` (flat), `curvatures` (1/mm, null for none)}], `min`, `min_at`, `max`, `max_at`}], `curves`, `points`, the extremes, and with `curvature` `limit` and `automatic`; **environment** `image`, `bodies`: [{`body`, `name`, `faces`, `triangles`, `mesh`: {`positions`, `normals`, `indices`}}], `triangles` |

## Accessibility analysis

An accessibility analysis is kept in the document as an
[analysis](#analyses) with `"type": "accessibility"` (default name
`Accessibility1`, `Accessibility2`, …):

| Field | Value |
|---|---|
| `bodies` | body uids, at least one, each where Print Analysis places it |
| `method` | `direction` (the default) or `plane` |
| `direction` | towards the tool, as a [draft analysis](#draft-analysis)' `pull`; left out: +Z. Not with the plane method |
| `plane` | the plane method's plane (needed there; not with the direction method) |
| `occurrence` | the direction's or plane's occurrence, as a section's |
| `flip` | the direction reversed; not with the plane method |
| `tool_radius` | mm, 0 or more (default 0: a ray) |
| `obstacles` | picks `{"body"}` (its every placement), `{"body", "occurrence"}` or `{"occurrence"}` (every body it places, without a [reference wing](solid-features.md#wing-structure-ribs-and-spars) where there is another; `""` all); empty: only the analysed bodies; left out: every shown body but a reference wing |

| Query | Fields | Result |
|---|---|---|
| `accessibility_analysis` | `bodies` (all at the marker when empty or left out), `method`, `direction`, `plane`, `occurrence`, `flip`, `tool_radius` (0), `obstacles` (every shown body when left out or null) as above, `deviation` (mm; the 3MF export's 0.03 when left out), `triangles` (true; false: the numbers and faces only) | `direction` (unit, design coordinates) or `plane` {`origin`, `normal`}, `method`, `tool_radius`, `obstacles` (how many placed bodies are in the way), `bodies`: [{`body`, `name`, `area`, `accessible_area`, `partial_area`, `inaccessible_area` (mm²), `accessible_share`, `partial_share`, `inaccessible_share` (0 to 1), `reached_area`, `reached_share`, `faces`: [{`face` (its topological name; null for a mesh body), `index` (in the kernel's order), `class`, `area`, `reached_share`, `min`, `max` (the box around it, design coordinates)}], `triangles`: {`accessible`, `partial`, `inaccessible`: [[x, y, z, x, y, z, x, y, z], …] (each face's triangles in its face's class)}}], and `area`, the three classes' areas and shares, `reached_area` and `reached_share` of all of them |

## Thickness analysis

A thickness analysis is kept in the document as an [analysis](#analyses)
with `"type": "thickness"` (default name `Thickness1`, `Thickness2`, …):

| Field | Value |
|---|---|
| `bodies` | body uids whose every face is analysed; at least one |
| `minimum` | mm, greater than 0: walls thinner than it are marked; left out: the Plastic Rules' `min_thickness` (with `rules`), else 0.8 mm (Print Analysis' minimum wall) |
| `maximum` | mm, greater than the minimum: walls thicker than it are marked; left out: the Plastic Rules' `max_thickness` (with `rules`, when above the minimum), else none |
| `rules` | true (the default, left out of the file): limits left out are the design's [Plastic Rules](holes-machine-elements.md#plastic_rule)'; false: their defaults |
| `scale` | `found` (the default, left out): the colours from the thinnest wall found to the thickest; `limits`: from the minimum to the maximum (to the thickest found without a maximum) |

| Query | Fields | Result |
|---|---|---|
| `thickness_analysis` | `bodies` (every body at the marker when empty or left out), `minimum`, `maximum`, `rules`, `scale` as above, `deviation` (mm, the mesh; the 3MF export's 0.03 when left out), `triangles` (true; false: the numbers only) | `minimum`, `minimum_from`, `maximum` (null for none), `maximum_from`, `scale`, `low` and `high` (the colour scale's ends, mm), `thinnest` (mm) with `thinnest_at` (the sample point), `thinnest_to` (the other side), `thinnest_body` and `thinnest_body_name`, `thickest` likewise, `area` (mm²), `thin_area` and `thin_regions` (the walls under the minimum: their area and connected groups), `thick_area` and `thick_regions` (over the maximum; 0 without one), `bodies`: [{`body`, `name`, `area`, `thinnest`, `thinnest_at`, `thinnest_to`, `thickest`, `thickest_at`, `thickest_to`, `thin_area`, `thin_regions`, `thin_pieces`, `thick_area`, `thick_regions`, `thick_pieces`, `pieces` (their count), `mesh`: {`positions`: 9 numbers per piece, `values`: each piece's wall in mm, null where its ray met no other side}, `thin`: the walls under the minimum [[x, y, z, x, y, z, x, y, z], …]}] |

## Symmetry Check

A symmetry check is kept in the document as an [analysis](#analyses) with
`"type": "symmetry"` (default name `Symmetry1`, `Symmetry2`, …):

| Field | Value |
|---|---|
| `bodies` | solid body uids, at least one, each once; kept as given, so bodies made or shown later are not added |
| `mode` | how the infinite plane of symmetry is given (default `reference`): `reference`, one origin plane, construction plane or planar face (its own plane) or fixed plane; `faces`, two planar faces parallel within the model's angular precision (whatever the tolerance), their unit normals turned the same way and added, the plane through the middle of the faces' area centroids (exactly parallel faces: their mid-plane; coplanar faces: their common plane); `points`, two points (vertices, construction points, sketch points, fixed points), the plane through their middle square to the line joining them |
| `references` | the mode's [references](core.md#references-to-geometry): one, or two (both kept); they may lie outside the checked bodies and follow the model by their topological names |
| `occurrences` | each reference's occurrence, a path from the root (`"O1/O3"`) or `null`, as a section's `occurrence`; left out when none has one. Assembly moves rewrite them as a section's |
| `tolerance` | mm, at least 0.0001 and finite (default 0.01) |

| Query | Fields | Result |
|---|---|---|
| `symmetry_check` | `bodies` (every solid body at the marker but a [reference wing](solid-features.md#wing-structure-ribs-and-spars) when empty or left out), `mode`, `references`, `occurrences`, `tolerance` as above, `deviation` (mm; the 3MF export's 0.03 when left out), `triangles` (true; false: the faces and areas only) | `plane` {`origin`, `normal`}, `tolerance`, `bodies`: [{`body`, `name`, `faces`: [{`face` (its name, or null), `class`, `area`}], `area`, `symmetric_area`, `asymmetric_area`, `unique_area` (mm²), `symmetric_share`, `asymmetric_share`, `unique_share` (0 to 1), `symmetric` (every face `symmetric`), `triangles`: {`symmetric`, `asymmetric`, `unique`: [[x, y, z, x, y, z, x, y, z], …]}}], and `area`, the three areas and shares of all the bodies together (weighted by their areas) and `symmetric` (every body's) |

## Interference

| Query | Fields | Result |
|---|---|---|
| `interference` | `bodies` (default all; each a body uid, every placement of the body, or `{"body", "occurrence"}`, the body where that occurrence path places it, by ids or names), or `name` (a kept interference check: its bodies, all when it has none), `min_volume` (mm³, default 1e-6), `threads` (whether mating threads are recognised, [Interference of threaded joints](#interference-of-threaded-joints); left out: as the kept check has it, else true), `motion` with its own fields (checked while the design moves: [Interference over a motion](#interference-over-a-motion)) | `bodies` (count of the placements checked), `pairs`: `a`, `b` (body uids), `names`, `volume`, and where a component places either body `occurrences` (the two paths by ids, `""` for a root body) and `occurrence_names` (the same by names), and unless `threads` is false `kind`, `excused_volume`, `remaining_volume` and, where there are any, `threads` and `diagnostics`; `accepted`, only when the design has [accepted overlaps](#accepted-overlaps); `uncomputed` (the same fields without `volume`), only when there are [pairs whose overlap could not be computed](assemblies.md#pairs-without-a-computed-overlap); `warning` (text for an agent) when there are such pairs, or when no `bodies` were given and the design's bodies make more than 1000 pairs |

What the check takes:

- no `bodies`: every placement of every body at the marker, each where it
  is placed (a machined occurrence's pieces in place of the bodies they
  stand for);

A placement given twice (also once by its uid and once at an occurrence)
is checked once; a kept check refuses such a list ("lists a body more than
once"). `bodies` in the answer counts the placements checked. Each pair
keeps `a`, `b` (body uids), `names` and `volume`; where a component places
either body it adds `occurrences` and `occurrence_names`, which tell two
placements of one body apart; a design with only root bodies has neither.
Where one rigid motion places every body checked (a design whose bodies
are all in one placed component, or all in the root) the bodies are
checked where they are made, without moved copies.

- **The whole design.** An `interference` query without `bodies` over more
  than 1000 pairs (about 45 bodies; about 100 bodies, 4950 pairs, took 159 s)
  answers with `warning`, which names the bodies and pairs
  checked and asks for `bodies` next time; the check itself is the same
  (`interference_warning`).

### Interference > Kept interference checks

An interference check is the `interference` query's check kept as an
[analysis](#analyses), so that the same check runs again while the design
changes: `"type": "interference"` (default names `Interference1`,
`Interference2`, …) with `bodies`, the bodies checked against each other
(uids, each once; a body picked at an occurrence as `{"body",
"occurrence"}` by ids). Without `bodies` (left out or empty) it checks
every body at the timeline marker when it runs, so bodies added after it
was kept are checked too. `"threads": false` keeps it without the
recognition of [mating
threads](#interference-of-threaded-joints); left out, as in the
checks kept before it was there, they are recognised. It changes no body
and no feature.

The `interference` query with `name` runs a kept check on its bodies and
answers as for `bodies` given; with both `name` and `bodies` it is refused,
as is a name that is no interference check. Other fields of the
definition, and a body listed twice, are refused in commands and in
design files. `add_analysis` and `edit_analysis` refuse a body that is not
there at the marker. While a kept check's body is gone (deleted, or past
the marker) the `analyses` query gives its `error` in words without the
body's id ("one of its bodies is not in the design at the timeline
marker: edit the check to choose its bodies again", "2 of its bodies …"),
the query by its name is refused with the same words, and the check stays
until it is edited or the body comes back (an undo). A body kept with its
occurrence counts as gone, with the same words and in the same count,
while that occurrence no longer places the body's component (deleted, or
placing another component since). Moving an occurrence into another
component (`reparent_occurrence`) takes the paths through it along.

## Continuity analysis

| Query | Fields | Result |
|---|---|---|
| `edge_continuity` | `bodies`, `samples`, `gap`, `angle`, `curvature` (below) | the settings, `edges`, `counts` and `worst` (below) |

| Field | Value |
|---|---|
| `bodies` | at least one: `body` (uid), `occurrence` (the path from the root that places it, by ids or names; left out, its only placement, none in the root), `edges` (edge names) and `faces` (face names: every edge of each, once); neither: every edge of the body |
| `samples` | samples along each edge, 1 to 1000 (16): the points are one more |
| `gap` | mm, 0 or more (0.01) |
| `angle` | degrees, from 0 to less than 90 (0.1) |
| `curvature` | percent, 0 or more (2) |

## Check geometry

| Query | Fields | Result |
|---|---|---|
| `check_geometry` | `bodies`, `gap`, `small`, `intersections` (below) | the limits, `bodies`, `findings`, `counts`, `unlisted` and `gaps_between` (below) |

| Field | Value |
|---|---|
| `bodies` | at least one: a uid or name, or `{"body", "occurrence"}` for one placement (the path from the root, by ids or names) |
| `gap` | mm, 0 or more (1): free edges this far apart are a candidate gap; 0 looks for touching ones |
| `small` | mm, 0 or more (0.01): edges shorter and faces narrower are small; 0 looks for none |
| `intersections` | whether faces are checked for crossing each other (true), the slowest part |

Result: the limits; `bodies` (each `body`, `name`, `occurrence` when
placed by one, `kind` `solid` or `surface`, `valid` (the kernel's
checker), `intersections_failed` (only when the crossing check could not
finish), `faces`, `edges`, `vertices`, `counts` (every finding found per
kind, also those not listed) and `listed`); `findings` (by body, then by
kind in the table's order; at most 200 of a kind per body): `body`,
`name`, `occurrence`, `kind`, `severity`, `part`, the `faces`, `edges`
and `vertices` it is about by name (free edges have none), `opening` (an
opening's name as Patch's `opening` takes it, `{"faces": [...], "index":
k}`, the index left out when 0), the measures above, `detail`, `unnamed`
(what it is about without a name), `at` (a point of it), `min` and `max`
(its box) and `places` (as a notice's, in the body's coordinates: its
faces, edges and vertices by name, an opening's loop as an edge named by
the opening, a free edge as an edge named `{"at": [x, y, z], "opening":
{...}}` as the application names a single free edge, a gap's `segment`
between its closest points, a `point` where something has no name);
`counts` (the findings listed per severity), `unlisted` and
`gaps_between`. Points and
boxes are in design coordinates. A body that is not there, a mesh body
("bodies[0] is a mesh body: it has no exact faces to check"), an empty
`bodies`, limits out of range and unknown fields are refused. The
application runs it as a model job with its Cancel; so do live MCP
clients (`core/mcp/src/query_jobs.rs`).

## Mass property overrides

- **What counts.** For a body at a placement, the outermost occurrence
  or component override on its path within what is measured (an
  occurrence's own before its definition's), which stands for its whole
  subtree once; else the body's at that placement, else the body's
  (`Document::applied_mass_override`). What is measured: the whole design
  counts every override; `components` count the component's own and
  those below it; `bodies` count only the body's own (a child keeps its
  values for separate inspection). A body asked for and in a component
  asked for counts as the component measures it.

- **Linked designs.** The overrides of a linked design count here, at any
  depth (`core/model/src/document/linked_masses.rs`): its
  own and those that the designs it links give it. They stand for the
  body, component or occurrence here that the link made for theirs, and
  the linked component takes those of the one component its design
  stands for. An override of this design for the same target counts
  before them, and `restore_mass_properties` takes only that one away:
  the linked design's counts again, as it is now. They are never written
  into `mass_overrides` of this design. A design linked without its
  components (a library part, a part with options) has the override of a
  component inside it for the bodies that came in through that component:
  `target` is the linked component with these `bodies`. Given centers and
  moments lie where the linked design places them. An override of a
  component counts only where the whole component came in (`parts`), and
  one part of a library design of several parts takes only its bodies'.
  The link takes them at insert and with each changed file
  ([Materials of inserted
  components](linked-designs.md#materials-of-inserted-components)).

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

## Surface type analysis

It is kept in the document as an [analysis](#analyses) with
`"type": "surface_type"` (default name `SurfaceType1`, `SurfaceType2`,
…), on `bodies` and on `faces` of other bodies as the [surface quality
analyses](#surface-quality-analyses) are, with no settings of its own:

```json
{"type": "surface_type", "bodies": ["F2.b0"], "faces": [{"body": "F4.b0", "face": "F4:side"}]}
```

| Field | Value |
|---|---|
| `bodies` | body uids analysed whole (default none; always written) |
| `faces` | face references of other bodies (default none; written when there are any) |

| Query | Fields | Result |
|---|---|---|
| `surface_type_analysis` | `bodies` (all at the marker but a [reference wing](solid-features.md#wing-structure-ribs-and-spars) when empty and no `faces`), `faces`, `deviation` (mm; the 3MF export's 0.03 when left out), `triangles` (true; false: the numbers only) | `bodies`: [{`body`, `name`, `faces`, `area` (mm²), `classes`: [{`class`, `faces`, `spline_faces`, `area`, `share` (0 to 1)}, … all seven in the order above], `triangles`: {class: [[x, y, z, x, y, z, x, y, z], …], one list per class}}], and `faces`, `area` and `classes` of all of them |

## Interference over a motion

| With a motion | Fields | Result |
|---|---|---|
| `interference` | `motion`: `{"study": name}`, or `{"joint": uid or name, "motion": "rx" \| "ry" \| "rz" \| "tx" \| "ty" \| "tz" (default: its first free one), "occurrence": a flexible occurrence's path, "from", "to"}` (mm or radians, or expressions; default: the joint's limits); `clearance` (mm, default 0: collisions only); `steps` (1 to 10 000, at least 48 are used: how many equal steps the search begins with; it does not change what is found); `time_limit` (s, default none); and `bodies`, `name`, `threads` and `min_volume` as [without a motion](#interference) | `bodies` (count), `motion`, `clearance`, `clear`, `pairs`, `overlapping`, `accepted`, `touching`, `unchecked`, `least`, `checked`, `of`, `positions`, `stopped`, `check` (below) |

**Kept in the document.** `add_analysis` takes `motion` (the joint by its
uid), `clearance` and `checked` beside `bodies` and `threads` of a [kept
check](#kept-interference-checks); the query's `check` is
such a definition, ready to be kept (one kept without `checked` has no
`changed`, below). The `interference` query by `name` runs
it over its motion again. `checked` holds the state of the design it was run
on, and the `analyses` query then has `changed`: whether the bodies, the
components' places and whether they are grounded, the
motion or what moves with it differ from that state. Moving the checked
joint itself is no change, nor is saving the design and opening it again; a
design opened and not recomputed yet says `false`. For a check in one flexible `occurrence` it is
the joint in that occurrence that is no change; moving it in its own component, which moves
the component's other occurrences, is one. A check whose joint or study
is gone has its `error` in words.
A check over a whole turn without limits is kept
with where the turn began, `start` in its `motion` (the query's `check` has
it, `add_analysis` and `edit_analysis` write it where it is missing), so it
goes over the same range again wherever the joint is driven.
Making an occurrence flexible or rigid is a change, and so is moving a free
part or a free joint of a flexible occurrence that the check does not move
itself. Moved by a drag, the checked joint is no change either, when the
parts it moves are held to something grounded or to the design's own
geometry.

## Manufacturing check

| Field | Meaning |
|---|---|
| `bodies` | The bodies whose components to check, by uid; left out or empty: every visible solid body. A component is checked once however often it is placed, with only its bodies of the list. |
| `method` | Checks every component as if it were made so (`Sheet Metal`, `Milling`, `3D Printing`, `Injection Molding`, …); the design keeps its methods. |
| `limits` | The caller's own limits by their keys (below), in place of what the design or the defaults give: mm, degrees, a ratio or a whole number. |
| `pull`, `occurrence`, `flip` | A mold's pull direction, as [Draft analysis](#draft-analysis) takes it; without it the component's X, Y or Z axis with the fewest undercuts, which a note says. |
| `project` | A project's folder, for its tool libraries. |
| `name` | A kept check by its name, in place of `bodies`, `limits` and the pull. |
| `check` | `false`: the components with their methods and limits and what is known of those that did not change; nothing is worked out, the others are `waiting`. |

The answer: `problems` and `warnings` (their numbers over all components),
`components` (those with the most problems first, then warnings) and
`left_out` (`component` or `body`, `name` and `why`: `purchased`, also for
a reference component, or `not_solid`). While a listed body or the pull is
not there at the marker the answer is `{"error": …}`, in words. A
component has:

| Field | Meaning |
|---|---|
| `component`, `name`, `bodies` | Which one, and its bodies checked. |
| `method`, `method_from`, `method_text` | The method; `query`, `chosen` (its property), `automatic` or `none`; and as the interface shows it (`Milling (automatic)`). |
| `status` | `findings`, `no_problems`, `choose_method` (none is worked out), `not_checked` (there is no check for the method), `waiting`, or `failed` with `error`. |
| `limits` | Each limit of the method: `key`, `label`, `unit` (`length`, `angle`, `number`, `count`), `value` (null: not checked), `source`, `from` (the rules', printer's or machine's name), and what it is without the caller's own: `default`, `default_source`. |
| `findings` | What is wrong, each with `kind`, `title`, `level`, `message`, `advice`, `measured`, `needed`, `measure` (what the two are: `length`, `angle`, `area`, `count`), `body`, `places` (faces by their [topological names](core.md#references-to-geometry), or the body) and the box round the place in the design, `min` and `max`. |
| `problems`, `warnings`, `notes` | Their numbers, and what else is worth saying in words. |
| `pull` | A molded component's `direction` and `from` (`given`, `automatic`). |
| `unchanged` | True when nothing it depends on changed since it was checked last: the answer is the kept one. |

**Kept in the document** as an analysis (`add_analysis`, `edit_analysis`)
of type `manufacturing` with `bodies`, `limits`, `pull`, `occurrence` and
`flip`, each as above and each optional:

```json
{"cmd": "add_analysis", "def": {"type": "manufacturing", "bodies": ["F3.b0"], "limits": {"hole_to_bend": 5}}}
```

## Accepted overlaps

A check without `bodies` lists all of them; one of chosen bodies those
whose two bodies are both checked. `accepted` is there only when there is
something to list: a design that accepts none is answered, and written, as
before. A pair whose depth or place could not be measured stays in `pairs`,
with that in its `diagnostics`.

## Silhouette Curve from a draft analysis

| Query | Fields | Result |
|---|---|---|
| `draft_silhouette` | `bodies` (at least one), `pull`, `occurrence`, `flip`, as a draft analysis has them | `left_out`: the bodies that are no solids, such as mesh bodies, and either `component` and `definition`, or `reason` |

### Feature definitions > Assembly scope for Extrude Cut

**Exclusions are no references.** An occurrence in `excluded` or a body in
`excluded_bodies` names what the cut leaves alone, so it makes the cut a
dependent of no feature that builds that occurrence's bodies or that body:
the `dependents` query does not list the cut for them, `delete_feature`
deletes them without refusing, `delete_feature` with `"dependents": true`
does not take the cut along, and they may be suppressed or moved after the
cut. An exclusion of an occurrence that is not placed yet at the cut or
is not in the design (designs saved from Edit in Place by earlier versions
may name the assembly that was around them), or of a body that is not there at the cut, leaves nothing alone there and
does not fail it. When a delete (`delete_feature`, `delete_occurrence`,
`build_remove`) takes the excluded occurrence or body out of the design,
or the feature that made the body, the exclusion is dropped from the
scope: the cut keeps working, and the command's result has an `info`
notice about the cut (`target`: its uid) for each exclusion dropped. Undo
restores it. The real references keep their dependencies: an explicit
scope's `included` components, `participants`, `object_links`, the
profile's sketch and its projections, and planes on another component's
geometry. The cut scope is the only stored list of what something leaves
out: `combine` (its tools and `tool_links`), `split_body` (its tools and
`tool_links`), the moves (the bodies and occurrences they move), the
patterns (their objects) and Section Analysis (its plane's and axis'
occurrences) name only what they use, so what they name stays a
reference; the `interference` query's `bodies` are a query's input, not
stored in the design.

#### Feature definitions > Patterns > pattern_at_points

The preview adds `anchor`, `{"point": [x, y, z], "world": [x, y, z],
"mode", "policy"}` (the point in the feature's coordinates, `world` in
the context occurrence's; `mode` `automatic` or `selected`; `policy`
`component_origins`, `hole_placements`, `thread_faces`, `source_bounds`
or `selected_point`), and the patterns' `elements` (identity first).
`instances` (`[{body, occurrence, transform, visible}]`) lists the added
occurrence and body pairs with their 4×4 world transforms by rows;
`removed_instances` (`[{body, occurrence}]`) the pairs an edit's preview
removes; unchanged shared body ids stay in `bodies`.

### Feature definitions > move

- `bodies`: the bodies to move, of the feature's component. May be empty
  (or left out) when `curves` has curves; without curves at least one
  body is needed.

#### Feature definitions > move > Moved feature curves

A `move` takes `curves` beside `bodies`: the uids of earlier features of
its component that make a 3D curve (a Helix Curve, an Intersection
Curve, an Isoparametric Curve, a Blend Curve, a Reference Edges, a
cosmetic weld). The curves are moved by the same transform (any motion)
and are the move's own curve, as a curve feature's: later features take
it as `{"feature": "<move>"}` (a Pipe's path, a projection), its pieces
named `<move>:curve1`, … in the listed curves' order, and the move makes
a curve (a light bulb, the `feature_curves` query). Without `copy`, the
`feature_curves` query does not list a curve the move moved (while the
move is before the marker and evaluates), so the view draws it only
where the move put it; with `copy` both are listed. A feature that names
the original curve takes it where it was. Refused: a feature that makes
no curve (`one of the curves to move is a feature that makes no curve:
…`), a curve listed twice; a curve of another component fails the
feature, as a path of one does.

### Feature definitions > align

- `bodies`: the bodies to move.

### Feature definitions > scale

- `bodies`: the bodies to scale.

##### Feature definitions > combine > A Combine Cut across the components of an assembly > A Combine Cut of Target Bodies picked one by one

An explicit `cut_scope` may name the bodies it cuts: `bodies`, beside
`included`, each `{"component", "occurrence", "body"}` where it was
picked. Of the included occurrences only these bodies are cut, so one
cutter (one or more tools, united; a closed Form, a loft, a sweep, an
imported solid) cuts several bodies at once: folded sheets at any angle
and ordinary solids, in one component or in several occurrences:

```json
{"type": "combine", "tools": ["F9.b0"], "operation": "cut",
 "sheet_walls": "square",
 "cut_scope": {"context": {"component": "C0", "occurrence": ""},
   "targets": {"type": "explicit",
     "included": [{"component": "C1", "occurrence": "O1"},
                  {"component": "C3", "occurrence": "O3"},
                  {"component": "C0", "occurrence": ""}],
     "bodies": [{"component": "C1", "occurrence": "O1", "body": "F3.b0"},
                {"component": "C3", "occurrence": "O3", "body": "F8.b0"},
                {"component": "C0", "occurrence": "", "body": "F5.b0"}]}}}
```

- **Where each body is cut** is as for the scope's components: a body of a
  component placed once in its definition, one of a linked component or of
  a component placed more than once at the picked occurrence only
  (machined; its other occurrences and its design stay as they are), a
  body of the Combine's own component in its definition at the context
  occurrence (its bodies are named there). A body the tools reach that is
  not named, the tool bodies and every other occurrence keep their
  geometry. On a machined occurrence a named definition body stands for
  the pieces an earlier assembly cut shows in its place.

- **Walls.** `sheet_walls` as for any Combine cut: with `square` each
  sheet's walls are square to its own faces and it keeps its Flat Pattern;
  a body that is no sheet metal gets the ordinary Boolean cut in either
  mode.

- **A body the tools miss** is left as it is and said, as a one-body
  Combine's unchanged target is (a remark, not a failure): "The tools
  remove no material from one of the target bodies, so it is unchanged."
  (some of them / all of them, in the same words).

- **A failing target fails the whole cut** before anything changes: the
  preview's `cut_targets` row of its occurrence is not eligible and gives
  the reason, and no other target is cut. A named body that is gone fails
  it: "A target body is no longer there: an earlier change removed it or
  moved it to another component. Pick the target bodies again."; a mesh
  body with its refusal. The cut's error names the failing target's
  occurrence first, as its row does: "Root / Bracket:1: A target body is
  no longer there: …", so that a panel without the rows (Combine's Target
  Bodies) still says which target it is.

- **Refused, in words:** a body named twice (`a target body is listed more
  than once`), one whose occurrence is not in `included` (`a target body
  lies in a component the cut does not include`), one also in
  `excluded_bodies` (`a target body is also left out of the cut`), and a
  tool among them (`a body cannot be both a target body and a tool body`).

- **Kept** through saving and opening, copies (the bodies mapped as the
  excluded ones are), Save Component as Design (with their occurrences)
  and moves of occurrences and features. An Extrude, a Revolve or a Hole
  may take `bodies` too; their panels do not write it.

### Feature definitions > remove_body

- `bodies`: the bodies to remove, each listed once.

### Feature definitions > bounding_solid

- `bodies`: the bodies it holds, each listed once, all of the feature's
  component; empty or left out: every body of the feature's component at
  its point of the timeline (an earlier bounding solid too).

### Feature definitions > envelope

- `bodies`: only these bodies of that component (each listed once).

- `geometry` (`box` only): faces, edges, vertices, sketch curves and points
  of that component, alone or with `bodies`
  ([Envelope's box shape](#envelopes-box-shape)).

- **The new body** is named after the feature (`Envelope1`) unless that
  name is taken, takes the appearance of the first source body that has
  one when the feature is added (the listed bodies in order, else the
  component's own bodies before its occurrences'; a copy's appearance is
  found through its source), and is marked `"envelope": true` in the
  `bodies` query. The feature's information (`infos`) tells the detail
  size, the faces and the grid (`detail size 20 mm: 10 faces wrapped on
  27 × 27 × 27 cells of 10 mm`).

#### Feature definitions > envelope > Envelope's box shape

With `shape` `box` the envelope is the smallest box holding its source
(the same `occurrence` and `bodies`) instead of the wrapped skin.

- **`geometry`**: what the box holds beside the listed `bodies`, or alone
  (then no body is held whole). A list of a body's faces, edges and
  vertices (`{"body", "face"}`, `{"body", "edge"}`, `{"body", "vertex"}`),
  a sketch's curves (`{"sketch", "curves"}`, a 3D sketch's and construction
  curves too) and points (`{"sketch", "point"}`), construction points (a
  feature's uid), `"origin"` and fixed points (`{"point": [x, y, z]}`), all
  of the component `occurrence` leads to and in its coordinates. A face
  counts by its trimmed part and an edge or a curve by its exact extent, in
  the box's frame; every piece of a face or an edge that a later feature
  split counts. The picks are followed on every recompute.

### Feature definitions > base

- `bodies`: B-rep data (OCCT's binary format, zlib-compressed, base64;
  `compression` may be `"none"`) with an optional `name` and `color`
  (sRGB, 0..1); `mesh` marks a mesh body (triangles only, from STL or
  OBJ). In a project the data is a reference into the project's store
  (`sha256` instead of `data`, see [Design files](documents.md#design-files)).
  A linked design's body records the `material` and `appearance` (ids in
  this design) its source design gives it ([Materials of inserted
  components](linked-designs.md#materials-of-inserted-components));
  they do not change the body. `cage` (optional, per body): the control
  cage an imported Form body was made from, kept as data ([Control cages
  of imported Form
  bodies](sweeps-surfaces.md#control-cages-kept-with-imported-bodies)).

### Commands > paste_bodies

| Command | Fields | Result |
|---|---|---|
| `paste_bodies` | `bodies` (as `copy_bodies` gave them), `source` (a label) | `feature` (the new base feature), `feature_name`, `bodies` (one per copied body, in their order), `names`, `component` (the active one); undo step `Paste Screw` or `Paste 2 Bodies` |

- **What it makes.** One [base](#base) feature with a body of each copied
  body (no link, no history; its `source` is the copied design's name, a
  label only). The copied design's coordinates are the active component's,
  so the bodies keep their placement relative to one another. Each body
  takes its name (`Screw (2)` when a body of the design has that name
  already, so no body there changes its name); its material and
  appearances, and the filament materials of its painted faces, come into
  the design as a linked design's do ([Materials of inserted
  components](linked-designs.md#materials-of-inserted-components)):
  a built-in or library one, and one the design already has equal to it,
  are used as they are; another one comes in with a free id and name. Its
  own [grain direction](build.md#a-bodys-grain-direction) and its [print
  orientation](printing.md#a-bodys-print-orientation) come with it: a
  direction runs along the same edge of the pasted body as in the copied
  design, a print bed face is the same face of it. A body given without
  `grain`, `print_bed_face` and `print_down` has none of its own. One
  undo step. The bodies are ordinary bodies: Move, Combine and the other
  features take them. A wing with `reference` is only a reference here too
  (out of the mass and the parts list) while a body of its structure, with the
  same `wing`, is among `bodies`; without one it counts as any body.

### Queries > copy_bodies

| Query | Fields | Result |
| --- | --- | --- |
| `copy_bodies` | `bodies` (each `{"body": "F2.b0", "occurrence": "O1/O4"}`: a body where it is shown; `occurrence` empty or left out for a body of the root), `occurrences` (occurrence paths, uids or names: their visible bodies) | `source` (the design's name), `count`, `names` (the bodies' names), `bodies` (each `name`, `brep` (its shape placed in the design's coordinates, the B-rep data as a base feature writes it), `mesh`, `material` and `material_appearance` (the material the design gives it and its default appearance there, as definitions), `appearance` (its own appearance or its component's, as a definition), `face_appearances` (the faces that show another appearance than the body, by their place among the body's faces), `face_materials` (the [filament materials](app-and-agents.md#filament-materials-of-single-faces) that some of those faces have of their own, by the same places, each `material` and `material_appearance` as the body's; left out when there are none), `grain` (its own grain direction, `[x, y, z]`, a unit vector in the design's coordinates as `brep`; left out without one), `print_bed_face` (its print bed face by its place among the body's faces) or `print_down` (its print orientation when it is a direction, as `grain`), `reference` (true for a wing copied with a body of the [Wing Structure](#wing-structure-ribs-and-spars) that stands in its place) and `wing` (the same number for that wing and its structure's bodies)) |

### Bodies > Material and appearance of new bodies

Until it gets one of its own, such a body takes the material and the
appearance of the body it was made from, each on its own and live: a copy
of a copy follows the chain back, a later change of the source changes the
copies, and nothing is written into the copies' attributes, so undo,
saving and reopening keep only what the user set. Everything that reads a
body's material or look follows it: `body_material` (its `source` is
`body`, with `made_from`: the body whose material it is), the shaded and
rendered views, the picture, the 3MF, glTF, USDZ and URDF colours, the
print settings, the masses, Center of Mass and the lists. The `bodies`
query gives such a body's `material` and `appearance` as it takes them,
with `made_from` (the body it was made from) while it takes either from
there, and also: `material_from` (the body whose material `material` is,
when the body has none of its own and takes its source's);
`default_material` and `default_material_from` (the material the body
takes once its own is cleared, `set_body_material` with no material, and
the body it comes from, when a body it was made from names one; left out
otherwise: it then takes its component's default); `appearance_from` and
`default_appearance_from` (the same of its appearance; left out: its
material's look). The Material tool reads them: a body with
`material_from` has no material of its own (the picker starts on
**Default**), and when every picked body has the same `default_material`,
the picker's **Default** entry names that material (**Default (Wood -
Oak)**), its line the body it comes from, in the place of the root's
default; the Appearance tool likewise with `appearance_from` and
`default_appearance_from`.

### Bodies > Looks and names of linked bodies

Each linked body is named after its body in the design (written into
`body_names` when the link is made, also by Replace with a Link): the
`bodies` query and the Browser show `Shutter Outline`, not a generated
`Body<n>`. A generated name of the
design is not given. Names stay unique within a component as `rename_body`
asks: a name another body of the component has gets the next numbered one
(`Louver (2)`); two components, two links of one design among them, may
have bodies of one name. When the link is read again, a body whose name is
still the one the design gave it (or a numbered one of it), a generated one
or none takes the design's current name; a name given with `rename_body` in
this design stays. A file link whose bodies show a generated name, or none,
where the design names them is read again once by `update_link` and
`update_links` although its file is unchanged, with the line `<component>
takes the body names of <file>`; it then takes its copies' looks too.
Library parts (named after their designation) and linked boards (named
after their layers) keep their naming.

## Faces keeping tool appearances

- **Where it shows.** The `bodies` query lists the faces in
  `face_appearances` with `"kept": true` and `from` ([Appearances of
  faces](app-and-agents.md#appearances-of-faces)); the shaded view, the
  rendered view, the picture of a design, STEP and IGES face colours,
  3MF and OBJ face colours and USDZ take them as they take faces' own
  appearances (`Document::face_appearance_indices`). A preview's `bodies`
  row of a changed body with such faces has `face_appearances` too, on
  the previewed shape, so that the panel's preview shows what OK gives.
  Discard History, Save Component, Paste New and Paste of copied bodies
  write them as the faces' own appearances, as they write a copy's taken
  look, and a design that links this one gives them to its linked faces.

## Wing: a solid panel from two airfoils

| Field | Unit | Meaning |
|---|---|---|
| `plane`, `center`, `at`, `links` | | where the **root's quarter chord** lies, as a [cylinder's](#box-cylinder-cone-sphere-torus) base center; `center` is `[0, 0]` when left out |
| `span` | length | from the root to the tip along the plane's normal; negative: against it. Not zero. Required, unless the wing has `sections` |
| `root_chord` | length | the root's chord, above 0 |
| `tip_chord` | length | the tip's chord, above 0; left out: the root's |
| `sweep_angle` | angle | of the quarter chord line; positive moves the tip towards the trailing edge. Less than 90° either way |
| `dihedral_angle` | angle | of the quarter chord line; positive raises the tip. Less than 90° either way |
| `incidence_angle` | angle | of the root's chord against the plane's x axis; positive raises the leading edge. Less than 90° either way |
| `twist_angle` | angle | the tip's incidence less the root's; negative (the leading edge down) is washout. With the incidence less than 90° either way |
| `twist_axis_ratio` | share of the chord | the point the incidence and the twist turn each chord about, 0 the leading edge, 1 the trailing edge; left out: 0.25, the quarter chord |
| `root_profile` | | the root's airfoil |
| `tip_profile` | | the tip's airfoil; left out: the root's, which it follows |
| `trailing_edge` | | of the whole wing, but for a section with its own: `standard` (left out), `sharp`, or `custom` with `thickness`, the same along the span |
| `root_name` | | what the root's station is called; left out: Root |
| `sections` | | [the panels](#a-wing-of-several-sections) of a wing with several, in place of `span`, `tip_chord`, `sweep_angle`, `dihedral_angle`, `twist_angle` and `tip_profile` |
| `wingtip` | | [how it ends](#wingtips); left out: flat |
| `symmetry` | | `half` (left out), `mirrored` (the other side of the plane) or `both` |
| `bodies` | | `joined` (left out), `halves` or `panels` ([separate bodies](#both-halves-and-separate-bodies)) |
| `operation`, `participants` | | as a cylinder's |

### Wing: a solid panel from two airfoils > Both halves and separate bodies

`bodies` `halves` (only with `both`) gives each half a body, `panels` each
panel. These and a wingtip's `separate_body` need the operation `new_body` or
`new_component`, as several bodies are not joined to or cut from others.

## Wing Structure: ribs and spars

| Field | Meaning |
|---|---|
| `source` | the wing. A wing without `sections` has the one panel `p1` |
| `panels` | the ids of the wing's sections it reaches over; left out: all |
| `sides` | of a wing with both halves: `both` (left out), `first` or `mirrored` |
| `source_use` | `reference` (left out): the wing is only the shape, and its bodies are left out of mass, parts lists and every output that names no bodies. `physical`: they count as any body |
| `skin` | `upper_allowance`, `lower_allowance`: room for a skin, square to the wing's surfaces; left out: none |
| `ribs` | [rib groups](#rib-groups) |
| `overrides` | [single ribs' own values](#overrides-of-single-ribs) |
| `spars` | [spars](#spars-and-their-openings) |
| `minimum_material` | what an opening leaves to the rib's edge or to another opening at least before that is a warning; left out: 2 mm |
| `output` | `bodies` (left out), `components` (a component for each body) or `joined` (what touches is one solid) |
| `edges`, `skins`, `lightening`, `joints`, `controls` | [edge stock, skins, lightening openings, joints and control surfaces](#wing-edges-skins-joints); left out: none |

### Wing Structure: ribs and spars > Bodies, components and materials

- **The reference wing** is left out of `properties` without `bodies`, of
  parts lists, exports and prints that name no bodies; such an answer has
  `left_out`, each with `body`, `name`, `reason`, `"reference": true` and
  `reference_of`, the structure's name when it is in this design. An export of
  the visible bodies, or of an occurrence, lists a wing that is among those
  alone. `save_as_single_body` and a pack's component files list it too, and a
  URDF package in `skipped`. In `bodies` and `instances` it has `reference`
  and `reference_of`. Packs, title blocks, purge volumes, the build volume,
  analyses and CAM setups that name no bodies, contact sets and a cable's
  obstacles leave it out as well. A component picked as a whole stands for
  its other bodies, and for the wing when it places nothing else. Named, it
  is measured and written; a body item puts it
  on a print plate, where it is printed and analysed. A design that links
  this one takes it as a reference too. A copy of it (pasted, Move/Copy with
  Copy, a Mirror or a pattern of bodies) is a reference when the same command
  copies a body of its structure too, and a body as any other alone.

## New Bodies and New Components

**Answers.** `add_feature`, `edit_feature` and `preview` list the areas in
`areas`, one row each: `area` (its number), `profiles` (`sketch`,
`region`), `curves` (`sketch`, `curve`) or `edges` (`body`, `edge`),
`bodies` (uids; none for an area the sketch has no more), and with
`new_components` `component` and `occurrence`. The `timeline` query lists
the components in `made_components`.

### Feature definitions > wrap_body

- `bodies`: solids and surface bodies of the feature's component, one or
  more (a mesh body is refused as other surface operations refuse it; an
  empty body: `the body is empty: there is nothing to wrap`).

#### Feature definitions > patch > Patterns and mirrors of a Patch or a Boundary Surface

- `bodies`, `faces` and `components` objects, the copies of solid features
  and of a surface loft, and the body a stitched patch sews are copied as
  their own sections say.

### Feature definitions > thicken

- `faces` thickens faces of surface bodies without the rest of their
  bodies: `"faces": [{"body": "F2.b0", "face": "F2:side(c4)"}]`, beside
  `bodies` or in its place (either may be left out, not both). The picked
  faces of one body are a sheet of their own (`Kernel::faces_sheet`): they
  keep their names, normals and the edges they share, and an edge to a face
  that is not picked is a free edge with a `wall`. Each source body makes
  one new body, those of `bodies` first, then those of `faces` in the order
  they first come. A face that is gone fails the feature (`the body has no
  face …`); neither the other faces nor the whole body are taken instead.
  Refused when added: a face twice, and a face of a body that `bodies`
  lists too (`body … and its face … are both selected to thicken`).

#### Feature definitions > thicken > Hiding the thickened surface bodies

A command that makes a `thicken` start to thicken a surface body
(`add_feature` of a Thicken, or an `edit_feature` that gives one a body of
`bodies` it did not thicken before) hides that body in the same undo step,
so that the view shows the solid made of it, as a sketch hides when a
feature first uses it: the body's `visible` becomes false (the `bodies`
query lists it with `"visible": false`). The body stays in the design with
its faces and their names; Undo shows it again, and `set_body_visible`
shows it.

- A body of which only some faces are thickened (`faces`) keeps its
  visibility, as its other faces are still to be used; one whose picked faces
  are all it has at the marker hides as one of `bodies` does.

## Thicken hides its surfaces

A command that makes a `thicken` start to thicken a surface body (`add_feature` of a
Thicken, or an `edit_feature` that gives one a body of `bodies` it did not
thicken before) hides that body in the same undo step, so that the view
shows the solid made of it, as a
sketch hides when a feature first uses it: the body's `visible` becomes
false (the `bodies` query lists it with `"visible": false`). The body
stays in the design with its faces and their names; Undo shows it again,
and `set_body_visible` shows it. Which Thicken thickens which body is
compared before and after the command, so an edit that keeps them (another
thickness, the operation), a recompute and a reopen leave a body shown by
hand shown; another Thicken of the body hides it again. A body that is
hidden already, or whose visibility follows a condition (`visible_when`),
keeps it. So does a body of which only some faces are thickened (`faces`);
one whose picked faces are all it has hides. The `participants`, and
the bodies a join, cut or intersection without participants works on,
keep their visibility; deleting or suppressing the Thicken later leaves
the body's visibility as it is. The `.solidcraft` import shows a
thickened surface again unless the file names it among its hidden bodies.

### Feature definitions > Face features in common

The features of this file work on named faces of one body (`body`,
`faces`); Split Body works on bodies (`bodies`). A face name finds every
face it stands for (the pieces `#k` of a split face too).

### Feature definitions > split_body

| Field | Value |
|---|---|
| `bodies` | the bodies to split |
| `tool` | the splitting tool |
| `more_tools` | further tools like `tool`, the bodies divided by each one after another: each divides the pieces it reaches and leaves the others, and one that reaches none fails ("splitting tool <k>: it divides nothing"); the cells are those of all the tools at once; `offset` and `direction` belong to `tool` |
| `offset` | moves a plane tool along its normal |
| `direction` | the direction sketch curves are swept along, the sketch's normal by default |
| `extend` | default true: a face tool grown along its surface, open sketch curves lengthened ([below](#split-body-the-extended-tool)) |
| `tool_links` | where tool bodies of other components are seen ([below](#split-body-tools-of-other-components)) |
| `keep` | the pieces to keep ([below](#split-body-keeping-only-some-pieces)) |
| `keep_appearances` | default false (left out when false; the panel's Keep Appearances): the cut faces of a face or body tool keep the look of the tool face they are named after ([Faces keeping tool appearances](solid-features.md#faces-keeping-tool-appearances)) |

#### Feature definitions > split_body > Split Body: keeping only some pieces

`keep` lists the pieces to keep; the split removes the others itself, in
the same command (one undo step). Without it (or empty) every piece stays.
Each entry picks pieces again at every evaluation:

- `{"on": {"body": "F1.b0", "point": [x, y, z]}}` is the same for the pieces
  of that one of `bodies` alone, as sheets may lie on each other or cross
  where the point is; a body that is not split is refused ("a piece to keep
  is of body …, which is not split");

### Feature definitions > finger_joint

| Field | Meaning |
|---|---|
| `bodies` | The plates, at least two. With more than two, every pair that meets is joined. |
| `finger_width` | The fingers' width, mm; 2.5 times the joint's thickness when left out. |
| `count` | The number of fingers, a whole number from 1 to 1000; left out, the odd count nearest to the joint's length over `finger_width` (the larger on a tie). |
| `flip` | The second plate in `bodies` takes the end fingers in place of the first. |
| `end_margin` | mm, default 0: kept whole at each end for the plate that takes the end fingers. |
| `clearance` | mm, default 0.1: the other plate's slots are wider by it on each side along the joint. |

**Fingers.** The joint's length is divided into `count` fingers. The first
plate in `bodies` (the second with `flip`) takes the fingers at both ends
of an odd count; `end_margin` keeps that much at each end whole for it.
Each plate's fingers keep their size and the other plate's slots are wider
by `clearance` on each side along the joint, so every finger has the
clearance on both sides. Touching plates: the end's plate grows its fingers
into the other plate, which loses them with the clearance. Where three
plates meet (a box's corner) the part of the joint inside the third stays
with the plate listed first of the three. Both bodies keep their ids.

### Commands > add_flat_pack

Turns a box solid into the six plates of a laser-cut box: the
[flat_pack](#flat_pack) feature and a cut sheet with its plates nested
(`add_cut_sheet` with `nest`), one undo step "Flat Pack". `body` and
`thickness` are needed; `inside`, `finger_width` and `clearance` are the
feature's; `width`, `height` and `kerf` (0 to 10 mm) are the cut sheet's, as
[`add_cut_sheet`](manufacturing.md#cut-sheets) takes them (the plates have no
Sheet Rules, so without `kerf` the cut sheet says that it needs one).
The answer has the feature's `uid`, its `bodies`, the cut sheet's `drawing`
and its `warnings`. A refused Flat Pack leaves nothing. In the application,
Flat Pack is offered for laser sheet only ([sheet_process](#sheet_process)).

## Components and occurrences

- **Shared definitions.** A component's bodies are built once, in its own
  coordinates; every occurrence shows them placed by its transform, and a
  component placed in another is placed again with every occurrence of
  that one. The `bodies` query lists the definitions, the `instances`
  query the bodies as placed in the design. For display, draw each
  instance's `body_shape` moved by its `transform`.

### Components and occurrences > Component features: component_from_bodies, capture_position

- `component_from_bodies`: `bodies` (body uids of its own component). It
  makes a new component, placed where the bodies are, and the bodies move
  into it with their ids and names; `components_from_bodies` adds one per
  body. Its name is `ComponentFromBodies<n>`; the component is named after
  the body.

### Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `create_component` | `name` (optional; default the next `Component<n>`), `transform` (optional; default the identity), `activate` (default true), `policy` (optional: a preset name, built in (`hybrid`, `part`, `assembly`), stored by the project's design policy or the user's own, or an object of settings over the general defaults; the general defaults when left out; [Design policy](core.md#design-policy)) | `component`, `occurrence`, `name`; `placed_in`, `instead_of`, `placement_warning` when it went beside an active component that takes no components ([Design policy](core.md#design-policy)); `first` (true) when it is the only occurrence of the component it went into ([The first inserted occurrence grounded](#the-first-inserted-occurrence-grounded)) |
| `components_from_bodies` | `bodies` (body uids) | `components`, one per body: `feature` (its `component_from_bodies`), `component`, `name` |
| `activate_component` | `component` (uid or name; `C0` the root), `opening` (default false: one undo step; true: as the document opens, with no undo step and no new revision, see [Activating and renaming components](#activating-and-renaming-components)) | `component`; with `opening` also `previous`, the component that was active |
| `rename_component` | `component` (uid or name), `name` (unique); or `formula` instead of `name` (not both): a text formula the name follows ([Names by formulas](core.md#names-by-formulas)) | `renamed_body`: `uid`, `name` of the body renamed with it, or null (always null with `formula`); with `formula` also `name` |
| `ground_occurrence` | `occurrence`, `grounded` (default true; false frees it) | none |
| `set_occurrence_visible` | `occurrence`, and `visible` or `expression` (one of the two): `expression` is a condition the occurrence is shown while it holds (`Holes == 'Yes'`, `w > 40 mm`), `""` removes it ([Bindings](core.md#bindings-values-from-expressions)) | none; undo step `Hide Plate:1` / `Show Plate:1`, with `expression` `Show Board:1 When` |
| `set_occurrence_transform` | `occurrence`, `transform`, `capture` (default false: its own placement; true: a `capture_position` feature at the marker) | `feature`: the capture, or null |
| `fold_occurrence_move` | `feature` (a `move_occurrence` feature) | `deleted`: the Move; `occurrences`: each component it moved, `occurrence`, `name`, `transform` (its own placement now, rows); undo step `Keep as Placement: Move1` |
| `copy_occurrence` | `occurrence`, `transform` (optional; default where the copied one is in its parent) | `occurrence`, `name` |
| `paste_new` | `occurrence`, `transform` (optional; default where the copied one is in its parent) | `component`, `occurrence`, `name` |
| `delete_occurrence` | `occurrence` | `deleted`: features; `notices` for the cut-scope exclusions it dropped. What a joint that goes with it placed stays where it is, with what is joined to it, a move of it on the timeline taken into account ([What stays when a joint goes](#occurrences-and-placements-in-commands)) |
| `insert_component` | `path` (a design file) or `library` (a library's component: `id`, `url` (left out: any installed library of that id), `rev` (a tag or a commit; left out: the newest installed), `component`, `config` (the row to start from; left out: the design's default row), `standard` (the standard it is named by when its row names several); [Library parts](linked-designs.md#library-parts)), `link` (default true: linked, read only; false: a copy of its design with its history), `transform` (default at the origin), `name` (default, linked: the design's component name, else the file's name, [The names of linked components](linked-designs.md#the-names-of-linked-components); a copy: the file's name; a library's component: its designation), `base` (directory of relative paths), `mount` (placed by a mount frame instead of `transform`, [Mount frames](linked-designs.md#mount-frames)), `modeled_threads` (default false; a library's component: its threads modeled, [Modeled Threads](linked-designs.md#modeled-threads-of-a-library-component)), `parameters` (linked with options: {option: a number (mm or rad), `true`/`false` for a boolean option (1/0), a text option's text, or an expression of this design's parameters}; `{}` still makes a component whose options can be set later; [Options of inserted components](parameters.md#options-of-inserted-components)), `config` (with `path`, linked: a row of the design's configuration table, alone (as `parameters: {}`) or with `parameters`; an unknown row is refused with the rows; not with `library`, whose row is `library.config`), `parts` (chosen parts of a design file: `occurrences`, paths from the design's root, and `bodies`, uids of its root's bodies; [Linked parts of a design](linked-designs.md#linked-parts-of-a-design); with `"link": false` a copy of those parts, [Copy and Paste of bodies between designs](solid-features.md#paste_bodies)), `copy_into_project` (default false: a linked file outside the project copied into it first, [Linked designs from outside the project](linked-designs.md#linked-designs-from-outside-the-project)), `show_origins` (the new component's origin and joint origins shown; left out: hidden for a library's component, shown for a design file's), `ground_first` (default false; the application's interactive inserts: a free placement into an active component with no occurrences yet is grounded as the base, [The first inserted occurrence grounded](#the-first-inserted-occurrence-grounded)) | `component`, `occurrence`, `name`, `bodies` (the new component's), `frames` (its mount frames: `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `feature` (the joint origin), `occurrence`), `joint` and `joint_name` (a mount placement's, else null), `mount` (what the placement did, as `mount_preview` answers); for a component with options (`parameters` or `config`) also `moves`, `refused` and `reused`; a link to chosen parts also `parts` (`occurrences`, `bodies`, `names`, as [Linked parts of a design](linked-designs.md#linked-parts-of-a-design) gives them); with `copy_into_project` also `copied`; `first` (true) when it is a free placement into an active component that had no occurrences; `grounded` (`occurrence`, `name`) when `ground_first` grounded it; with `modeled_threads` `cosmetic_threads` (how many of its threads stay cosmetic) and, with any, `cosmetic_threads_message` |

| Query | Fields | Result |
|---|---|---|
| `components` | | `active`; `design_preset` (`hybrid`, `assembly`, `part` or null, [Presets of new and closed designs](core.md#presets-of-new-and-closed-designs)); `components` (the root first): `uid`, `name`, `created_by`, `link` (path), `library` (a library part's record, or null), `features`, `bodies`, `occurrences` (count), `policy` ([Design policy](core.md#design-policy)), and where they apply `color` (the chosen palette slot, left out for the automatic color, [A component's chosen color](#a-components-chosen-color)), `has_options` (true: options to change, [Options of inserted components in the components query](#options-of-inserted-components-in-the-components-query)), `per_occurrence` ({parameter: text}: a component with options whose source keeps values per occurrence), `variants` (a component with variants: `name`, the Browser entry's; `components`, the family in the design's order), `link_options` (`config`, `parameters`, `row`, `closed`, `error`: [Rows of a design without components](#rows-of-a-design-without-components)); `occurrences`: the tree from the root, each `uid`, `name`, `path`, `component`, `transform` (rows, in the parent, at the marker), `world` (4x4 into the design; inside a flexible occurrence where it is for that one), `grounded`, `visible`, `children`; where they apply `folder` ([Folders of a component's occurrences](#folders-of-a-components-occurrences)), `machined` ([Assembly cuts](#assembly-cuts)), `visible_when`, `dependencies` and `warnings` (a visibility that follows a condition, [Bindings](core.md#bindings-values-from-expressions)); a flexible occurrence also `flexible` and `joint_values` ([Flexible subassemblies](#flexible-subassemblies)) |
| `instances` | `properties` (default false), `hidden` (default false: hidden placements are left out), `shown` (default false: only the placements the view shows, visible and, while something is isolated, in the isolation; not with `hidden`) | the bodies as placed: `path` (occurrence uids), `occurrence` (path name, empty for the root's), `component`, `component_name`, `body`, `name`, `visible`, `transform` (4x4); a piece of a machined occurrence also `machined_from` ([Assembly cuts](#assembly-cuts)); with `properties` the placed body's `volume`, `area`, `center`, `bbox` (`min`, `max`) |

### Folders and order of occurrences > Folders of a component's occurrences

| Command | Fields | Result |
|---|---|---|
| `set_occurrence_folder` | `occurrence` (uid, name or path), `folder` (a name; null or left out: in no folder) | `folder` (the occurrence's folder after it, or null); undo step `Move Rail:1 to Frame` / `Take Rail:1 out of its Folder` unless nothing changes; nothing recomputed |
| `rename_occurrence_folder` | `component` (uid or name), `folder`, `name` | `folder` (the new name, trimmed); every occurrence of the component in the folder takes the name; undo step `Rename Frame to Profiles`, none for the same name; nothing recomputed |
| `rename_body_folder` | `component` (uid or name), `folder`, `name` | `folder` (the new name, trimmed); the same for a folder of the component's Bodies folder: every body of the component at the marker in it takes the name (`Rename Glass to Panes`) |
| `reorder_folder` | `component` (uid or name), `kind` (the list: `components`, the occurrences placed in it; `bodies`, `sketches` or `construction`, its Bodies, Sketches or Construction folder), `folder`, `index` (its new place among the folders of the list, counted without those moved; 0: first), `with` (other folders of the list that follow it, in this order; default none) | `index` (its place after the move), `folders` (the list's folders in their order); undo step `Reorder Frame` (several: `Reorder 2 Folders`), none when the design keeps that order already; nothing recomputed |

## Assembly cuts

- **What shows them:** the `instances` query lists, for a machined
  occurrence, its pieces in place of the bodies they stand for, each with
  `machined_from` (that body's uid); its `name`, look and visibility are
  that body's. Everything that goes by the instances uses them: the view,
  drawings of the assembly, STEP, mesh and 3MF exports, mass properties,
  interference and contact sets. The `bodies` query and a component's
  bodies list the definition only; the Bill of Materials counts the
  occurrence as the part it machines (one row per part). `body_component`
  of a piece is the component it machines; joints and references to a face
  the cut made name it on its piece.

### Moving items between components > Moving features into components

| Command | Fields | Result |
|---|---|---|
| `move_to_component` | `component` (uid or name; default the root); `bodies` and `features` (one new component), or `groups` (lists of bodies, a component each; not with `bodies` or `features`); none of them: everything; `name` (one component) or `names` (one per group; not both, and neither with `destination`); `together` (default false); `source_occurrence` (only with `destination`: the source's occurrence path from the root, checked against its one placement); `destination` (optional: `{"kind": "existing", "component": "C3", "occurrence": "O2/O4"}` or `{"kind": "new", "parent": "C0", "parent_occurrence": "", "name": "Housing"}`, the name optional) | `components`: per new component `component`, `occurrence`, `name`, `bodies`, `features`; with `destination` one entry, its `occurrence` the full occurrence path from the root (empty for the root), and `created` |
| `move_history_into_component` | `feature`: a `component_from_bodies` | `component`, `name`, `features` |
| `set_hybrid_assembly` | `allowed` (default true; false asks again) | |

| Query | Fields | Result |
|---|---|---|
| `move_to_component` | as the command, without the top-level `name` and `names`: `component`, `bodies`, `features`, `groups`, `together`, `source_occurrence`, `destination` | `component`, `name`, `everything`, `bodies` (the component's at the marker: `uid`, `name`), `hybrid_assembly`, `groups` (`bodies` with names, `features` with `uid`, `name`, `type`), `conflicts` (`feature`, `name`, `groups` (indices), `staying` bodies, `message`), `together` (the expanded groups, or null), `problems` (with `destination`, also its refusal reason), `destinations` (one row per placed component context, the root included: `component`, `name`, `occurrence`, `path`, `parent_occurrence`, `eligible`, `reason`, `can_create`, `create_reason`), `keep_together` (the requested boolean) |
| `feature_references` | `def` (a definition as `add_feature` takes it) | `features` it refers to, `components` they are in |

- **Everything** (no `bodies`, `features` or `groups`): every modelled
  feature of `component` (default the root) goes into one new component,
  placed in it at the identity and grounded; the component keeps only
  components and the features that place or relate them (Move and
  Position of occurrences, joints, rigid groups, assembly constraints).
  A feature that makes a component (a new-component operation, Component
  from Bodies) goes too when it uses what goes; the component it made
  stays placed where it is.

- **Bodies, features, groups.** `bodies` and `features` go into one new
  component with the features that made those bodies; `groups` (lists of
  bodies) into a component each, named after the body when it is one
  (otherwise `Component<n>`; `name` or `names` choose). Which features go
  follows the last recompute (the bodies each feature set, removed or
  read) and the references (for features after the marker, suppressed or
  failed): a feature goes with the features it refers to, those that
  refer to it and those that work on the same bodies.

- **Refusals of the fields.** `bodies` or `features` together with
  `groups` (`give either bodies and features, or groups, not both`);
  `name` with `names` (`give name or names, not both`); `name` or `names`
  with `destination` (`give the new name in destination, not name or
  names`); `source_occurrence` without `destination` (`source_occurrence
  requires an explicit destination`).

### Moving items between components > Moving an occurrence to another parent

| Query | Fields | Result |
|---|---|---|
| `reparent_occurrence` | `occurrence`; optionally `parent` and `with`, as the command's | `occurrence`, `name`, `path`, `path_name` (`Root/Assembly:1/Part:1`), `component`, `component_name`, `parent`, `parent_path`, `grounded` (of the first occurrence), `occurrences` (every occurrence that moves: `occurrence`, `name`, `path`, `path_name`), `rigid_group` (the other members of the rigid groups that hold them, and of the groups that hold those, in the same form), `contents` (`occurrences`: the paths placed in it below it, each from its moved occurrence when several move; `components`, `bodies`, `features`: counts), `problems` (why the occurrence cannot move at all), `destinations` (every placement of the root and of each component: `component`, `name`, `occurrence`, `path`, `parent_occurrence`, `current`, `eligible`, `reason`, `reasons`); with `parent` also `plan` |

### Moving items between components > Body transfers: body_transfer

A `body_transfer` feature (`features/body_transfer.rs`) moves bodies of
another component into its own component, an existing one, at its point
of the timeline. [Moving features into
components](#moving-features-into-components) moves the features that
made the bodies, as if they had been made in the destination; Create
Components from Bodies makes a new component of each body. A body
transfer moves only the bodies, from where it is on the timeline:

- **Owner and bodies.** The feature belongs to the destination. `bodies`
  are all of one other component at that point (the source), each named
  by its id.

| Command | Fields | Result |
|---|---|---|
| `transfer_bodies` | `bodies`, `source_occurrence` (optional: where they are seen, the first path to their component by default), `destination`: `{"component": "C2" or a name, "occurrence": "O2/O4"}` (the occurrence path optional, as `source_occurrence`), `name` (optional: the feature's) | `uid`, `name` (the transfer feature's), `component`, `component_name`, `bodies` |

| Query | Fields | Result |
|---|---|---|
| `transfer_bodies` | `bodies`, `source_occurrence` (optional) | `component`, `name` (the bodies' component), `source_occurrence`, `bodies` (`uid`, `name`), `destinations`: every placed component by occurrence path, the root first, as `move_to_component`'s rows (`component`, `name`, `occurrence`, `path`, `parent_occurrence`, `eligible`, `reason`) |

## Find Repeated Parts

A file whose parts are copies with their placements baked in (a STEP
file without an assembly, a flat export) comes in as one base feature of
many bodies, each its own B-rep. Find Repeated Parts
(`document/repeated_parts.rs`) finds the bodies of a base feature that
are copies of one another moved by a rigid motion and makes each kind
one component placed once per copy:

- **What stays:** bodies that copy none stay in the base feature, with
  their ids, names and face names: a body after one that was taken out
  keeps its number (`F1.b6`) and its first face (`F1:import(32)`) as
  `number` and `first_face` in its entry of the base feature's `bodies`
  (left out where they are its place and the faces counted before it).
  Mesh bodies, bodies of another component and bodies with face-level
  looks (face appearances, a print bed face) are not compared, nor are
  bodies that a print plate item (`{"body": …}`) or a comment names:
  they keep their items and comments where they are.

### Motion studies and contact sets > Motion studies, contact sets and contact

- **A stopped motion's answer** has `contact`: `set`, `bodies` (each
  `body`, `name`, `occurrence` (path name), `path`), `fraction` (how far
  it went, 0 to 1; not for drags) and `message` (`stopped at contact:
  Pin (Pin:1) and Wall (Wall:1) in Contact1`). `drive_joint` also
  gives the message in `warnings` (a panel shows it) and keeps the value
  where it stopped as the joint's position (a number, not the expression
  given).

### Motion studies and contact sets > Motion study and contact set commands and queries

| Query | Fields | Result |
|---|---|---|
| `motion_studies` | | an array: each study's `name`, `steps`, `keys` (`joint`, `joint_name`, `motion`, `points`; `occurrence` and `occurrence_name` of a key for a flexible occurrence) |
| `study_values` | `study`, `step` (finite) | `study`, `step`, `values` per joint uid and motion at the step; `flexible` per occurrence uid, joint uid and motion |
| `contact_sets` | | an array: each set's `name`, `occurrences` (`path`, `name`), `suppressed` |
| `contact_check` | | `overlaps`: the pairs of the active sets that pass through each other at the marker (`set`, `volume`, `bodies`) |

### Exploded views > Explode view steps

A step, in commands, in the `explode_views` query and in the design file:

| Field | Meaning |
|---|---|
| `name` | its own name; left out, `Step <n>` |
| `note` | what to do or watch when its parts are put in place, at most 2000 characters: shown on the step's page of [assembly instructions](drawing-views.md#assembly-instructions); an empty one takes it away |
| `id` | which step it is, through every change of its name, place and motion: given by the document, never to another step of the view. In a command only in `edit_explode_view`'s `steps`: a step without one that moves the same as a step before is that step; one of no step of the view is refused |
| `occurrences` | the occurrences it moves, paths from the view's component (in commands by uids `O1/O4` or names `Arm:1/Pin:1`); what they place moves with them |
| `bodies` | bodies of the view's component itself it moves (in commands by uid or name) |
| `placed_bodies` | single bodies of components placed below the view's, moved without the rest of what their occurrence places: each `body` and `occurrence`, the path from the view's component that places it (in commands both by uid or name); what a step has when bodies it moved went into a component with others in it, or only some of the bodies that went were its, or a component took its parts in ([below](#explode-views-and-edits-of-the-design)) |
| `distance`, `direction` | how far it moves them, along what: a number (mm) or an expression (`40 mm`, `gap * 2`) read with the design's parameters |
| `angle`, `axis` | how far it turns them, about what: a number (degrees) or an expression (`90 deg`) |
| `trails` | trail lines (default on): from each moved part's reference point where the step found it to where it leaves it |
| `point` | the trails' reference point in the component's coordinates where the design has it assembled; left out, each part's bounding box centre |
| `seconds` | its time in the animation (default 1; more than 0) |

### Exploded views > Explode view commands and queries

| Query | Fields | Result |
|---|---|---|
| `explode_views` | | every view in the order added: `name`, `component`, `component_name`, `seconds` (the animation's length), `steps`: each with `index`, `id`, `instruction` (its number in [assembly instructions](drawing-views.md#assembly-instructions): 1 is the last step), `name` (shown), `own_name`, `note`, `occurrences` (`path`, `name`), `bodies` (`body`, `name`), `placed_bodies` when there are any (`body`, `occurrence`, `name`, `occurrence_name`), `distance`, `direction`, `angle`, `axis` (as kept, a geometry's `occurrence_name` too, and `resolved`: the unit direction it gives at the query in the component's coordinates, `flip` applied, left out when it cannot be found), `trails`, `point`, `seconds` |
| `explode_view` | `name`, `time` (seconds into its animation; every step done when left out), `placements` (also where the bodies are in the design) | `name`, `component`, `seconds`, `time`; `steps`: each with `fraction` (how far it has gone at the time), `distance` (mm), `direction`, `angle` (radians) and `angle_degrees`, `axis` (`point`, `direction`), `translation`, and `offsets` (each part it moves with the step's motion as a 4 x 4 `transform`); `parts`: each part the steps move with its whole offset (`translation`, `transform`), in the component's coordinates; `trails` (`step`, the part, `from`, `to`); `warnings`; with `placements`: `placements` (`path` from the root, `transform` in the design) of the occurrences that move, `body_placements` (`path`, `body`, `transform`) of the bodies that move by themselves (the component's own, and single placed ones: theirs goes before their occurrence's entry in `placements`), and `design_trails` (`[from, to]` in the design), at each placement of the component |

## Assembly paths

| Query | Fields | Result |
|---|---|---|
| `assembly_path` | `body` (the body that moves, as `measure` takes a body: a uid or name, or `{"body", "occurrence"}` for an occurrence's body as that occurrence places it, by ids or names), `against` (the bodies it moves past, the same way; at least one), and either `slide` {`direction` (a vector in the design's coordinates, or an axis reference whose direction is taken: `"z"`, a construction axis, a straight edge, a cylindrical face), `distance` (mm; negative: against the direction)} or `turn` {`axis` (an axis reference, or `{"origin", "direction"}` in the design's coordinates), `angle` (radians, right-hand rule about the axis; negative: the other way)}; optional `steps` (1 to 1000 equal steps the path is measured at, default 20), `tolerance` (mm of motion of the body's farthest point, 0.000 001 to 1, default 0.001), `min_volume` (mm³, the smallest overlap that counts, as `interference`'s; zero or more, default 1e-6), `max_probes` (1 to 1 000 000 positions measured at most; default no limit) and `time_limit` (s the search may measure, more than 0 to 86 400; default 300) | `body` and `against` ({`body`, `name`, `occurrence`}), `motion` (`slide` or `turn`), `unit` (`mm` or `rad`: the unit of every position), `length`, `steps`, `tolerance`, `resolution` (the tolerance in the path's unit), `hit` (null: the body goes all the way; else {`step` (the first step at or past the contact deeper than the tolerance; 0 when the body overlaps another before it moves), `at` (the furthest position found clear: how far the body goes, within `resolution` of the contact; `at_deg` too for a turn), `contact` (the first position found overlapping), `at_start`, `bodies` ({`body`, `name`, `occurrence`, `volume_at_step`: mm³ of overlap at that step} the bodies it runs into), `faces` ({`moving_face`, `face` (topological names), `body`, `occurrence`, `distance`, `on_moving`, `on_other`} the pairs of faces that meet, measured at `at`), `point` (where they meet, design coordinates), `faces_error` when the kernel could not measure the faces}), `min_clearance` ({`clearance` (mm), `at`, `closest` (the body nearest there)}: the smallest clearance before the hit, 0 with a hit; null when the body overlaps at the start), `path` ({`at`, `clearance`} at each step from the start up to the hit), `touches_at_end` (the body meets another within the tolerance of the path's end: its seat, no hit), `certified`, `probes` (positions measured), `stopped` (null: the search ran to its end; else {`limit` (`probes` or `time`), `checked_to` (the path is checked from the start up to this position), `message` (for an agent)}: a partial answer) |

### Interference checks > Interference at the design's places

What the check takes:

- no `bodies`: every placement of every body at the marker, each where
  it is placed (a machined occurrence's pieces in place of the bodies
  they stand for);

A placement given twice (also once by its uid and once at an occurrence)
is checked once by the query; a kept check refuses such a list (`the
interference check lists a body more than once`). `bodies` in the answer
counts the placements checked. Each pair keeps `a`, `b` (body uids),
`names` and `volume`; where a component places either body it adds
`occurrences` (the two paths from the root by ids, `""` for a root body)
and `occurrence_names` (the same by names), which tell two placements of
one body apart. A pair whose overlap could not be computed is not in
`pairs`; the answer names it in `uncomputed` ([Pairs without a computed
overlap](#pairs-without-a-computed-overlap)). A design
with only root bodies answers without
`occurrences` and `occurrence_names`. The minimum volume counts as for
any check, and a Cancel of the model job rejects it; where one rigid
motion places every body checked (a design whose bodies are all in one
placed component, or all in the root) the bodies are checked where they
are made, without moved copies.

### Interference checks > Interference checks kept as analyses

An interference check is the `interference` query's check kept as an
[analysis](construction-measure.md#analyses), so that the same check
runs again while the design changes: `"type": "interference"` (default
names `Interference1`, `Interference2`, …) with `bodies`, the bodies
checked against each other (each once: a plain body as its uid, a body
picked at an occurrence as `{"body", "occurrence"}` by ids, as
[Interference at the design's
places](#interference-at-the-designs-places) says). Without
`bodies` (left out or empty) it checks every body at the timeline marker
when it runs, so bodies added after it was kept are checked too. It
changes no body and no feature. A design file whose check lists plain
uids only reads as it is.

- **Running it.** The `interference` query with `name` runs a kept check
  on its bodies and answers as for `bodies` given; with both `name` and
  `bodies` it is refused, as is a name that is no interference check.

## Component links in copies and moves

- **What is kept beside the timeline follows an occurrence made unique**
  the same way: analyses, annotations, comments, decals, selection sets,
  print plates, point clouds, contact sets, Isolate (a Display State's
  too), explode views, and the views, dimensions and other picks of
  drawings, with the edge or axis a local section's depth is measured to
  and the edges projected into a view's sketches. A path through the
  occurrence leads to the copy's parts, and the bodies, faces and edges
  named at its end are the copy's, so each shows what it showed. A comment
  on a feature of the timeline stays on that feature. Without an
  occurrence path:
  - a component's only placement is the copy's when it was in the
    occurrence;
  - a body that stands for each of its placements (an `interference`
    check's body, an `accessibility` obstacle, a body a drawing view
    records) gets the copy's body beside it;
  - an analysed body (`bodies` of a `draft`, `zebra`, `print` or another
    analysis) is the copy's when the first placement shown, at which it is
    analysed, was in the occurrence;
  - a face that a Combine or a Derive brought from the occurrence into
    another body has the name that body gives it now.

## Remove Component: remove_component

- **From the feature on** the placement is not in the `components` query's
  tree and counts, `instances`, bills of materials and other counts,
  interference and mass, what a link to the design brings, and the
  destinations of Move to Component and `transfer_bodies`. Whether the
  occurrence is `visible` does not matter. The bodies left in a component
  whose every placement is ended are in no query, print plate or file of the
  whole design (`properties`, the print checks, `export` without `bodies`);
  one named in `bodies` is still measured or written, in the component's own
  coordinates (`Document::removed_bodies`). An automatic cut scope passes the
  placement over; one that names it fails as for a component not placed there yet.

## Saving a component as a design

- **Replace with a link** (`replace`): after the file is written, the
  component in this design becomes a linked component of it (as
  `insert_component` links one), in one undo step (`Replace Box with a
  Link to Box.mitcad`): its features and the components only it holds go,
  with the occurrences placed in it; a base feature where its first
  feature was, or the feature that made it or a component that goes with
  it, holds the bodies it shows (the visible bodies of it and of
  the components inside it, where its first occurrence places them, in
  its coordinates, keeping their materials, appearances and names, as the
  bodies of an inserted link have the names of its design: [Names and ids
  of a linked design's bodies](#names-and-ids-of-a-linked-designs-bodies),
  and their print orientations as directions turned with the bodies, a
  print bed face by its outward normal (a cut's wall in a sheet by either of
  its names); also the appearances of their
  faces, which the base feature's `bodies` record as given by the file
  (`face_appearances`), so that a face follows the file when the link is
  read again, with the filament materials that some of them have
  (`face_materials`));
  its mount frames and those of the components inside it, each name once, become
  joint origins on fixed planes, as those of an inserted link; the feature
  of another component that made it, or a component that goes with it,
  goes (a new-component operation) or takes its bodies out of the design
  (`remove_body`, for Create Components from Bodies), and so does a body
  transfer's source; a feature
  outside that stands before the component had such a body goes on reading
  the old one. One of these that is suppressed or failed brought no body in:
  it goes, the body stays where it is, and the new design holds its copy of
  the body suppressed. Its
  occurrences, their placements, grounding and visibility stay. What
  refers to its bodies from outside (joints and their origins, links of
  other components' sketches and features, the picks of annotations,
  print plate items of its bodies, comment targets and the drawings'
  recorded view bodies and picks) follows: body ids become the base
  feature's, face, edge and vertex names its faces', and an occurrence
  path through it ends at its occurrence. The body link maps of features
  outside it (`object_links`, `body_links`, `tool_links`, a derive's and a
  construction feature's `links`) are re-keyed to the base feature's
  bodies where their link is seen in it, and their links' `source` and
  `target` through it end at its occurrence too. Refused while a feature
  of it is after the timeline marker, for a component a combine made, for
  one without bodies to show (unless it holds nothing at all, no feature
  and no occurrence: then its link's base feature holds no bodies yet,
  as New Component's In Its Own File makes it), while a component inside it is placed in it
  more than once (`Box cannot be replaced by a link while Pin is placed in
  it more than once`: the references to its body name no placement, so
  they could not follow the right base body), while a construction
  plane, axis or point outside it is on its sketches or construction
  geometry or those of the components in it (`datum_links` seen in it:
  `Box cannot be replaced by a link while Plane4 is on Plane2 in it: …`),
  and while a hub's Shaft Spline outside it mates with a shaft's spline in
  it (`mate_link` seen in it: `Shaft cannot be replaced by a link while
  Shaft Spline2 mates with Shaft Spline1 in it: …`; give the hub's spline
  its own `standard`, sizes and `angle` in place of its `mate` first) or a
  hub's keyway with a shaft's keyway in it (`… a linked component keeps no
  keyways to mate with; give Shaft Groove2 its own size and angle first`),
  since a linked component keeps none; nothing is written then. The links
  of linked components inside it are read from `base` as well (a design
  never saved has no folder of its own). The link's path is relative to
  `base` when the file is in the design's project (or, for a design in no
  project, in its folder), so that it is followed when the design opens
  ([Components and occurrences](assemblies.md#components-and-occurrences)).
  Before it replaces a component, the application asks `link_check` and
  offers to save the file into the project's `folder` instead ([Linked
  designs from outside the project](#linked-designs-from-outside-the-project)).

## Convert to Features

| Command | Fields | Result |
|---|---|---|
| `convert_derived_part` | `feature` (the `derived_part`) or `component` (the part's component: its derived part); `check` (default false: with true nothing changes, the answer says what it would make, or the refusal why not) | `check`, `component`, `features` (`uid`, `name` of each new feature, in timeline order), `history` (false: the source's bodies have no history, the part became a plain body), `bodies` (each body of the part and the body that took its place), `rewritten` (the features whose references were rewritten, by name) |

### Component libraries > Library designs of several parts

A library component's design can be made of several parts that share
their options: a box and its lid, the two halves of an enclosure, the
jaws of a clamp. The manifest's component entry names them in `parts`
(`docs/libraries.md`, *Parts*): each part an `id`, a `name` and the
design's `bodies` that make it, by the names the design gives them, and
optionally `mounts`, the mount frames that are its own.

- **One component per part.** A linked `insert_component` of such a
  design makes a component of each part, or of the one `library.part`
  names (its id): Insert from Library offers every part or one part alone
  (app/COMMANDS.md, "A design of several parts"). Each component is made
  by a derived part of the one library source the design keeps, with the
  part's bodies only (`derived_part`'s `bodies`), the same row and the
  same options (the insert's `parameters`, none when left out). Each is
  named after the whole and the part (`Carry case Lid`); its designation
  likewise. A part the design does not have is refused with the parts it
  has; so is a `part` of a design without parts.

Code: `core/model/src/document/design_parts.rs`, the insert in
`component_options.rs` (`insert_library_read`, `insert_with_options`), the
derived part's `bodies` in `features/derived_part.rs`; the manifest's
`parts` in `core/vcs/src/library/parts.rs` (`part_frames`, `parts_json`),
its use in `library_show` (`core/vcs/src/library/api.rs`,
`component_json`); the browser's Part row in `app/files/LibraryDialogs.cpp`
(`LibraryBrowser::showParts`), the parts and frames read in
`app/library/MountFrames.cpp` (`designPartsOf`, `partMounts`). Tests:
`core/model-tests/links/src/design_parts_tests.rs` (mock kernel: a case of
two parts inserted as two components with their own frames, an option
changed on the lid reaching the shell and undone in one step, a second
case keeping its own options, the parts list's two rows, one part alone,
the refusals,
`a_paste_new_copy_of_a_part_is_in_no_options_group`),
`core/vcs/src/tests/library_parts.rs` (`library_add` with `parts`, the
round trip, `library check`'s errors and warnings, `library_show`'s
`parts` with their frames, a fetched case inserted through the resolver),
the unit test of `part_frames` in `parts.rs` (frames on the bodies, named
by a part, on a fixed plane, suppressed), the app.unit test `mount_frames`
(the parts read, a part's own frames), the ctest `cli.library-parts`
(`library add --part`, `library check`, the case fetched, inserted and
listed).

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **Linked:** each body of the base feature takes its source's material
  and appearance as its own (`material`, `appearance` in the `bodies`
  query), and its entry of the base feature's `bodies` records them.
  When the link is read again (`update_links`, `update_link`,
  `update_library_parts` with another version or row), a body whose
  material is still the one its source gave takes the source's new one;
  a material set on the inserted body by hand (`set_body_material`) or
  by a material binding (`set_body_material` with `expression`) stays.
  Appearances follow the same rule. The bodies of a component replaced by
  a link to its saved design (`save_component_as_design` with `replace`)
  record the material and appearance they have of their own as given by
  the file, and follow it alike. So do those made of the default material
  of a component inside the replaced one: that material, and the
  appearance chosen with it, become the linked body's. A link shown by its
  envelope keeps its bodies' materials as they are.

- **A reference wing** (`source_use` of a [Wing
  Structure](solid-features.md#wing-structure-ribs-and-spars)): a body that the source
  design counts only as a reference is one here too, so the wing and its
  structure are not both in the masses, parts lists, exports and prints. Its
  entry of the base feature's `bodies` has `"reference": true`, and the wing's
  and its structure's have the same `wing`, a text that tells the wings apart
  when their bodies are copied (`copy_bodies`); a component
  linked with options takes it from the source as its part evaluates it. It
  is read again with the link.

### Placing on a hole frame > What a placed part shows

`mount_preview` with `"looks": true` also answers `looks`: what each body of
the part shows once it is inserted, for a picture of the part before it is in
the design (Place Component draws it so). One entry per body, in the order of
the bodies in the shape that `analysis_shape` `mount_preview` gives (the only
body itself, else a compound of them):

- `appearance`: the body's, as the `appearances` query lists one (without
  `bodies`, `faces` and `features`), in the row and the values asked for;
  null for the default look. It is the appearance `insert_component` gives
  the body.

## Shop drawings

| Command | Fields | Result |
| --- | --- | --- |
| `add_shop_drawings` | `bodies` (body uids; left out: every BUILD panel's bodies, every body a `wood_joint` joins and every body whose material is a wood or a wood-based panel (a Casework's panels too), in that order, each once), `name` (the drawing's; `add_drawing`'s next free `Drawing<n>`) | `drawing`, `name`, `sheets` `[{sheet, body, name, views, notes}]`; undo step `Shop Drawings <name>` |

### Views > Out-of-date views

- `add_drawing_view` with the whole design (`subject` left out or
  `design`) records the component's scope; with a list of bodies,
  `chosen`. `add_drawing` with a `layout` of the bodies shown records the
  whole design's; with `bodies` or `per_body`, `chosen`. Views of a
  design file without `subject` are pinned when it opens with the whole
  component's scope.

## Exporting drawings

| Field | Default | What |
|---|---|---|
| `path` | | the file; its extension (`.pdf`, `.svg`, `.dxf`, `.dwg`) gives the format |
| `format` | by the extension | `pdf`, `svg`, `dxf` or `dwg` |
| `bodies` | the shown bodies | uids or names; each where the design shows it (every placement of a component's body) |
| `sheet` | `A4` | `A4` … `A0` (ISO 216), `ANSI_A` … `ANSI_E` |
| `orientation` | `landscape` | or `portrait` |
| `scale` | `fit` | `fit`: the largest ISO 5455 scale (50:1 … 1:1000) at which the views fit ([The scale that fits the sheet](#the-scale-that-fits-the-sheet)); or `"1:2"`, `"2:1"`, a number (paper per model length) |
| `projection` | `third_angle` | or `first_angle` (ISO 5456-2) |
| `views` | `["front","top","right"]` | any of `front` (from -Y), `top` (from +Z), `right` (from +X), `iso` (from the front, right and above); Z is up |
| `section` | none | a section view: `{"analysis": "<Section Analysis>"}` (where it cuts) or `{"origin": [x,y,z], "normal": [x,y,z]}`; what lies on the normal's side goes, the view looks against the normal |
| `hidden_lines` | false | hidden edges dashed (not in the section views; the isometric view is laid out without them, [Hidden edges in isometric views](#hidden-edges-in-isometric-views)) |
| `tangent_edges` | false | edges between faces that meet smoothly, thin |
| `dimensions` | true | the width and height of each orthographic view, and one callout per hole size (`4x Ø6.6 THRU`, `CBORE Ø11 DEPTH 6.8`, a tapped hole by its thread; a thread along part of the wall with its own depth and the drill's size and depth on the line below, `M6x1 10` then `Ø4.92 15`) |
| `sketch_dimensions` | false | the distances, lengths, radii and diameters of the sketches whose plane faces a view square on, in that view; distances from a line and linear diameters only with a tolerance ([which kinds](sketch-constraints.md#tolerances-of-dimensions)) |
| `hole_table` | true | the holes each view shows end on, tagged per view (`A1`, `A2`, … `B1`), with X and Y from the view's lower left corner, size, depth and thread |
| `units` | the design's length unit | the unit of the values (`mm`, `in`, …), and of a DXF file's coordinates: the sheet in that unit of paper ([DXF units](import-export.md)); with `drawing` only the DXF file's unit (each sheet's own, else the design's, when left out) |
| `title` | `Untitled` | the design's name in the title block |
| `date` | today (UTC) | the date in the title block |
| `per_body` | false | a sheet per body: pages of one PDF, or SVG, DXF and DWG files `<name>-2.svg`, … |
| `exact` | true | exact edges; false: from a triangulation (quicker on large bodies). Some bodies are projected from a triangulation either way: [Exact and triangulated views](#exact-and-triangulated-views) |
| `drawing` | none | a drawing kept in the design (`D1` or its name, [Drawings in the design](#drawings-in-the-design)), written as it is: its sheets, views and title blocks; the fields above are then its own and refused, except `title` (where its sheets have none) and `units` (a DXF file's unit) |
| `sheet` | all | with `drawing`: one sheet's index (0 the first) |

**The answer:** `path`, `format`, `files`, `sheets`, `pages` (of a PDF; 1
otherwise), `sheet`, `orientation`, `scale` (`"1:1"`, of the first sheet)
and `scales`, `views` (per sheet), `bodies` and `body_names` (each body
drawn once), `placements` (the placements drawn over the sheets written,
each body once per occurrence path that places it: a component placed 100
times adds its bodies once to `bodies` and 100 times to `placements`; a
laid-out drawing draws each body at every placement the 3D view shows, a
hidden occurrence's left out), `dimensions`, `holes`, `hole_table_rows`,
`units` (of the values), `file_units` (DXF: the first file's length
unit), `polygonal` (a view came from a triangulation) and `warnings` (a
view that shows nothing, views that do not fit at the given scale, rows
the table had no room for, holes that could not be found).

## Bodies and components hidden in a view

What lies under a point of a view, named as `hide_placements` takes it:

| Query | Fields | Result |
|---|---|---|
| `drawing_body_at` | `drawing`, `view`, `at` (sheet mm); `picked` (optional): bodies picked on the view, a list as `hide_placements`' | `drawing`, `view`, `body`, `occurrence`, `name`, `occurrence_name`, `bodies`, `components`, `other_views` (`bodies` and `components`: counts); `body: null` and nothing more where no body lies |

The body is the one of the edge a click there picks
([What a click takes](#what-a-click-takes)), else of the cut face there, else
of the face nearest the eye. When it is one of the `picked` bodies, `bodies`
lists them all, each once. `components` are the
occurrences the `bodies` lie in; `other_views` counts the drawing's other
views that draw any of them. `body` is null where no body lies, on a cut
sheet and for a view that hides no bodies of its own.

### Feature definitions > Mesh bodies in surface operations

A mesh body (triangles without surfaces: STL and OBJ files, the face sets
of IFC files and the meshes of other imported models; `kind` `mesh` in the
`bodies` query) has no surfaces for the operations that intersect, offset
or round faces. The features refuse one before the geometry kernel gets
it (`features/surface_bodies.rs`), with an error naming the body:
`body F5.b0 (from Base1) is a mesh body (triangles without surfaces), which Combine cannot use; it works on solid and surface bodies`.

#### Feature definitions > Convert Mesh: mesh_convert > Faceted solid

With `"mode": "faceted"` the feature takes any closed mesh (a printed
part's STL file, not only a straight-extruded profile) and makes a **new
solid body** of planar faces (`features/mesh_convert/faceted.rs`):

- **The mesh body** stays as it was. `add_feature` (also at a timeline
  position) hides it in the same undo step (`document/mesh_convert.rs`),
  and refuses a faceted conversion that fails with `ConvertMesh1: <the
  reason>`, so that nothing changes and the mesh body stays shown.
  Editing, suppressing or deleting the feature later leaves the mesh
  body's visibility as it is. A Show When condition on the mesh body
  (`visible_when`) stays, but while a faceted conversion of the body is in
  the timeline (suppressed or not) it does not show the body, and the
  body's `warnings` (query `bodies`) say `show when: not followed while
  ConvertMesh1 replaces this mesh body`; once the feature is deleted, or
  edited to the analytic mode, the body follows the condition again.

### Import and export > STEP assemblies as components

A STEP file whose product structure places parts (two placed parts or
more in all) comes in through `import_file` as components unless
`"structure": "base"` (code: `core/model/src/exchange/assembly_import.rs`,
the reader `geometry/io` `read_step_structured`, the kernel's
`read_file_structure`):

- So repeated parts share their B-rep: the `bodies` query lists each
  part's bodies once, the `instances` query each placed copy, the design
  file holds each part's data once, and the view meshes it once.

- The result: `uid` and `name` of the first part's base feature,
  `bodies` (every part's, once), `"structure": "components"`,
  `components` (in the order they were made: `uid`, `name`,
  `occurrences` (uids), `feature` (the base feature, null for an
  assembly), `bodies` (count)), `occurrences` (the count placed), and
  `warnings` when something was left out. A file without such a
  structure, and `"structure": "base"`, give the result of one base
  feature, without `structure`.

#### Import and export > Colours of STEP and IGES files > Body and face colours on import

- The `bodies` query lists the body's `appearance` (and its faces'
  `face_appearances`); the base feature keeps the colour, which exports
  write.

### Import and export > Base features from shapes

An importer that builds bodies itself adds them without files:

- C++: `Document::add_base_feature(const ShapeList&, json)` with
  `{"name", "source", "operation", "participants", "bodies": [{"name",
  "color"}, …]}` (all optional; `bodies` by shape index). A `color` stays
  in the feature; only imports make appearances of colours.

- `Document::import_f3d(path, json)` imports the bodies of an .f3d/.f3z
  file without history, one base feature per body (`{"history": true}`
  also takes the `.smbh` blobs, `{"owners": true}` bodies of which only
  faces are saved, `{"text": true}` returns a summary instead of JSON;
  the import with the timeline: [.f3d import with the
  timeline](#f3d-import-with-the-timeline)). The file's mesh bodies come
  in after them, one base feature each, placed as the import with the
  timeline places them, with the physical material and appearance their
  records name; the report's `meshes` lists each: `source` (its
  container), `triangles`, `feature` (and `feature_name`, as the bodies
  in `imported`), `bodies`, `appearance` and `material` (the body's ids,
  null where none came in), or `error` for one that could not be read;
  `mesh_gaps` says what of their materials and appearances did not come
  in. The import is one undo step.
  `mitcad::bridge::f3d_bodies` (`core/cpp/bridge/exchange.hpp`, also
  callable from Rust) builds the bodies of an .f3d file into a
  `ShapeList` with their blob, record and build report.

### Import and export > Coordinates and placements of exports

Every format has the bodies where the design shows them:

- A body is placed by the shown occurrences of its component (each a copy
  in the file), by all of them when none is shown; a body of the root
  once, as it is. Without `bodies`, those of a component that [Remove
  Component](assemblies.md#remove-component-remove_component) took out are
  not written.

- `occurrence` (uids `O1/O4` or names `Arm:1/Pin:2`): only the placements
  by this occurrence and the occurrences in it. Listed bodies must be
  placed there (`Pin is not placed in Arm:1`); without `bodies`, the
  bodies it places. A hidden occurrence asked for is written.

### Import and export > Export of the visible bodies

`export` with `"visible": true` and no `bodies` writes only the bodies the
design shows: a body with at least one placement whose body and every
occurrence on its path are shown (the `instances` query's `visible`,
which also leaves out a hidden Bodies folder's bodies); with `occurrence`,
a shown placement within it. In the design's coordinates each body is
written at its shown placements; in the components' coordinates
(`coordinates: component`) once. The hidden bodies are left out, so a
design that keeps hidden alternatives of a body in the same place (an
older version, a body before a cut) gives a file with the shown body
alone; without `visible` every body is written.

The answer is the `export` answer: `bodies` lists the bodies written. A
3MF file leaves out shown sheet and empty bodies in `skipped`, as it does
for every body (a listed sheet body is refused instead). No body shown is
refused (`there are no visible bodies to export`) and nothing is written.
`visible` with `bodies` is refused (`give the bodies or visible, not
both`), and with `plates` or `plate` too (the print plates write the
bodies they hold: `leave out visible`).

In the application: File › Export's **Visible bodies (n)** for STEP, STL
and 3MF files without plates (`app/COMMANDS-3.md`, "Export: Visible bodies
for STL and 3MF"). Through MCP: `model_export` of an STL or a 3MF
without `bodies`, `plates`, `plate`, `occurrence`, `occurrences` and
`whole` sends `"visible": true` (with `dialect` and `on_bed` too); listed
`bodies` write hidden ones too, `"bodies": []` every body (`docs/mcp.md`).
`model_export` takes `display_state` too, for STEP, IGES, BRep, STL, OBJ,
3MF and USDZ: `{"name": "model_export", "arguments": {"path":
"review.stl", "format": "stl", "display_state": "Review"}}`.
The `export` command itself and `mitcad-cli export` keep writing every
body when none is listed. Code: `ExportPlacement::visible` and `Document::export_bodies`
in `core/model/src/exchange.rs`, the command's `visible` in
`core/model-api/src/exchange.rs`. Tests:
`core/model-tests/files-exchange/src/visible_export_3191_tests.rs` (the
mock kernel: STL and 3MF of three overlapping bodies with two hidden, a
hidden occurrence in both coordinates, nothing shown, the refusals),
`core/model-tests/files-exchange/src/visible_export_isolated_4280_tests.rs`
(a body isolated, an occurrence isolated, nothing isolated, an isolation
of hidden bodies only, the `instances` query's `shown`),
`cli.visible_export_reported` (`tools/cli/visible-export-reported-test.py`:
the reported design from the test files under `MITCAD_MITCAD_REPORTED`,
with the real kernel: the cut bevels the shown body, STL and 3MF of the
visible bodies hold that body alone, All bodies the hidden ones too) and
`cli.visible_step_export` (`tools/cli/visible-step-export-test.py`: STEP
AP214 and AP242 written and read back, with a hidden body, a hidden parent
and one placement of a component placed twice isolated).

### Import and export > 3MF

- Sheet and empty bodies cannot be printed: listed in `bodies` they are
  an error (`Surface is a sheet body; 3MF takes solids and mesh bodies`);
  when all bodies are written they are left out and listed in `skipped`.

### Import and export > USDZ

- **Hidden bodies:** without `bodies`, hidden bodies, bodies placed only
  by hidden occurrences and the placements of hidden occurrences are left
  out (`skipped`: `hidden`, `in hidden occurrences only`; empty bodies:
  `an empty body`). Listed bodies are written where they are shown, by
  all their occurrences when none is shown, as the other formats. An
  `occurrence` asked for is written even when it is hidden; hidden ones
  inside it are left out.

### Import and export > URDF

**Fields:** `path`, `package` (the ROS package's name: lower-case letters,
digits and single underscores, starting with a letter; by default the
file's name made one, `My Arm.urdf` → `my_arm`), `refinement` (as the other
mesh exports), `colors` (body uid or name: sRGB in [0, 1], over the
appearances), `effort` (default 100: N·m on turns, N on slides) and
`velocity` (default 1: rad/s, m/s), the limits URDF requires on `revolute`
and `prismatic` joints. The package is the whole design at the marker:
`bodies`, `coordinates`, `occurrence`, the print bed, slicer and animation
fields are refused, and so are `display_state` and `visible`: hidden
placements are left out without them, and Isolate, which `visible` follows
in the other formats, does not change a package.

**Result:** `path`, `format` (`urdf`), `folder`, `package`, `urdf` (the
file), `links`, `joints` (names, in the file's order), `meshes` (file
names), `bodies` (uids written), `skipped`, `left_out` (`joint`, `name`)
and `warnings` (in words).

### Import and export > Mesh files in a unit with a longest edge

The application's Save as Mesh (a body's or a component's context menu,
[user guide](../../../../docs/user-guide/import-and-export.md#save-as-mesh)) writes STL, OBJ
and 3MF files with `export`; these are its options:

- **A file per body** is an `export` of each body alone (its `bodies` one
  uid, with the `occurrence` it was chosen in): each file one piece, so
  each body lies on its own print bed face.

#### Import and export > Export Drawing Pack > What a design offers a pack: pack_items

**`pack_items`** (`{"name": "<the design file's name>"}`), on a computed
design: what it offers a pack. The answer has `name`, `stem`,
`part_number` (the root's `Part number` property, or null), `units` (the
design's length unit, the DXF files') and `rows`: the design's first,
then each component that places bodies or has drawings, then each body.
A row has `row` (`design`, `component`, `body`), `name`, `stem`,
`part_number`, `component` (a component row's uid; a body's component),
`body` (a body row's uid) and its items:

| Field | Items |
|---|---|
| `step`, `3mf` | an item (`{"kind": "step", "bodies": [...], "stem"}`), or null: the design's has no `bodies` (all of them, as File › Export…'s All bodies), a component's the bodies it places (its own and those of the components placed in it, without a [reference wing](solid-features.md#wing-structure-ribs-and-spars), which the item's `left_out` lists), a body's itself |
| `drawings` | the drawings of the design (all) or of the component (its own), each `{"kind": "drawing", "drawing", "name", "stem"}`; cut sheets are not offered; a body row has none |
| `flat_patterns` | the sheet-metal bodies of the row with a Flat Pattern that is valid (or none yet, which its export makes with a new item's settings), each `{"kind": "flat_dxf", "body", "name", "stem"}` |
| `face_stem` | a body row's: the stem of its faces' DXF files (`<stem> face`) |
| `faces` | a body row's planar faces, each face the kernel names and gives a plane of (as `export_face_dxf` takes it), the largest first (equal areas by name): `{"kind": "face_dxf", "body", "face", "name" (the body's), "index" (from 1 in that order), "area" (mm²), "stem"}`, the stem `<face_stem> <index>` (`face_stem` alone for a body's only planar face). So a design read without a window offers its faces as the one open in a window does |
| `notes` | why a kind is not offered, in words: `step` (`the design has no bodies`, `the component places no bodies`, `the component places only the wing that a wing structure is made in`), `drawings` (`the design has no drawings`, `the component has no drawings`, `drawings belong to the design or a component`), `flat_patterns` (`the design has no sheet-metal body`, `the component places no sheet-metal body`, `the body is not sheet metal`, `the Flat Pattern of Bracket is not valid`), a body's `faces` (`the body has no planar face`) |

#### Import and export > Export Drawing Pack > Writing a design's pack items: export_pack_items

**`export_pack_items`**: writes items of one design. The request:
`items` (each with `kind`, `path`, the fields of its kind and `replace`),
`title` (the design's file name: a drawing's title where it has none, as
its single export gives it), `colors` (the 3MF parts' colours by body
uid, the view's, as File › Export… gives them; filtered to the item's
bodies), `schema` (STEP, `ap214` default), `unit` (STEP, `mm` default),
`refinement` (3MF, `medium` default), `units` (DXF; the design's when
left out), `folds` (a Flat Pattern laid flat by triangulation: its fold
lines too; default false). Each item runs the command its single export
runs:

| `kind` | Command |
|---|---|
| `step` | `export` with `format: step`, `schema`, `unit` and the item's `bodies` |
| `3mf` | `export` with `format: 3mf`, `refinement`, `colors` and `bodies` |
| `drawing` | `export_drawing` of the kept `drawing` as `pdf` with `title` |
| `face_dxf` | `export_face_dxf` of `body`, `face` and `occurrence`, in `units` |
| `flat_dxf` | `export_flat_pattern_dxf` of `body` with `folds`, in `units` |

### Import and export > .f3d import with the timeline

The result: `file`, `design`, `items` (timeline items), `counts` (items
per outcome: `parametric`, `partial`, `fallback`, `skipped`), the
`verdict` of all its designs ([Import reports](#import-reports)) and
`report`, per design (`report.designs[]`):

- `items`: `index`, `name`, `type`, `outcome`, `features`, `verified`,
  `note` (the agents' text, with the sketch's ids) and `note_message`
  (the same in plain words, which the import report shows; [Notes in
  plain words](#notes-in-plain-words)), `component` when not the root,
  `geometric_deviation` (the largest distance in mm beyond 0.001 mm at
  which a lookup of its decoded inputs took the replay's geometry for the
  file's, when one did), `exact_retry` when it was tried again on the
  file's stored state before it (`state`, `bodies` (`keep` or
  `replace`), the replayed bodies `kept` and `replaced` and whether it
  `matched` there), `seconds` and `evaluated_seconds` ([The time of each
  item](#the-time-of-each-item)), `deviation` or `accepted_deviation`
  ([Deviating results kept at import](#deviating-results-kept-at-import));

- `bodies`: each of the file's stored solids with `file_volume`, the
  replayed body it matched, `volume_difference`, `max_deviation`,
  `relative_difference` (missing when the boolean differences did not
  finish in time, were left out because every sample lay within 0.01 mm,
  or gave more than the deviations allow), `file_faces` and
  `mitcad_faces` (the faces of both), `file_split_faces` (where the
  replayed body has fewer faces: how many of the file's are its splits
  and slivers that the replay need not make, faces narrower than the
  geometric tolerance and all but one of the pieces of a face the replay
  has whole);

#### Import and export > .f3d import with the timeline > Appearances and materials of an .f3d file

The report's `appearances`: `bodies`, `bodies_set` (the stored design's
solids, and those whose replayed body got the file's appearance),
`faces`, `faces_set`, `materials`, `materials_set`, `overrides`,
`overrides_set`, `not_in_design` (body records of bodies the stored
design does not hold: a snapshot blob's copies of bodies the history
holds, bodies taken by later operations), `hidden` and `hidden_set` (the
file's bodies whose light bulb is off, and those hidden; left out when
none), `appearances` (each made: `id`, `name`, `asset`, `schema`,
`preset`, `base_color`, `notes` on what MitCad's parameters do not hold
— translucency, emission, bump maps, an image's offset — and `texture`:
the image the colour comes from, as the file names it, with its `size` and
`offset` in mm and `rotation`; `maps`: the images of its other maps by
MitCad's map name, `roughness`, `normal`, `bump`, `cutout`; and
`missing_images`: those of all these images that the file does not hold,
left out when none; the others are the user's own, embedded in the
appearance unless a note says why not),
`physical_materials` (`asset`, `preset`, `name`, `category`,
`classification`, `density` kg/m³, `mitcad`, `bodies`) and `gaps` (what
did not come in, and why). The readable report gives a line
`appearances: bodies x/y, faces x/y, …`, and where images are missing a
line `appearance images not in the file: <appearance> (<image>, …), …`.
Left out when the file has none.

#### Import and export > .f3d import with the timeline > Dump IR features and their MitCad definitions

| IR `objectType` | MitCad | Fields |
|---|---|---|
| `FilletFeature` | `fillet` | each `edgeSets[]` item a set: `ConstantRadiusFilletEdgeSet` → `constant` (`radius`), `ChordLengthFilletEdgeSet` → `chord_length`, `VariableRadiusFilletEdgeSet` → `variable` (`startRadius`, `endRadius`; `midRadii` with `midPositions` → `mid`), an asymmetric set (`offsetOne`, `offsetTwo`, `isFlipped`) → `asymmetric` (`distance1`, `distance2`, `flip`; `offsetOne` on the face on the left of the file edge's direction, the other face with `isFlipped`, the other way round a guess the history may pick); `continuity` Curvature (or legacy `isG2`) → `curvature` with `tangencyWeight` → `tangency_weight`, except on an asymmetric set, which the file rounds with the conic whatever its flag says (that reading only after the conic ones, as a guess); `isTangentChain` → `tangent_chain`; `isRollingBallCorner` → `rolling_ball_corners`; entities that are faces → `faces`, a feature → its faces. a variable set takes `"law": "natural"` and, as one edge without a tangent chain, the `start_vertex` at the file edge's start point; a set with mid radii is matched within the plain tolerance. G2 and asymmetric sets and setback corners follow MitCad's own conventions, so they are matched against the history within 0.5 %; what the kernel cannot build falls back |
| `ChamferFeature` | `chamfer` | `EqualDistanceChamferEdgeSet` → `equal_distance`; `TwoDistancesChamferEdgeSet` → `two_distances` with `reference_face` = the face left of each edge (sets split by face), `isFlipped` → `flip`; `DistanceAndAngleChamferEdgeSet` → `distance_angle` with `reference_face` = the face right of the edge, `isFlipped` → `flip`; `cornerType` `ChamferCornerType`, `MiterCornerType`, `BlendCornerType` → `corner` `chamfer`, `miter`, `blend` (miter and blend matched within 0.5 %) |
| `ShellFeature` | `shell` | `inputEntities` faces → `faces`, a body → none; `insideThickness`, `outsideThickness`, `isTangentChain`, `shellType` RoundedOffset → `rounded` |
| `DraftFeature` | `draft` | `inputFaces` → `faces` (one feature per body), `plane` (a planar face or a plane) → `plane`, `draftDefinition.angle` → `angle`, `isTangentChain` → `tangent_chain`; `flip` for a face (the `.f3d` file pulls out of the material) or `_ipt_flip` (the `.ipt` decoder's, from the pull direction it read), the other way a guess after it; a second angle and a parting-line draft about one face as guesses; a zero angle, several neutral faces or parting faces → fallback |
| `OffsetFacesFeature` (Press Pull) | `offset_face` | `faces` (one feature per body), `distance` |
| `DeleteFaceFeature` | `delete_face` | `deletedFaces` by their names (one feature per body); the faces are found among the replay's by a point on them |
| `ReplaceFaceFeature` | `replace_face` | `targetFaces`: a construction plane → `plane`, one face → `face` (a planar face of a body the replay lacks → a fixed plane), all faces of one body or a body → `body`. Dumps do not record the faces replaced (`sourceFaces` or `inputFaces` are read when a dump has them): the history gives them, the faces of the body the next state changed whose points are not on its faces in that state; listed in full with `tangent_chain` false. Matched against the history within 0.5 %; without a history, or with a target the replay lacks (a curved face of a surface body), fallback |
| `SplitBodyFeature` | `split_body` | `splitBodies` → `bodies`, `splittingTool` → plane / face / body / sketch (a plane the file does not keep comes with the geometry it kept), further tools of the file's selection (`splittingTools`) → `more_tools`, `isSplittingToolExtended` → `extend`; IR body names after the step name the pieces |
| `RemoveFeature` | `remove_body` | `itemToRemove` (a body) → `bodies`; the body leaves the history's states from the replay's on |
| `SplitFaceFeature` | `split_face` | `facesToSplit` (a point on each piece) → `faces` (one feature per body), `splittingTool` (a sketch, a construction plane or a face) → `tool`; without the faces the history gives them, else fallback |
| `CombineFeature` | `combine` | `targetBody` → `target`, `toolBodies` → `tools`, `operation` (Join/Cut/IntersectFeatureOperation), `isKeepToolBodies` → `keep_tools` (tools consumed: the history's copies of them are left out from the combine's state on); `isNewComponent`: the combine goes into the component the import puts the item in |
| `MirrorFeature` | `mirror` | `patternEntityType` + `inputEntities` → `objects` (Faces → faces of one body, Features, Bodies; not Occurrences), `mirrorPlane` (origin `XY`/`XZ`/`YZ` → origin plane; other construction planes → a fixed plane from `geometry`; face fingerprint → face), `isCombine` → `combine` (the stream decoder's, then the other way as a guess; not given: separate copies, then joined), `patternComputeOption` → `compute` |
| `RectangularPatternFeature` | `rectangular_pattern` | `directionOne/TwoEntity` → axes (origin X/Y/Z, edge, fixed from `directionOne/Two` when the entity is null or a sketch line), `quantityOne/Two`, `distanceOne/Two`, `isSymmetricInDirectionOne/Two`, `patternDistanceType` (Extent/Spacing), `patternComputeOption`, `suppressedElementsIds` → `suppressed_elements` matched by `outputs.patternElements[].transform`; without directions (the oldest item version) the history checks guesses: direction one along an origin axis, two across it at 90°, 60° or 120°, both symmetric or not (`core/import/docs/f3d-history.md`). For this and the circular and path patterns, tapped holes among the features come with their threads, then (inferred) without them: a pattern whose copies the file keeps as plain bores |
| `CircularPatternFeature` | `circular_pattern` | `axis` (a sketch circle or arc: the axis through its centre, the line the stream decoder's `_f3d_axis` gives where the sketch faces the other way; an axis entity not found: that line), `quantity`, `totalAngle` → `angle`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds` |
| `PathPatternFeature` | `path_pattern` | `inputEntities` → `objects`, `path` (one sketch curve → `{"sketch", "curve"}`, lines and arcs of one sketch → `{"sketch", "curves"}`; edges are not translated), `quantity`, `distance`, `patternDistanceType`, `startPoint` → `start`, `isFlipDirection` → `flip`, `isOrientationAlongPath` → `along_path`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds`. The stream decoder gives the flip, orientation and symmetry, and instead of `startPoint` the patterned objects' centre → `start_point`; a pattern of features that made no body → `combine`. Where a flag is not given: the default, then the other way as a guess the history checks ([core/import/docs/f3d-history.md](../../../import/docs/f3d-history.md#path-patterns-mitcad468)) |
| `MoveFeature` | `move` | bodies of `inputEntities`; `transform` (rigid, cm) → `free` matrix, or `moveFeatureDefinition` (`TranslateXYZ`, `TranslateAlongEntity`, `Rotate`, `PointToPoint`, `PointToPosition`) to keep it editable; moves of faces are unsupported |
| `CopyPasteBody` | `move` with `copy: true` | `sourceBody` (decoded from the file's item inputs), an identity `free` move; a cut and paste into another component is not translated, and one whose body the file lost keeps the cached result |
| Align (not in the API) | `move` (`free`) or `align` | |
| `ScaleFeature` | `scale` | `inputEntities` (bodies), `point` (origin point → origin, vertex, else fixed), `isUniform`, `scaleFactor`, `xScale`, `yScale`, `zScale`; `_about_centre` of the `.sldprt` decoder → a `construction_point` `body_center` of its body before the scale, which is about that point |
| `SurfaceCutFeature`, `SurfaceTrimFeature`, `SurfaceExtendFeature` of the `.sldprt` decoder | `split_body` with `keep`; a `trim_surface` per trimmed surface; `extend_surface` | [core/sldprt](../../../sldprt/README.md#what-the-history-reads-since-mitcad6547) |
| `Box/Cylinder/Sphere/TorusFeature` | `box`, `cylinder`, `sphere`, `torus` | sizes from `parameters.model` by `createdBy` (`DistanceX` the width and `DistanceY` the length of a box); the placement (not in the API) from the stream decoder: `plane` (the plane or face), `frame` and `placement` (4x4 matrices in cm: the point `p` of the primitive's own frame is at `frame * placement * p`; the box's width along its x, its length along y, its height along z; the cylinder's, sphere's and torus' base or centre at the origin, the axis z), `operation`, `participantBodies`, a torus' `torusPosition`; the matrices are expressed in the frame MitCad gives the plane (a box whose edges run along it and whose base lies in it, an axis along its normal), a face the replay has not (the history state lacks it) by the replay's planar face in the same plane |
| `SweepFeature` | `sweep` | `profile` → `profiles` (as for extrude), `path` → `path`, `guideRail` → `guide_rail` with `rail_point` `plane`, `orientation` (Perpendicular/ParallelOrientationType), `twistAngle` → `twist_angle`, `taperAngle` → `taper_angle`, `profileScaling` (SweepProfileScale/Stretch/NoScalingOption) → `profile_scaling`, `distanceOne`/`distanceTwo` → `extent` `partial` unless both 1, `isDirectionFlipped` → `flip` (with a guide rail the other way first; then the other direction where a partial extent or a rail makes it differ), `operation`, `participantBodies`; `guideSurfaces` → `guide_surfaces` (each face found by its fingerprint, as other face inputs, with every piece of it the replay splits; a `guideRail` given with them is not used; perpendicular only; faces without geometry → fallback); a path or guide surface on another component's body → `body_links`, the sweep in its profile's component; a path edge the replay splits → its pieces in order; `extent` FullExtents and `isSolid` false → fallback. From the stream decoder, which gives a profile's sketch only and neither `orientation`, `profileScaling` nor `isDirectionFlipped`, the history picks among the sketch's regions, `distanceTwo` 0 as none or as given, both directions, perpendicular then parallel (scale, then stretch and none with a rail) |
| `LoftFeature` | `loft` | `loftSections[]` by `index`: `entity` a profile → `profile`, a face → `face`, a path of a body's edges (`PathEntity` items of `BRepEdge`s, or one edge; the section of tangent and smooth conditions) → `face`, the face of that body the edges go round (each of them borders it and it has no others), a sketch point, a construction point or a vertex → `point`; first and last `endCondition`: `LoftFreeEndCondition` → none, `LoftPointSharpEndCondition` → `point_sharp`, `LoftDirectionEndCondition` → `direction` (`angle`, `weight`, `"fit": "quarters"`), `LoftTangentEndCondition` → `tangent`, `LoftSmoothEndCondition` → `smooth`, `LoftPointTangentEndCondition` → `point_tangent` (`weight`); `centerLineOrRails` with `isCenterLine` → `centerline`, else `rails`; `isClosed` → `closed`, `isSolid` false → `surface`; `operation`, `participantBodies` (the IR has no ruled loft). A loft with end conditions or rails is kept when it matches the history within 0.5 % (see [loft](sweeps-surfaces.md#loft)). A profile without its area (the stream decoder gives its sketch only) is each of the sketch's regions in turn, the history picking, at most twelve choices of all sections |
| `PipeFeature` | `pipe` | `path`, `sectionType` (Circular/Square/TriangularPipeSectionType) → `section`, `sectionSize` → `size`, `isHollow` with `sectionThickness` → `thickness`, `distanceOne`/`distanceTwo` → `extent`, `operation`, `participantBodies`. Without `sectionType` and `isHollow` (the stream decoder): a solid circle first, then hollow with `sectionThickness`, square and triangular, the history picking |
| `CoilFeature` | `coil` | the sizes (`parameters.model` by `role`), `coilType` (`PitchAndRevolution`, `RevolutionAndHeight`, `PitchAndHeight`, `SpiralCoilType`) → `helix`, `sectionType` → `section`, `sectionPosition` → `section_position`, `isClockwise` (the default is true: a right-handed helix) → `clockwise` (inverted), `angle` → `angle`, `plane`, `frame` and `placement` as for the primitives (the coil must rise along the plane's normal and start on its x axis), `operation`, `participantBodies` |
| `RibFeature`, `WebFeature` | | not translated (fallback): no inputs are recorded besides thickness and depth |
| `RibFeature` of the `.ipt` and `.sldprt` decoders | `rib` | `ribCurves` (`PathEntity` items of sketch curves in order along the chain) → `curves`, `thickness`, `thicknessLocation` → `thickness_location`, `extent` (`to_next` or `depth`), `_ipt_flip` (the decoder's flip that grows the rib to the side the file's does) → `flip`, the other side as a guess after it, `extendEnds` → `extend_ends`, `participantBodies` → `participants`; `_ipt_rib_error` (what the decoder could not settle) → fallback |
| `BoundaryPatchFeature` of the `.ipt` decoder | `patch` | `profile` (profile references measured by area and centroid, as an extrusion's) → `profiles`, the sketch's regions picked as an extrusion's are; regions alike as guesses |
| `SpurGearFeature` of the `.ipt` decoder | `sketch`, `extrude`, `circular_pattern` | a generated spur gear's teeth: the sketch of the gap between two teeth on `startPlane` (origin or construction plane, by `frame`), its points dimensioned with `numberOfTeeth`, `tipDiameter` and `rootDiameter` so that the teeth follow the parameters, each flank one arc through three points (half a gap of 1/8, 1/4 and 3/8 of the pitch on the root circle, 5/9 of the way out and on the tip circle); its cut by `width` against the plane's normal, `participantBodies` → `participants`; the cut's pattern about `axis`, `numberOfTeeth` → `quantity`, over a full turn. The item is all three features; `_ipt_gear_error` → fallback |
| `ThreadFeature` | `thread` | `inputCylindricalFaces` (resolved through `point_on_face`) → `faces`; `threadInfo`: `threadType` ISO Metric profile and other metric `M` sizes → `iso_metric`, ANSI Unified → `unified`, BSP Pipe Threads → `whitworth` with `G <size>-<tpi>` → `G <size>`, NPT and ANSI Taper Pipe Threads → `npt`, ISO Taper → `iso_taper`, others fallback; `threadDesignation` → `designation`, `threadClass` → `class` when MitCad lists it for the face's side (else left out), `isRightHanded` → `right_handed`; `isModeled` true → `modeled` with `diameters` from `majorDiameter`, `minorDiameter` and `pitchDiameter` and the `angle` the next history state shows on each face (one `thread` per face; Whitworth and ISO 7-1 fall back); a taper pipe thread (`isTapered`, the stream decoder's `_f3d_taper`) takes `diameters` where it starts: the pitch diameter at its small end grown by the taper over its length, the height above and below it, tried first without sizing the faces; `isFullLength` false → `length` (`threadLength`), `offset` (`threadOffset`) and `location` (`threadLocation`, swapped where MitCad's cylinder axis runs against the face's `geometry.axis`). First with an `offset_face` of each face to the thread's major (external) or minor (internal) diameter, as the file sizes threaded faces, and one of each chamfer at the face's ends (a cone about its axis from an end circle, narrowing away from a shaft, widening away from a bore) by the radial step times the cosine of its angle to the axis, so that it moves along the radius with the face as in the file; a rounding at the face's ends (a torus about its axis centred in an end's plane, its tube meeting the face along the end circle, with one other neighbour) keeps its radius and moves with the face, as the file moves the fillet under a screw's head: a `delete_face` of it before the offset and a `fillet` of the edge between the face and that neighbour with its radius after; then with a tube between the two radii (`cylinder`s and `combine`s) cut from or joined to the body, then without |
| `HoleFeature` tapped (`holeTapType` Tapped) | `hole` + `thread` | the hole with its diameter (then `tappedHoleInfo.minorDiameter`), and a `thread` on `hole<i>.wall` with the size of `tappedHoleInfo` (as for `ThreadFeature`; for `thread.isModeled` modelled with its diameters and the angle the thread's state shows on each wall, measured on the hole made alone first, one `thread` per angle), and for `thread.isFullLength` false `length` and `offset` from the hole's start (`low_end`); a taper pipe thread (cosmetic too) with its `diameters` at the start and `low_end` (the hole's start); then the hole without the thread. The stream decoder takes a hole's thread from its sub-items, else the thread that names the hole; a modelled or taper pipe thread's operations end the hole's state |
| `HoleFeature` | `hole` | `position` (the stream decoder: every point of `_f3d_positions`) on the planar face named by `holePositionDefinition` or through the point, `holeType` Simple/Counterbore/Countersink with `counterboreDiameter`/`Depth` or `countersinkDiameter`/`Angle`, `holeDiameter`, `tipAngle` (180° → `flat`), `extentDefinition` `DistanceExtentDefinition` → `distance`, `ThroughAllExtentDefinition` or `AllExtentDefinition` → `through_all` (others fall back; with the stream decoder's `_f3d_through_all` through all first, checked by the history), `isDefaultDirection` false → `flip`; one hole whose `holePositionDefinition` (`PlaneAndOffsetsHolePositionDefinition`) gives two edges and their distances → `face_offsets` first, on a cylindrical face one face and a distance from it → `cylinder_offset` first, unless the hole they give does not lie where the item's state has its hole (points round the inside of its wall in the state's material) while the point's does: then after the point; a tapped hole's modelled thread is checked against the thread's own state (the hole's last); without a position, the holes the history shows (tried after the decoded definitions) |
| `Joint` | `joint` | in the component its occurrence paths start in (`_f3d.context_component`); `occurrenceOne` → `a`, `occurrenceTwo` → `b` (`_f3d.path` of occurrence objects → occurrence uids, occurrences of components of other documents included: they are occurrences of empty components; a level inside one leaves the joint out); each side's stored frame (`_f3d.frames`, else `geometryOrOrigin*`) on geometry of the side's component that gives it (a joint origin, construction geometry, a circular edge, a planar face or a face of revolution, with a `frame_override` for the rest; on a component of another document its `"origin"`), else a fixed plane; `jointMotion` → `kind` (`slide_axis` by the motion's slot), the values the motions have where the file places the occurrences (from the frames: a joint that cannot hold there is not added), `rotationLimits` → `rz`'s and `slideLimits` → the slide's `limits` where they hold those values (else left out), the values → `position` where the rest value is another; `_f3d.opposed` → `flip`, `angle` → `angle`, `offset` → `offset` (an offset the file stores rounded takes the placements' value), `offsetX`/`offsetY` move `b`'s origin. Kept only where every occurrence stays where it was or goes where the file places it after the item or at the end of its timeline (the occurrences' `_f3d.placements`, else its last captured position, else its stored transform); else an `as_built_joint` of the placements with a warning ([core/import/docs/f3d-components.md](../../../import/docs/f3d-components.md#joints)) |
| `AsBuiltJoint` | `as_built_joint` | `occurrenceOne`/`Two` → `a`/`b`, `relative` from the placements at its point of the timeline (`_f3d.placements` checked against them, a warning where they differ), `jointMotion` → `kind`, its motion frame `origin` the recorded frame (on geometry of `b`'s component, else of `a`'s, else fixed on `b`), its limits where the recorded placement is the file's and they hold 0 (a rest value other than 0 → `position` 0) |
| `RigidGroup` (an as-built joint of motion type 11) | `rigid_group` | `occurrences` → the occurrences of its component they are or are in (members below the top level and inside components of other documents move with them); with the component's own geometry among them, rigid `as_built_joint`s of each to it |
| `JointOrigin` | `joint_origin` | in the owning component: `geometry` → geometry that gives the frame before `angle` and `offsetZ` (`"origin"` for the component's origin point, a face or edge, else a fixed plane), `angle` → `angle`, `offsetZ` → `offset`; checked against the file's frame, else that frame fixed |
| `GroundOccurrence` | | `occurrence` → the occurrence is grounded; with `isGrounded` false (an unground item) it is freed again: an occurrence ends grounded where its last ground item grounds it |
| `Snapshot` (captured position) | `capture_position` | one per component whose occurrences it places: `positions[]` (`occurrence` paths from the item's component, `transform` there; for a captured position of joints' values, the occurrences whose `_f3d.placements` name it) → each occurrence at its placement in its parent; positions inside components of other documents and of grounded occurrences are left out (`partial`) |
| `GeometricRelationship` | `constraint_set` | in the component its rows' paths start in, a row per decoded constraint (`rows[]`): side two → `a`, side one → `b` (a point or an axis on a plane: it → `a`, the plane → `b`); each frame (`_f3d.frames`) on geometry of the component the path ends in that gives its plane, axis, circle or point (nearest the picked point first), else fixed geometry with the frame; on a component of another document fixed geometry there; two planes, a plane and a circle, a point or an axis on a plane, two axes → `align`, two circles → `insert`, a centring → `center` (`a`, `a2`, `b`, `b2`), an angle → `angle`; `flip` and the sign of `offset` (the parameter, negated where MitCad's normal is the other way) from the references where the file places the occurrences; a side inside a component of another document whose document is not linked goes on that component's occurrence in this design, its frame moved by where the file places the side's own occurrence inside it (the placement kept with its faces and edges, `_f3d.context`); rows that do not hold there, sides inside components of other documents without that placement and circles on components of other documents are left out with the reason ([core/import/docs/f3d-components.md](../../../import/docs/f3d-components.md#assembly-relationships)) |
| `TangentRelationship` | `constraint_set` | one `tangent` row between the planar, cylindrical or spherical faces the file's points lie on (`flip` where they touch inside); else left out with the reason |
| Items the stream decoder names by their class only (`ComponentInsert`, `Group`, `FlangeFeature`, ...) | | those without geometry are skipped with what they are, the others are not translated (fallback) with the reason ([core/import/docs/f3d-components.md](../../../import/docs/f3d-components.md#items-without-a-translation)) |

#### Import and export > Import reports > Row statuses and the verdict

- Each row (an item of `items`, the replay's `bodies` against the
  file's, an `.ipt` part's `imported` and `skipped` bodies, an assembly's
  `files`, an IFC file's `products`, a SolidCraft design's `features` and
  `joints`, a building project's `import.levels`, a drawing's or a `.3dm`
  model's `components`) gets `row_status` (`ok`, `warning`, `error`) and
  `row_status_message`, what it means in plain words ("came in fully
  parametric", "came in as a fixed body: its history could not be
  replayed", "matches the file's body (volume +0.0002 %)").

- The replay's `bodies` also get `name` (the body's name, without its
  uid), and the replayed bodies the file does not have are listed as
  `extra_body_rows` (`name`, `row_status`, `row_status_message`).

#### Import and export > Import reports > The time of each item

The `.sldprt` part report (`import_sldprt`'s `report`) gives the times
in its history's `replay.items` (`index`, `type`, `outcome`, `seconds`,
`evaluated_seconds`), and the part's `step_seconds` on the import's
clock: `stored_bodies` (the stored bodies built), `history` (the feature
history read, replayed, compared and, when not kept, undone) and `rest`
(the stored bodies taken in, the checks, the report). The ctests
`sldprt.corpus.*` print both for every part of 30 s or more, by its
content's id. Each of its `bodies` has `build_steps` too: where that
body's build went, in words (each step in seconds, the build before
healing split into curves, surfaces, rolling-ball blends walked and
faces' loops walked, and the edges healing projected by surface kind);
the corpus ctests print it for a slow part's bodies of 100 stored faces
or more. A part that took 30 s or more, or ran over its time
limit, in the run before is imported with the trace
(`MITCAD_IMPORT_TRACE`, kept in the test's work folder as `<content
id>.trace.log`); the test prints the trace's gaps of 2 s or more (at
most 40, the line before and after each) and its last line, with the
part's file name and stem replaced by `<part>`. A slow part's slow step
so is named in the next run of the test, with no run of its own; the
trace changes no result.

### Import and export > The replay's result

The final comparison of a history replay (`.f3d`, `.ipt` with its
history, an `.iam`'s parts) runs after its last fallback, which brings
the file's stored bodies in where the replayed ones differ; the bodies
compared then match because they are the file's own. Each replayed
design's report (`import_f3d`'s `report.designs[]`, `import_ipt`'s
`report.design`) says what its replay came to:

- `replaced` (when the result is `replaced`): `bodies` (the places, from
  1 in the order of `bodies`, of the stored bodies the last step brought
  in), `taken_out`, `sheets`, `fallbacks` (timeline indices),
  `first_deviation` (the timeline index of the first item whose result
  deviates from the file's) and `cut_short_at`;

- each row of `bodies` the last step brought in has `stored: true`, and
  its `row_status` is `warning` ("came in as the file's stored body: the
  replayed body differed");

#### Import and export > FreeCAD import (.FCStd) > The FreeCAD import's result

The result: `file`, `design` (the document's label), `items` (objects),
`bodies`, `counts` (objects per outcome: `body`, `component`,
`occurrence`, `parametric`, `partial`, `fallback`, `included`,
`skipped`) and `report`:

- `program_version`, `schema_version`, `units`, `objects_by_type`;

- `items`: per object `index`, `name`, `label`, `type`, `outcome`,
  `note`, `bodies`, `component`, `stale` when its stored shape may be out
  of date;

- `bodies`: each with its `object`, `file` when from another document,
  `uid`, `name`, `component`, `kind`, `volume`, `area`, `center` in its
  component, `color`, `visible` (and `appearance`, `face_appearances`);

- `appearances` (the colours made);

- `placed`: where each body, part, link and array element of the
  document shows its geometry: `path`, `bodies`, world `volume`, `area`
  and `center`;

- `components`, `occurrences`, `files` and `missing_files` (linked
  documents), `stale`, `warnings`;

- `sketches`: per sketch `object`, `label`, `outcome`, `feature`,
  `component`, `plane`, FreeCAD's `geometry` and `constraints` counts,
  MitCad's `entities`, `mitcad_constraints`, `dimensions`, `error` of the
  solved points, `dropped`, `notes`, `dimension_sources`, `expressions`,
  `shape` against the stored shape, and the profile curves' `edges`,
  `length` and world `center`;

- `features`: the history in timeline order, per object `object`,
  `label`, `type`, `body` (its PartDesign Body), `outcome`, `features`
  (the MitCad features made), `mitcad` (their type), `check` against the
  stored shape (`volume`, `area`, `center`, `solids` and FreeCAD's,
  `distance`, `pass`), `notes` (which reading was kept, or why it fell
  back) and a fallback's `fallback_group`: `missing` (a translation
  MitCad does not have yet: the reason says "not translated"),
  `no_counterpart` (a scripted object, a plain shape, or one FreeCAD
  failed itself), `other` (translated, but it did not build or give
  FreeCAD's shape); the readable report counts them (`fallbacks by
  group: …`);

- `parameters`: per parameter `name`, `source`, `object` and its `cell`,
  `property` or `constraint`, `describe`, FreeCAD's expression
  `freecad`, MitCad's `expression`, `value`, `freecad_value`, `outcome`
  (`parameter`, `value`, `mismatched`, `skipped`) and `note`;

- `expressions`: every expression FreeCAD binds to a property: `object`,
  `path`, `expression`, `mitcad`, `outcome` (`parameter`, `expression`,
  `value`, `mismatched`, `unused`) and `note`;

- with `reference`, `reference`: `checked`, `differences`, `pass`
  (volumes of solids and areas within 1e-9 relative, world centres of
  mass within 1e-6 mm, places with bodies of the history
  (`placed[].replayed`) within the replay's 1e-6; sketches' edge counts,
  lengths and centres within 1e-6 relative; parameters' values against
  FreeCAD's values of the cells, properties and constraints within 1e-9
  relative). A place of stored shapes also has `placed[].fixed`: their
  `volume`, `area` and `center` with the kernel's plain fixed-point
  integration, as the dump measures; where the dump's measures are those,
  a difference is listed as not compared (MitCad integrates faces bounded
  by B-splines of many spans more exactly).

#### Import and export > .ipt import > Options and result of the .ipt import

The command's result: `file`, `design` (the part number), `bodies` (the
number imported) and `report`: `format` (`ipt`), `part_number`,
`material`, `mitcad_material` (the material set, or null), `release` (the
release that saved the file, as it says), `units` (the document's new
length unit, or null) and `unit_code`; `records` (each B-rep record:
`source`, `asm_version`, `bodies`, `history_states` (the states of the
ASM history the record carries), `truncated`); `imported` (each body:
`source` `<segment>#<record>/<body>`, `solid`, `valid` (OCCT's checker),
`volume`, `raw_volume` (before the solids were oriented), `area`,
`faces`, `issues`, `messages` (the builder's, with what the checker
finds wrong), `feature` (its uid; with the history the feature that made
the body), `feature_name` (its name for a person, the one the import
report dialog shows), `bodies` with `uid`, `name`, `kind`; with the
history it lists the document's bodies after the replay); `skipped`
(bodies not built: `source`, `error`); `geometry` (the import of the
stored bodies only: `bodies`, or why there are none: `none` in the file,
or listed bodies `not found`); `warnings`; `seconds` {`read`, `build`};
and with `reference`, `reference`: `file`, `step_solids`, `solids`
(pairs: `step_body`, `step_volume`, `step_area`, `body`, `name`,
`volume`, `area`, `volume_difference`, `area_difference`),
`unmatched_step`, `unmatched_bodies`, `max_difference`, `max_relative`,
`valid`, with `deviation` `max_deviation`, and `pass` (every STEP solid
and every imported solid matched, all within `max_relative`, every
imported solid valid).

With the history the report adds `history` (true), `parameters` (the
definitions segment's parameter records: `records`, `model`, `user`,
`outside` (not the part's: annotations, reference dimensions, features'
own tables), `internal` (`RDxVar<n>`), `unread`), `expressions`
(`translated`, `agree`: evaluated to the stored value, `differ`,
`not_translated`, `computed` (parameters whose value the model computes,
not their expression: the stored value comes in), each `name: why`),
`features` (items with a history state), `features_with_states` (of
them, those whose state the history has), `counts` (items per outcome),
`design` (the importer's report: `items`, `parameters`, `history`,
`bodies`, `warnings`, as for `import_f3d`), `design_text` (its text),
`replayed` (false when the hang watchdog gave up on the replay outside
its items, so that the stored bodies came in without the timeline) and
`seconds` {`read`, `import`}.

### Import and export > .iam import

`{"cmd": "import_iam", "path": "assembly.iam", …}` (also `import_ipt` with
an `.iam` file; C++ `Document::command`, or `Document::import_iam(path,
json)` for the report alone) imports an `.iam` assembly (stage 4;
`core/ffi-imports/src/iam_import.rs`, the reader is
[core/ipt](../../../ipt/README.md#assemblies)):

- Components placed absurdly far from the rest, so that Fit leaves them out
  of the view, stay where the file has them; one warning says how many, its
  notice's `places` are their occurrences, and the report's
  `far_components` has their `count` and per component its `occurrence`,
  `name`, `bodies` and `distance` (mm).

- Progress: every referenced file is resolved before the first part is
  imported, so that the parts are counted. With `MITCAD_IMPORT_TRACE` set
  each part file is traced on standard error, `import: [<s>] part <n> of
  <m>: <file>` when its import starts and `import: [<s>] part <n> of <m>:
  <file>: replayed in <s> s` (or `bodies`) when it is done; `<m>` counts
  the part files found. A part's replay traces its items as the `.ipt`
  import does, between those lines.

The command's result: `file`, `occurrences` (placed) and `report`:
`format` (`iam`), `release`, `units`, `unit_code`; `occurrences` (counts:
`placed`, `suppressed`, `hidden`, `of_missing_files`, `not_placed`,
`without_file`, `without_placement`, `copied`, `not_rigid`: a placement
that is not finite or flattens space, placed at the origin); `parts`
(part files: `files`, `imported`, `missing`, `failed`,
`identity_confirmed`, `identity_differs`, `replayed`, `as_bodies`,
`copied_after_replay` (members of `as_bodies` whose only placements are
copies of replayed bodies); `without_geometry`: parts whose files hold
no bodies, `without_geometry_reported`: of them those an assembly's
translation report says something of, `bodies_not_found`: parts whose
result lists bodies not found); `history` (the option); `light_bulbs`
(totals over the replayed part definitions, each counted once regardless
of the number of occurrences; `sketches_shown` / `sketches_shown_in_file`
and `construction_shown` / `construction_shown_in_file`: of the items
whose light bulb the file tells, those shown after the import and those
the file shows, `differ_from_file`: those that differ; `copied` and
`copies_differ`: the parts' sketches and construction features copied
into the assembly's components, and of them those shown or hidden
otherwise than in the part); `assemblies` (sub-assembly files);
`resolution` (files per way they were found); `files` (each: `saved`,
`path`, `found` (`as saved`, `relative to the assembly`, `by the saved
path's tail`, `by name`, `as chosen`, `in a searched folder`,
`missing`), `found_by` (the same as a key: `saved`, `relative`, `tail`,
`folder_tree`, `chosen`, `searched`, `missing`), `search_path` (the
folder of `search_paths` it was found in), `kind`, `status`,
`identity`, `occurrences`, `component`, `translation` (what the
translation report of an assembly converted from another format says of
a part without geometry), and for parts `part`: the part import's
`bodies`, `solids`, `valid`, `not_built`, `history` (the part's design
was read), `outcome` (`replayed`: its design replayed and copied into
the component; `bodies`: placed without its design history),
`copied_after_replay` (true when only mirrored or scaled copies of
replayed geometry were placed, omitted otherwise), `reason` (why
`bodies`: the placements mirror or scale the part, `the stored bodies
chosen` without `history`, `the part has no design history`, `the replay
failed: <error>`, `the replay hung: <notes>`; null when replayed),
`items` (the replay's timeline items), `verified` (of them, those
checked against the part's history), `parameters` (made), `counts`
(items per outcome), `features`, `hangs` (the watchdog's notes),
`warnings` (how many), `units`, `material`, `geometry` (as
`import_ipt`'s), `light_bulbs` (as `import_ipt`'s, for replayed part
definitions), `seconds`); `display`, `boxes`, `centers` (each
`compared`, `agree`, `worst` in mm, `failures`); `pass` (every display
and range box check agrees); `occurrence_list` (each placed or
suppressed occurrence with its path name, `file` index, `occurrence`
uid, `grounded`, `hidden`, `copied`, `checks`); `warnings`; `seconds`.

### Import and export > IFC import

The command's result: `file`, `products`, `bodies` and `report`:
`format` (`ifc`), `file`, `schema` (`IFC2X3`, `IFC4`, `IFC4X3`),
`schema_name`, `view_definition`, `originating_system`, `project`,
`length_unit`, `angle_unit`, `units` (the document's units when set),
`products` (each: `id`, `global_id`, `kind`, `class`, `name`,
`outcome`, `component`, `bodies`, `occurrences`, `features`,
`parametric` and `stored` (item kinds), `volume`, `quantity`,
`quantity_difference`, `notes`), `outcomes` (products per outcome),
`maps` (each: `map`, `name`, `component`, `occurrences`, `bodies`,
`volume`, `notes`), `components`, `storey_planes`, `grid_axes`,
`appearances`, `features`, `bodies`, `quantities` (`compared`, `agree`,
`worst`, `differ`), `total_volume` (mm³, each map's bodies counted once
per occurrence), `warnings`, `low_memory`, `seconds`, `read_seconds`,
`instances`, `left_out_instances`, `text_report`.

#### Import and export > .rvt import > The .rvt import's result

The command's result: `file`, `design` (the family's name, else the
file's), `bodies` and `report`: `format` (`rvt` or `rfa`), `kind`
(`project`, `family`), `release` and `build` (from `BasicFileInfo`),
`family` and `family_categories` (a family's `PartAtom`),
`external_files` (linked models and other files by name: `name`, `kind`,
`element`), `preview` (`bytes`, `size`), `schema` (`classes`,
`id_width`, `unknown_encodings`), `elements` (`declared`,
`with_records`, `walked`, `read_in_part`, `not_read`), `levels` (`id`,
`name`, `elevation` mm), `materials` (count), `import` (projects:
`levels` with `id`, `name`, `elevation`, `component`, `feature`, `link`,
`features`, `bodies`, `meshes`, `boxes`; `features` and `built` (elements
built as features, by kind), `fallbacks` (elements of those kinds that
came in as meshes or boxes), `reference`, `reference_agree` (the
reference's solids agreed with, by IFC class) and `reference_unmatched`
(its walls, slabs, roofs, columns, beams and members no feature agrees
with, and why), `bodies`, `meshes`, `oriented_boxes`, `boxes`,
`level_planes`, `grid_axes`, `grid_arcs`, `appearances`, `links` (`id`,
`file`, `found`, `component`, `elements`, `note`), `categories`,
`left_out`, `by_elevation`, `not_built`, `memory_low`, `warnings`, and
`geometry_meshes` and `geometry_triangles` (meshes of the geometry the
file keeps), `reference_bodies`, `hidden_boxes`, `curtain_walls`,
`railings`, `group_copies`, `openings_cut`, `openings_missing`,
`openings_missing_lines`, `times` (where the import's time went: the
seconds of each step it went through, by the step's name: `read`,
`reference`, `linked_models`, `levels_and_grids`, `plans`,
`kept_geometry`, `prepared_items`, `feature_batches` and of it
`feature_evaluation` (summed over the threads, so it may be more than
the batches took), `checks`, `results`, `fallbacks`, `group_copies`,
`base_features`, `properties`, `links`; `mitcad_import_rvt::TIME_STEPS`
says what each holds; `rvt.corpus` prints them, and the application logs
them with its import process's other parts, `Import times of <file>: …`),
and `elements`: a line
per element (`id`, `link`, `global_id`, `kind`, `category`, `name`,
`level`, `outcome` (`features`, `mesh`, `reference body`, `box`,
`parts`, `not built`), `features`, `bodies`, `volume`, `checked_against`,
`reference_volume`, `volume_difference`, `box_difference`, `hidden`,
`notes`)), `warnings` and `seconds`.

### Import and export > .solidcraft import

`{"cmd": "import_solidcraft", "path": "design.solidcraft"}` (a document
command of the bridge, like `import_fcstd`; `mitcad-cli import-solidcraft`,
File › Open and Import, the headless MCP server's `document_open`) brings a
SolidCraft design in with its history (`core/solidcraft` reads it,
`mitcad_import::solidcraft` maps it, `core/ffi-imports/src/solidcraft_import.rs`).
Options:

| Option | Meaning |
|---|---|
| `text` | the report as text (the bridge's `import_solidcraft`) |
| `report_path` | also write the JSON report there |
| `expected` | a JSON file of values to check against: `body_count`, `total.volume_mm3`, `bbox`, `bodies[]` (by name: `volume_mm3`, `area_mm2` (a surface body's), `bbox`, `appearance` (the name of its own appearance, null for none)), `timeline[].name`, `params[].name`, `sketches[]` (`curves`, `constraints`, `dimensions`), `parametric` (at least so many), `links` (the motion links that came in, exactly), `valid` (`true`: every body valid by the geometry kernel's checker, measured only then), `appearances[]` (an appearance the file's colours made, by its `color` bytes and where given its `name`, `opacity`, `bodies` and number of `faces`) and `appearance_count`; SolidCraft's own `solidcraft-cli eval` output is such a file. Volumes within `volume_tolerance` (relative, 1e-3), boxes within `bbox_tolerance` (0.01 mm); every placed body counts unless `"scope": "root"` |
| `set_parameters` | `{"name": "expression"}`: parameters (the design's names) changed after the import, before the report measures the bodies |

The result has `file`, `design`, `format` (`solidcraft`), `items`,
`bodies`, `counts` (features `parametric`, `partial`, `unmapped`,
`failed`, `skipped`) and `report`: per feature its id, name, kind,
outcome, the MitCad features it became and notes; the parameters (the
design's expression and MitCad's, a renamed one's MitCad name); the
sketches with their points, curves and constraint and dimension counts
(the file's and those that came in) and what was left out; the joints;
the motion links (`links`: per link its number, name, coupling, outcome,
feature and notes); the bodies measured (volume, area, world box per
placed body; `valid` when `expected` asks for it; `appearance`, the name
of its own appearance); the appearances the file's colours made
(`appearances`: per appearance its `name`, `color` bytes, `opacity`,
`bodies` and number of `faces`); the kinds without a MitCad counterpart
with their counts; notes; and `check` with `expected`.

### Import and export > .dwg import

- **Report** (`report`): `version`, `units`, `drawing_units`, `unit_mm`,
  `units_assumed`, `extents` (`$EXTMIN`/`$EXTMAX`, mm), `bounds` (every
  placed body's box), `entities` and `taken` (by type), `left_out` (`type`,
  `count`, `why`: 2D entities, wires, entities without B-rep data, ...),
  `paper_space`, `objects`, `objects_failed`, `components` (`name`,
  `bodies`, `occurrences`, `placed` in all), `copied_inserts`, `bodies`,
  `solids`, `meshes`, `valid`, `hidden_bodies` and
  `hidden_occurrences` (hidden on their own, not by what they are in),
  `solid_volume` (mm³, every placement),
  `cylinder_diameters`, `not_built`, `records` (each B-rep record's form:
  text, binary or binary from the data storage, and ASM version),
  `checks` (every body built and valid, the bounds within the extents,
  the `expect` values) and `pass`, `warnings`. The command's result:
  `file`, `bodies`, `components`, `report`.

### Import and export > .3dm import

- **Report** (`report`): `format` (`3dm`), `version` (the archive's: 50,
  60, 70, 80), `application`, `units` (the document's, when set),
  `file_units`, `unit_mm`, `units_assumed`, `tolerance` (the model's
  absolute tolerance, its units), `layers`, `objects` and `taken` (by
  kind), `left_out` (`type`, `count`, `why`, `design`), `components`
  (`name`, `bodies`, `occurrences`, `placed`, `component`),
  `copied_instances`, `bodies`, `solids`, `meshes`, `valid`,
  `solid_volume` (mm³, each body once), `render_mesh_fallbacks`,
  `not_built` (`source`, `error`, and for agents `object`: the object's
  index in the file; a SubD whose net makes no cage, or whose Form fails,
  is one), `forms` (each SubD's Form: `name`, `uid`, `source`, `object`,
  `component`, the cage's `vertices`, `faces`, `creases`, `corners`,
  `closed`, `built`), `checks` (every body built and valid, every solid,
  surface and mesh taken) and `pass`, `warnings`, `warning_details`,
  `notices`. The command's result: `file`, `bodies`, `components`,
  `notices`, `report`.

### Import and export > glTF import

- **Result:** as a STEP assembly's (`structure` `components`,
  `components`, `occurrences`; the bodies outside components first in
  `bodies`), or one base feature's when the file has no node with
  children. `warnings` say in words what is not taken: animations,
  skins, morph targets, points and lines, compressed meshes, sparse
  accessors, images other than PNG and JPEG, images of a material
  without a base colour image, extensions the reader does not read (`the
  file's extension KHR_lights_punctual is not read`), scenes other than
  the default one, a textured mesh without texture coordinates or with
  ones that cannot be read (`a textured mesh has no texture coordinates:
  its texture is projected as MitCad projects textures`), nodes that
  scale or mirror. One undo step (`Import robot.glb`); nothing stays of a
  failed import. A file without triangles is refused (`robot.glb has no
  triangles to import: points and lines are left out: MitCad imports
  triangles`); a damaged one with words (`robot.glb: the glTF binary file
  is damaged`), its detail (offsets, indexes) in the log (`import: glTF:
  …`).

### Import and export > .serp import

- **Result:** as a STEP assembly's (`structure` `components`,
  `components`, `occurrences`; the design's bodies first in `bodies`)
  when the file has a placed block, else one base feature's; `warnings`
  as above. One undo step (`Import vase.serp`); nothing stays of a failed
  import.

### Import and export > 3MF import

- **Result:** as a STEP assembly's (`structure` `components`,
  `components`, `occurrences`; the bodies outside components first in
  `bodies`) when a part is placed more than once, else one base
  feature's; `warnings` as above. One undo step (`Import plate.3mf`);
  nothing stays of a failed import.

### Import and export > .sldprt and .sldasm import

- **Report** (`report`): a part: `container` (compound file or record
  container), `version`, `configurations` (`name`, `id`, `active`),
  `configuration`, `source` (`partition`, `imported features`, `none`),
  `transmits` (each XT transmit read: `stream`, `modeller_version`,
  `schema`, `nodes`, `bodies`), `bodies` (`name`, `kind`, `built`,
  `solid`, `valid`, `volume`, `faces`, `stored_faces`, `skipped_faces`,
  `unknown_edges`, `issues`, `bounds`, `geometry_bounds`,
  `box_holds_geometry`, `error`), `bounds`, `history`. An assembly:
  `container`, `version`, `occurrences` (`placed`, `hidden`, `suppressed`,
  `virtual`, `not_placed`, `not_rigid`), `files` (as `list_files`, with
  `outcome`: `bodies`, `assembly`, `missing`, `failed`; `error`; each
  configuration's part report with `built_bounds`, `stored_bounds`,
  `within_stored_bounds`), `parts` (`files`, `imported`, `missing`,
  `failed`), `assemblies`, `boxes`, `mates`. Both: `warnings`, `notices`,
  `seconds`. The command's result: `file`, `format`, `notices`, `report`.

#### Import and export > .sldprt and .sldasm import > .sldprt feature history

- **Report** (`report.history`): `read`, `configuration`, `features`
  (`name`, `kind`: `sketch`, `extrude`, `revolve`, `hole` or the type of
  another feature, such as `fillet` or `chamfer`; `translated`,
  `notes`), `counts` (per kind: `read`, `translated`), `replayable`,
  `replayed`, `reason`, and when it was replayed `replay` (`outcomes` of
  its items, `bodies` compared, `extra_bodies`, `warnings`, `text`). The
  text report has a line `feature history: <kind> <translated>/<read>, …;
  replayed …` and the features not translated with what is missing. The
  application's Import Report says the same in its summary: the history
  kept, or the bodies only and why, the features read by kind and at
  most ten of those not translated with their notes.

## XT import

- **Report** (`report`): `file`, `format` (`xt`), `form` (`text`,
  `binary`), `modeller_version`, `schema`, `transmit` (`part`,
  `partition`), `assembly`, `nodes`, `bodies` (as the `.sldprt` part's,
  with `colour`, `coloured_faces` and, in an assembly, `component`),
  `components` (`name`, `kind`: `part` or `assembly`, `component`,
  `occurrences`), `occurrences` (`name`, `component`, `parent`,
  `instance_name`, `rows`: the placement in mm), `sub_assemblies`,
  `bounds`, `checks`, `pass`, `warnings` (each body's geometry not read
  as `<body>: not read: <what>`, a body not built or not valid, an
  instance not placed), `items`, `outcomes`, `notices`, `seconds`. The
  command's result: `file`, `format`, `notices`, `report`.

## A quote package for a service

| Field | Meaning |
|---|---|
| `path` | the `.zip` file, written over; whole or not at all |
| `bodies` | the bodies to send, by uid or name, each once |
| `process` | `machining` (the default): solids; `sheet_metal`: sheet-metal bodies, with their Flat Patterns |
| `formats` | the formats the service takes, of `step`, `pdf` and `dxf`; all three when left out. `step` is required |
| `max_bytes` | the Zip must be smaller than this; no limit when left out |
| `title` | the title of a drawing that has none, as `export_drawing`'s |

## .par, .psm and .asm import

- **Report** (`report`), a component's: `file`, `format` (`par`, `psm`),
  `release`, `modeller_version`, `material`, `flat_pattern`, `bodies` (as
  the XT import's), `hidden_bodies`, `built_bounds`, `bounds`, `checks`,
  `pass`, `items`, `notices`, `warnings`, `seconds`. An assembly's:
  `file`, `format` (`asm`), `release`, `occurrences` (counts: `placed`,
  `hidden`, `suppressed` and those left out), `placements`, `files` (each
  linked file: how it was found, its outcome and its `report`), `parts`
  (`files`, `imported`, `missing`, `failed`), `assemblies`, `bodies`
  (`stored`, `built`, `solids`, `valid`), `boxes`, `pass`, `notices`,
  `warnings`, `seconds`. The command's result: `file`, `format`,
  `notices`, `report`.

## Export on Save

**Each file** of `write_export_on_save`: `format`, `path`, `signature` and
`status`:

- `written`: also `sha256`, `bodies` (their number) and `warnings`.

### CAM: setups, operations and machines > Occurrences

CAM reads a reference in its component's coordinates and places it where
the occurrence it was picked in places that component: an input's
`occurrence`, a body's `{"body", "occurrence"}` in `bodies` (a body alone
is its id, `"F2.b0"`), the stock body's and the work zero point's
`occurrence`, and the axes' `z_occurrence`, `x_occurrence` and
`y_occurrence` in `wcs`. An occurrence is a path from the design's root
(`"O1/O4"`, as joints and sections keep theirs); left out for the root's
own geometry and for a component placed once (its only placement). A
component placed more than once needs it: the same face picked in each
placement gives an outline at each. Refused: a path that is gone, or one
whose component does not own the reference.

### CAM: setups, operations and machines > Stock and bodies

`bodies` empty: every body as placed in the design (a component placed
twice: both placements) but the stock body and a
[reference wing](solid-features.md#wing-structure-ribs-and-spars).

### CAM: Contour > A Contour beside an open outline

**Checked against the part.** An open outline cut outside (beside it,
away from the part: the operation's Side, or an outline flipped to it)
with a lead or a `tangential_extension` has them checked against the part
itself, not only against the operation's outlines:

- **The part:** the setup's bodies (its `bodies`, else every body but the
  stock's) cut level with the work plane just above the top of the cut
  and just above each of its depths (0.01 mm above, the geometric
  tolerance, so that a floor at a depth is not taken for a wall), their
  section curves chained into outlines in the work plane.

## CAM: posts, machines and tool libraries

| Command | Fields | Result |
|---|---|---|
| `cam_machine_put` | `machine`: `{id (letters, digits, _ and -), machine: {name, controller, travel {min, max} (mm, machine coordinates), spindle {min_rpm, max_rpm, spin_up_seconds, nose_diameter, nose_length, power_kw}, max_feed, rapid_feed (mm/min), max_feed_z (mm/min) and acceleration_z (mm/s², the times only) of a mill or a router whose Z axis is slower (left out: as max_feed and acceleration; above zero, refused on a lathe), rigidity (router, small, medium, heavy: the cut sizes of the speeds and feeds calculator), zones, tool_changer, park, table (drawn in the simulation only: a `t_slot` table with slots, pitch, width; a `grid_plate` with pitch, first [x, y], hole_diameter, counterbore [diameter, depth]; or a `bed`; its size [x, y, thickness] and the position [x, y, z] of its top front left corner in machine coordinates), lathe}, tools: {tools}, origin}`. `controller` a milling dialect's id (grbl, grblhal, reprapfirmware, millenniumos, mach3, mach4, linuxcnc, carvera, carvera_air, estlcam, haas_pre_ngc, masso, richauto_dsp, twotrees_ttc6050, centroid), on a lathe a turning dialect's ([CAM: turning on a lathe](#cam-turning-on-a-lathe)), or a post of your own `my:<id>`, taken whether or not the design keeps that post (posting refuses it then) | `{"machine": id}`; replaces the machine of its id; undo `Set CAM Machine`. Refused: a controller MitCad does not write for ("The machine Router has a controller MitCad does not write for."), a dialect of the other kind of machine ("The machine Router is a milling machine; Fanuc (turning) writes for lathes.", "The lathe Lathe needs a lathe controller; grbl writes for milling machines."), two tools of one number. A design file's machine whose controller MitCad does not write for (a design made in another build) is read and kept as it is: the design opens with its setups and toolpaths, and `cam_post` refuses in words |
| `cam_machines_put` | `machines` (at least one, each as `cam_machine_put` takes it: `{id, machine, tools, origin}`), `renumbered` (`[{machine, from, to}]`: tools given another number), `take_waiting` (numbers whose operations wait for a tool, none having the number, and take the tool renumbered to it) | `{machines: [ids]}`: every machine put, each replacing the one of its id, as one undo step `Set CAM Machines`, or none when one is refused. The operations of the setups on a machine that cut with a renumbered tool (`tool`, a rest machining's `from_tool`) follow it to its new number. Refused: a renumber whose new number an operation uses that does not follow ("An operation uses a number a renumbered tool would take: it would then cut with that tool. Choose other numbers."), unless that number is in `take_waiting` (the user was asked); a `to` the machine has no tool of; one tool renumbered twice; the same machine twice |
| `cam_machine_delete` | `machine` | `{}`; undo `Delete CAM Machine`. Refused while a setup uses it |
| `cam_tool_put` | `machine`, `tool`: `{number (1-999), name, shape, diameter, shank_diameter, flute_length (three diameters when left out), length (the stick-out; the flute length and 5 mm when left out), flutes, holder, cutting: {spindle_rpm, feed, plunge_feed} (a feed a length per minute), cutting_data ([{material, spindle_rpm, feed, plunge_feed}] in rpm and mm/min, as `cam_cutting_calculate` gives a tool's `row`; left out, the tool it replaces keeps its own), neck: {diameter, length}, tool_material ("hss" \| "cobalt" \| "carbide" \| "insert"), catalog: {vendor, part_number, notes}, insert, min_bore (the smallest bore, a diameter, a boring bar or an inside grooving or threading tool goes into; refused on other tools), offset}`, lengths and angles as values with units. A milling `shape`: `{"kind": "flat" \| "ball" \| "bull" (corner_radius) \| "drill" (point_angle) \| "chamfer" (angle, tip_diameter) \| "engraver" (angle, tip_diameter) \| "spot_drill" (point_angle) \| "countersink" (angle, tip_diameter) \| "tapered" (taper_angle, tip, tip_diameter) \| "face_mill" (corner_radius) \| "slot_mill" (corner_radius) \| "dovetail_mill" (angle) \| "lollipop" \| "tap" (pitch, left_hand, forming, tap_drill) \| "thread_mill" (angle, pitch, tip_radius, left_hand) \| "reamer" \| "counterbore" (pilot_diameter, pilot_length) \| "boring_head" (min_diameter, max_diameter) \| "probe" \| "router" (profile, radius, angle, quirk, tip_diameter, bearing, points)}` (the kinds: docs/cam.md "More milling kinds"; a router bit: [Router Edge: `router_edge`](#router-edge-router_edge)). Milling tools go on a mill, lathe tools on a lathe (their shapes, the turret station as `number`, `insert` and `offset`: [CAM: turning on a lathe](#cam-turning-on-a-lathe)). A `holder` naming a holder of the user's own brings a copy of it into the design (`cam.holders`), which the tool then uses before the library's | `{"tool"}` as kept, in mm and degrees; replaces the tool of its number; undo `Set CAM Tool` |
| `cam_tool_delete` | `machine`, `number` | `{}`; undo `Delete CAM Tool` |
| `cam_machine_from_library` | `library` (`user`, `project` or `examples`), `id`, `project` (the project's folder), `as_id` | `{"machine": id}`: the library's machine with its tools copied into the design, with its `origin` (`{"library", "id", "version"}`); undo `Set CAM Machine`. When the design does not keep the post of your own its controller names, the post comes from the same library. An unknown example is refused ("MitCad has no example machine of that id.") |
| `cam_machine_to_library` | `machine`, `library` (`user`, `project`), `project`, `as_id` | `{path, version}`: the design's machine written as the next version of its file; the copy names it as its `origin`; undo `Save CAM Machine` (the file stays) |
| `cam_library_put` | `library`, `project`, `machine` (as `cam_machine_put` takes it; its `origin` is not kept), `new`, `expected_version` | `{path, version}`: the machine with its tools written as the next version of its file (version 1 of a new one), checked as `cam_machine_put` checks it, its tools kept by number. With `new` refused when the library has a machine of that id ("The library has a machine of that id already: replace it or add it as a copy.") |
| `cam_library_delete` | `library`, `project`, `id`, `expected_version` | `{}`: the machine's file taken out. Refused: "The library has no such machine." |
| `cam_library_tool_put` | `library`, `project`, `machine` (the library machine's id), `tool` (as `cam_tool_put` takes it, lengths with units), `expected_version` | `{tool, version}`: the tool as kept, replacing the one of its number; refused as `cam_tool_put` refuses (a lathe tool on a milling machine: "The machine Router takes milling tools only.") |
| `cam_library_tool_delete` | `library`, `project`, `machine`, `number`, `expected_version` | `{version}`. Refused: "The machine has no tool 7." |
| `cam_tool_library_put` | `library`, `project`, `id`, `name`, `new`, `expected_version` | `{path, version}`: a new, empty standard tool library (`new`; refused when it exists: "The tool library shop exists already.") or the library renamed |
| `cam_tool_library_delete` | `library`, `project`, `id` | `{}`: the standard library's file taken out; crib entries from it work on (`library_tool_gone`) |
| `cam_tool_library_tool_put` | `library`, `project`, `file`, `tool_id` (the tool replaced; a new tool with a new id when left out), `tool` (as `cam_tool_put` takes it; the number is not kept), `expected_version` | `{tool: {id, version, tool}, version}`: the tool's version counts up when it changed; milling and lathe tools |
| `cam_tool_library_tool_delete` | `library`, `project`, `file`, `tool_id`, `expected_version` | `{version}` |
| `cam_default_tools_add` | `library`, `project`, `file`, `tools` (ids of `cam_default_tools`; every one but those `edited` when left out), `expected_version` | `{added, changed, version}` (tool ids): tools of MitCad's default library put into the user's copy of it as MitCad has them; the copy's other tools stay, and a tool the user changed is replaced only when `tools` names it. Refused: a tool with nothing new ("MitCad's default tools have nothing new for t-… in this library.") |
| `cam_crib_add` | `library`, `project`, `machine` (the library machine), `from: {library, file, tool}`, `number` (the next free one when left out), `expected_version` | `{number, version}`: the library tool as a numbered entry of the machine's crib naming it (`source`). Refused: "The machine has a tool 2 already." |
| `cam_crib_update` | `library`, `project`, `machine`, `numbers` (every entry whose library tool changed when left out), `expected_version` | `{updated, version}`: the entries' fields they do not keep as their own copied from their library tools |
| `cam_crib_back_to_library` | `library`, `project`, `machine`, `number`, `field` (every field that differs when left out), `expected_version` | `{version}`: the entry takes the library tool's value for `field` and stops keeping it as its own |
| `cam_tool_library_from_cribs` | `library`, `project`, `file`, `name` and `new` (a new library), `groups` (each `[{machine, number}]`: the same tool in the cribs, none from a library yet), `expected_version` | `{file, version, tools: [id], linked, machines: [{machine, version}]}`: one library tool per group (the first member's values, the name most members have, the holder and speeds only when all agree) and every member linked to it, its values unchanged and the fields where it differs kept as its own. Refused: a member missing, from a library already, in two groups, two of one machine in a group, or not the same tool as its group |
| `cam_design_tool_update` | `machine` (the design's), `numbers`, `field` (optional: that field of the tools alone, `other` for the values that are no tool field), `project` | `{updated}`: the design's tools copied from the crib its machine came from; undo `Update CAM Tools` |
| `cam_cutting_data_put` | `data: {mill_materials, router_materials, shop}`, `expected_version` (the version read; 0: there is none yet), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | `{path, version}`: the user CAM library's `cam/cutting-data.json` written as the next version; the design is unchanged (no undo step). Refused: another save came in since the version read, an empty list, a material twice in a list, a shop number not above zero, no user library folder |
| `cam_holder_save` | `body`, `name`, `deviation` (optional), `replace` (optional), `expected_revision`, `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | `{id, name, path, gauge_length, diameter, replaced}`: the body saved as a holder of the user's own to `cam/holders/<id>.json` of the user's library (`format: mitcad-cam-holder`: the name, the gauge length, the outline and the body's mesh as `cam_holder_from_body` makes them; the mesh `{vertices, triangles}` packed as a point cloud's points are, base64 of little-endian f32 `x, y, h` and u32 corners), the id made from the name. A holder of that name (case and spaces aside) is replaced only with `replace`; refused in words otherwise. The design is unchanged; a tool whose holder names it (`cam_tool_put`, a machine from a library) brings a copy into the design (`cam.holders`), which it then uses before the library's |
| `cam_fixture_save` | `bodies` (as a setup's) and `occurrences` (placed components' paths: their visible bodies), at least one body in all, `name`, `replace` (optional), `expected_revision`, `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | `{name, path, bodies, replaced}`: the solid and mesh bodies saved as a design of their own, `cam/fixtures/<name>.mitcad` in the user's CAM library, without their features; the design is unchanged. Bodies that are fixtures of a setup keep their place to its stock (origin: the middle of the stock's underside, the setup's axes); others keep their component's coordinates, or the design's when they are of several components. A fixture of that name is replaced only with `replace` |
| `cam_fixture_insert` | `name`, `setup` (optional), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | `{name, component, component_name, occurrence, bodies, setup, machined_by}`: the user's fixture of that name copied into the design as a component of its own (no link). With `setup` its origin is put on the middle of the underside of that setup's stock, its axes along the setup's, and its visible bodies join the setup's `fixtures`; without, at the design's origin. One undo step. `machined_by`: the other milling setups that name no bodies, which therefore machine it too. Refused in words: a lathe setup, a setup whose work zero cannot be found, a name the library does not have |
| `cam_template_save` | `name`, `description` (optional), `setup` (a whole setup) or `operations` (ids of one setup's operations), `replace` (optional: the id of the template it replaces) and `version` (optional: the version of it read), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | `{id, name, path, version, kind, operations, needs_picks, patterns_left_out}` (idea C1): the operations, or the setup with everything in it, written as a template of the user's library (`cam/templates/<id>.json`): no bodies, faces or sketches; picks kept only where they are a rule (the stock, Hole Selection, the picked holes' diameter, thread and depth for Same Diameter and Same Thread); each tool whole (holder, stick-out); `needs_picks` the operations whose other picks are left out, and after them the setup's toolpath patterns whose picked direction cannot be found (they go along the work X or Y); `patterns_left_out` the patterns whose picked axis cannot be found, which are not kept; a picked direction or axis that is found is kept in the numbers it comes to. A new template of a name the library has is refused; a replace whose version was saved since is refused. Not on a lathe. The design is unchanged |
| `cam_template_insert` | `template` (an id), `setup` (its operations' setup; none for a setup's template), `index` (optional, their place; last when left out), `tools` (`[{tool, choice: "make" \| {"use": n} \| "leave"}]`, for each template tool the machine has not got the same of), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | `{setup, operations, tools_added, machine_added, left_out, needs_picks}` (idea C1): the template's operations as new operations of the setup, or a setup's template as a new setup (its machine added with its tools when the design keeps none of its id; its patterns and manual code following the new operations). A tool the machine has the same of is used; any other needs its answer (refused without): `make` puts the template's tool on the machine as it is (its number, the next free one when taken), `use` cuts with the machine's tool `n`, `leave` leaves its operations out. Hole Selection's seeds are picked on this part's holes; other picks are the user's to make (`needs_picks`), as is the operation a rest machining follows when the template has not got it (else it follows its copy). One undo step, `Insert Template <name>` |
| `cam_template_delete` | `template` (an id), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | `{}`: the template's file taken out of the user's library (idea C1). The design is unchanged |
| `cam_my_post_put` | `id` (letters, digits, `_`, `-`), `post` (as `cam_my_post_template` gives it: `{format: "mitcad-cam-post", revision, version, name, base, milling \| turning}`) | `{controller: "my:<id>", version}`: kept in the design, replacing the post of that id; its version one up when it changed, the same when it did not; undo `Set CAM Post`. Refused in words: a post a newer MitCad saved ("This post was saved by a newer MitCad, which writes programs in ways this MitCad does not know: it refuses to post with it rather than write the program differently."), settings this MitCad does not know, a value in braces its part does not have, a character a controller does not read, a tape mark inside a line, more than 64 posts, and the refusals of a milling post's own keys ([CAM: posts of your own](#cam-posts-of-your-own)) |
| `cam_my_post_delete` | `id` | `{}`; undo `Delete CAM Post`. Refused while a machine or a setup writes with it |
| `cam_my_post_from_library` | `library` (`user`, `project`), `id`, `project` (the project's folder) | `{controller}`: the library's post copied into the design as it is |
| `cam_my_post_to_library` | `id`, `library`, `project` | `{path}`: the design's post written to `cam/posts/<id>.json` of the library; the design is unchanged |
| `cam_post_record` | `setup` (id or name), `record` (`cam_post`'s `record`: `{dialect, units, program, choices, mitcad}`, with `text`, the program written, and `date`, `2026-12-01`) | `{}`: the program the setup's next `cam_post` compares with, replacing the earlier one (a text over 2 MB is kept by its fingerprint only); undo `Record Posted Program`. It writes no file and is no input of the toolpaths: they stay up to date |

## CAM: tool shapes, holders and fixtures

| Query | Fields | Result |
|---|---|---|
| `cam_tool_shape` | `tool` (as `cam_tool_put`'s) | `{tool, back_angle, insert, holder, nose_radius_from_code, outline: {insert, holder}}`: the tool as `cam_tool_put` would keep it, resolved by the same rules and refused in the same words; for a turning tool or boring bar with an insert, its back angle (180 − approach − tip, degrees: the steepest wall falling towards the chuck it can follow down without its trailing edge cutting the wall behind it), the codes as read (`insert`: `{text, shape, shape_name, tip_angle, clearance, edge_length, inscribed_circle, thickness, nose_radius}`, `holder`: `{text, bar, clamping, shape, style, approach_angle, hand, size}`, null without a code), whether the nose radius is the insert code's, and the outline of the insert and of its holder as `[x, z]` polygons from the controlled point: a boring bar below the axis (the bore's side), a left-hand tool towards −Z ([CAM: a turning tool's insert and holder](#cam-a-turning-tools-insert-and-holder)). For a grooving, parting or threading tool `tool` and `outline`: its insert and holder from the same point (a grooving or parting insert's corner towards the chuck, a threading insert's tip), to size in the insert's width and corners or the thread's angle and tip, the depth of cut and the holder's size, the rest in usual proportions; right hand, or left hand when the part number (without one, the name) starts with a left-hand holder's or insert's code such as MGEHL, SEL or 16EL. For a turning tool or boring bar without an insert only `tool`, and for a milling tool `profile`: its revolved outline as `[r, h]` points in millimetres from the tip up (tip, neck, shank; null for a router bit), `tool_holder`: its holder of the holder library as `cam_holders` gives it (null without one) and `holder_note`: a shank outside what the holder grips ("BT40-ER16-70 grips shanks of 1 to 10 mm, not 12 mm.") or a holder named in words ("Shrink fit is not in the holder library: the simulation draws the machine's spindle nose above the tool."), null otherwise. Nothing is kept, and the design is unchanged |
| `cam_lathe_code` | `code` | `{code}`: what the holder's or insert's code of a grooving, parting or threading tool says, or both with a semicolon between them (docs/cam.md "Standard tool libraries and tool cribs"): `{kind ("grooving", "parting", "threading"), hand, inside, size (the shank or the bar), width, nose_radius, min_bore, angle, full_profile, pitch}` in mm and degrees, what the codes do not say left out; null when it is no such code or the two do not go together. `MGEHR 2020-3`, `MGIVR 2520-3`, `SPB26-3`, `SMBB2026`, `SER 2020K16`, `SNR0016Q16`, `MGMN300`, `MRMN300`, `SP300`, `16ER AG60`, `16ER 1.5 ISO`, `16IR 14 W` are read. A parting insert's `width` is its real one (`SP200` 2.2, `SP300` 3.1, `SP400` 4.1 mm); another size and a blade alone (`SPB26-3`) give none. Turning tools' and boring bars' ISO codes are read by `insert` of `cam_tool_put` |
| `cam_tool_bodies` | `setup` | What Simulate's player draws for each operation's tool: `{setup, operations: [{id, tool, body}]}`. `body` of a milling tool: `{kind: "mill", profile, flute_length, stick_out, holder, spindle}`: its revolved outline (`[r, h]` mm from the tip up, as `cam_tool_shape`'s `profile`), its holder of the holder library as `cam_holders` gives it (its outline from the holder's nose, which sits at the stick-out) or null (a holder of the user's own: `{name, profile, gauge_length, nose_length, own: true, mesh: {vertices, triangles}}`, its picture the part's mesh as flat lists, `[x, y, h]` per vertex up from the nose's face, and no spindle nose), and without one the machine's spindle nose `{diameter, length}` (null when the machine has none). A turning tool or boring bar: `{kind: "turn", outline: {insert, holder}, inside, thickness, holder_size}`: the outlines as `cam_tool_shape`'s (`[x, z]` from the controlled point; an 80° insert in a 95° holder without codes), the insert's thickness (its code's, else 4.76 mm) and the holder's size (the tool's diameter). A grooving, parting or threading tool the same way from its own values. An operation whose tool is not in the library: null. Refused without a machine. Nothing is computed but the outlines |
| `cam_holders` | `name` (optional), `all` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The holder library (docs/cam.md "The holder library"): `{holders, tapers, systems, max_gauge_length}`: the common holders, each `{name, taper, system, kind ("collet_chuck", "drill_chuck"), gauge_length, grips: [min, max], nose_length, profile}` (`profile`: the revolved outline, `[r, h]` mm from the holder's nose up to the gauge line, starting and ending on the axis), the tapers `{name, flange_diameter, flange_height, systems: [{name, min_gauge_length}]}` and the nose systems `{name, kind, nose_diameter, nose_length, grips}`. With `name` (`BT40-ER32-70`, any spelling): `{holder}`, the holder it makes; refused in words when the library cannot make it ("A BT40 ER32 holder needs a gauge length of 63.5 to 400 mm.") or the name is not written as taper, system and gauge length. `cam_tool_put` keeps such a name as the library writes it and refuses one the library cannot make ("Tool 1: The holder library has no ER50 on BT30: …"); any other holder name is kept as given. `own`: the holders of the user's own saved from bodies, the design's, the project's library's and the user's library's, one of a name, each `{name, id, gauge_length, diameter, in_design, library ("design", "project" or "user"), path}` (`all`: every one, a library's with `shadowed`, `revision` and its `profile`); `own_folder`: the user's library's holders folder (`cam/holders`, made when the first is saved; null without a user library); with `name` one of them is given first (`{holder: {name, profile, gauge_length, own: true}}`, the name case and spaces free) |
| `cam_holder_from_body` | `body`, `deviation` (optional, mm) | `{name, gauge_length, diameter, outline, triangles}` (Save as Holder…): the holder a body makes, modelled as it sits in the spindle (its axis on Z, the gauge line on the XY plane, the holder down along −Z; one drawn standing nose up on XY is turned over): `outline` its revolved outline below the gauge line, `[r, h]` mm up from the nose's face, starting and ending on the axis; `name` the body's. Meshed within `deviation`, else the finest of 0.01 to 0.2 mm whose mesh has at most 20,000 triangles. Refused in words when nothing is below the gauge line, it is not round about Z, or its mesh has more than 100,000 triangles. The design is unchanged |
| `cam_table` | `setup` | The table of a milling setup's machine as Simulate draws it: `{setup, table}`, `table` null when the machine has none, else `{kind, origin, placed, boxes, holes, hole_diameter, counterbore, mesh}` in the setup's work coordinates (mm): `kind` "t_slot", "grid_plate", "bed" or "part"; `origin` the top's front left corner; `placed` "position" (the table's `position` and the setup's `placement` both known) or "under_stock" (centered under the stock, touching its bottom); `boxes` its material as `{min, max}`; `holes` a grid plate's, `{name, at: [x, y]}`, named by column letter and row number ("A1" front left); `hole_diameter` and `counterbore` (`[diameter, depth]`) or null. `mesh` a part file's own shape (its `boxes` empty): `{vertices, triangles}`, or null. Nothing is checked against the table |
| `cam_table_from_file` | `path`, `up` ("z", the default, "y" or "x": the axis that is up in the file) | The table a part file makes (docs/cam.md "The machine's table"): `{table, bodies, triangles}`, `table` as a machine's `table` with `kind` "part", `file` (the file's name), `size` and `mesh` (`{vertices, triangles}`, base64 of little-endian f32 and u32), its top's front left corner the origin. Reads a MitCad design or a STEP, IGES, BRep, STL or OBJ file; refused in words when the part has no flat face looking up or too much detail |
| `cam_fixtures` | `setup` | A milling setup's fixtures as Simulate draws them (the setup's `fixtures`, a list of bodies as its `bodies`): `{setup, fixtures: [{body, name, mesh: {vertices, triangles}}]}`, `name` as the findings name it (its component's placement, "Vise:1", else the body's name), the mesh as flat lists in the design's coordinates (mm). The tools are checked against them by `cam_generate` (`findings` of `kind` "fixture") and `cam_playback` (`problems` of `kind` "fixture"), each with `message`, `operation`, `move` and `at`; no toolpath and no program depends on them |
| `cam_fixture_library` | `name` (optional), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The user's fixture library (docs/cam.md "The fixture library"): `{folder, fixtures: [{name, path}]}`, the design files of `cam/fixtures` in the user's CAM library by name. With `name` (case and spaces free) also `fixture`: `{name, min, max, bodies: [{name, mesh: {vertices, triangles}}]}`, its visible bodies in its own coordinates (mm); refused in words when there is none or it cannot be read |
| `cam_templates` | `template` (optional, an id), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The user's CAM templates (idea C1, docs/cam.md "Templates"): `{folder, templates: [{id, name, description, kind: operations \| setup, operations, made_on, version, path}], problems}`, the files `cam/templates/<id>.json` of the CAM library's folder, by name; with `template`, also `template`: its summary with `operations: [{name, kind, tool, picks: stock \| holes \| needs_picks \| none}]`, `tools: [{number, name, words}]`, `setup` and `machine` |
| `cam_template_plan` | `template`, `setup` (the setup its operations would go into; none for a setup's template), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | What `cam_template_insert` would do, nothing changed (idea C1): `{template, machine_added, tools: [{tool, name, words, same} or {tool, name, words, make_number, closest: [{number, name, words, differences, warnings}]}], operations: [{name, kind, tool, picks, holes_found, holes_error}]}`: per template tool the machine's same tool (cutter, holder, stick-out), else the number the exact tool would get and the closest tools with what differs and what may crash or cut otherwise; per operation what it picks on this part (`needs_picks`: the user picks again; `needs_operation`: the operation it follows, a V-Carve Clearance's V-Carve, is not in the template and is chosen again) and `already_drilled` where that is ticked. `manual_code: [{name, after, lines}]`: a setup's template's manual G-code, `after` the operation's name or null at the start; `tool_change`: `{unload, load}`, the lines of the changer of a machine that comes along, else null |

## Cut sheets

| Command | Fields | Result |
|---|---|---|
| `add_cut_sheet` | `component` (uid or name; the root when left out), `name` (the next free `CutSheet<n>`), `width`, `height` (the material; 600 × 300 mm), `grain` (`width`, the default, or `height`: which way the material's grain runs), `offcut` (`{"sketch", "region"}`: a closed sketch profile the sheet is cut from; `width` and `height` are then the further sheets'), `bodies` (parts to start with, below), `count` (1), `flat` (the bodies' Flat Patterns, [below](#flat-pattern-parts-marks-and-tears)), `kerf` (0 to 10 mm, 0 for none; null or left out: From Rules, [below](#kerf-compensation-on-cut-sheets)), `nest` (place the parts by [`nest_cut_sheet`](sheet-metal.md#nest_cut_sheet)'s nesting, those that do not fit on further cut sheets), `gap`, `edge` and `sheets` (as `nest_cut_sheet`'s), `cutting` (the plasma torch's settings, each field left out its default) | `drawing`, `name`, `component`, `parts` (their ids), `sheets` (as `nest_cut_sheet`'s), `warnings`; undo step `Add CutSheet1` |
| `edit_cut_sheet` | `drawing`, `name`, `width`, `height`, `grain`, `offcut` (null: a whole sheet), `kerf` (0: none; null: From Rules), `cutting` (the torch's settings that change; the others stay) | undo step `Rename CutSheet1` or `Edit CutSheet1` |
| `add_cut_sheet_parts` | `drawing`, `bodies`, `face` (a planar face of the one body given; its largest when left out), `count` (1 to 1000), `at` (where the first one's middle goes; each in a free place of the sheet when left out, the highest, then leftmost, 5 mm between the cuts, beside the sheet when none is left), `flat`, `marks` | `parts`, `warnings`; undo step `Add component 3 to CutSheet1` or `Add 4 components to CutSheet1` |
| `edit_cut_sheet_part` | `drawing`, `part`, `place` or `move` (`[dx, dy]`), `rotation` (degrees) or `turn` (degrees more: 90 a quarter turn left, -90 right), `face` (null: the largest), `marks` (in place of the part's), `grain` (`length`, `width` or `free`; null: a BUILD panel's own, else free) | undo step `Move component 3 of CutSheet1`, `Turn component 3 of CutSheet1` or `Edit component 3 of CutSheet1` |
| `delete_cut_sheet_parts` | `drawing`, `parts` (ids) | `deleted`; undo step `Delete component 3 of CutSheet1` or `Delete 2 components of CutSheet1` |
| `export_cut_sheet` | `drawing`, `path`, `format` (`dxf` or `svg`; from the extension when left out), `labels` (false), `units` (a DXF file's length unit; the design's when left out, [DXF units](import-export.md#the-length-unit-of-dxf-files)) | `path`, `format`, `parts` (written), `outer`, `inner` (loops written), `labels`, `width`, `height`, `units` (a DXF file's unit; null for SVG), `bends`, `kerf`, `kerf_from_rules`, `kerf_notes`, `warnings` |
| `post_cut_sheet` | `drawing`, `path`, `cutting` and `kerf` in place of the cut sheet's (nothing kept) | the `cut_sheet_cutting` answer without the paths, with `path` and `lines`; writes the plasma program ([below](#cutting-a-cut-sheet-with-a-plasma-torch)); no undo step |

### Cut sheets > Cut sheet parts

A body in `bodies` is its uid or name (`"F2.b0"`, `"Rib 3"`), or
`{"body", "occurrence", "count", "grain"}` with the occurrence that places
it (a path from the cut sheet's component, `"O2/O5"`; left out, wherever it
is shown), its own count (the command's `count` when left out) and its
grain (as `edit_cut_sheet_part`'s). Refused:
a body without a planar face (`Body1 has no planar face to lie on`), a
face that is not a planar face of its body, a body that shows nothing
along the face's normal, a face with several bodies, a count of 0 or over
1000, a material of no size or over 100 m, a kerf outside 0 to 10 mm
(`the kerf must be from 0 to 10 mm, got 12`), and a cut sheet's views,
sheets, notes, templates or revisions (`CutSheet1 is a cut sheet: it
holds parts only, on one sheet`).

### Nest Parts > The setups of a nest's sheets

Each sheet has a milling setup named by the nest and the sheet's id
(`Nest 1 S03`, `nest` `{nest, sheet}` in `cam_setups`). Nested again, a
sheet's setup that is there keeps its operations, a new one copies
`template`'s machine, post settings and operations (none: a new setup's
defaults), and the setups of sheets the new layout does not have are
deleted. A nest setup's bodies are the copies on its sheet where the
layout places them and its stock is the sheet's box, as thick as the job
(its own `bodies` and `stock` are not used). An operation's face, edges,
sketch or point is picked on a part's source in the design; on the sheet
it machines every copy of that source there, and adds nothing on a sheet
without one, so that one operation suits every sheet. Generate, Simulate
and Post Process work on the setup as on any other; its work zero is the
stock's top corner at the lowest X and Y unless it is changed.

## Circuit boards

| Command | Fields | Result |
|---|---|---|
| `insert_board` | `path` (a `.kicad_pcb` file), `holes` (`all`, the default: every pad's and via's hole; `mounting`: the holes without copper and those of mounting hole footprints; `none`), `copper` (default false: the outer copper as thin bodies), `silkscreen` (default false: the silkscreen and the solder mask's artwork as thin bodies), `stand_ins` (default true: a stand-in for each footprint without a 3D model that can be read), `bom_excluded` (default false: the footprints left out of the bill of materials, with their models; both: [Board stand-ins and the BOM](#board-stand-ins-and-the-bom)), `transform`, `name` (the file's name by default), `base` (the folder of a relative path; the design file's), `model_folders` (only 3D models inside these folders are read: an agent's connection; left out: wherever they are) | `component`, `occurrence`, `name`, `bodies` (the board's own), `components` (`component`, `occurrence`, `name` of each footprint's), `boxes` (how many footprints a stand-in stands for), `holes` (drilled), `options` (`holes`, `copper`, `silkscreen`, `stand_ins`, `bom_excluded`), `messages` (a line for each footprint without a 3D model that could be read, and for what else did not come in as the file has it), `layers_left_out` (the keys of the layers that could not be built: `copper_top`, `copper_bottom`, `silkscreen_top`, `silkscreen_bottom`, `mask_top`, `mask_bottom`; empty when all were built). One undo step, `Insert <file>` (`Insert controller.kicad_pcb`); undo takes the board and its components out again |
| `set_board_options` | `component` (a linked board: uid or name), and what changes: `holes`, `copper`, `silkscreen`, `stand_ins`, `bom_excluded` (each left out stays as it is); `base` (as `update_link`'s) | `component`, `changed` (false: read with these options already, no undo step), `options`, `messages`, `layers_left_out` (the keys of the board's layers left out, as `insert_board` gives them; empty when none). Reads the board again with the options in one undo step, `Board Options of <name>`. Refused: a component that is not a linked board (`<name> is not a linked circuit board; only a board inserted from its file has board options`); a design not saved yet, whose board's file is followed from the design's folder as `update_link` follows it (`the design is not saved yet, so the link is not followed; save the design, then Update Link`); a board whose file cannot be taken (the line saying why) |

## Split for the print bed: split_for_bed

- **The body's print orientation.** The split lays the body on the bed by
  its [print orientation](#a-bodys-print-orientation) before it works out
  the cuts (the automatic ones and a cut at a `plane`), the bed's height
  and the connectors, and turns the pieces back into the body's place. A
  body without one splits as it lies in the design (−Z down). Each piece
  and pin without an orientation of its own takes the body's as a
  direction (a face by its outward normal in the body before the split),
  so the plates and the 3D print export lay them so; the `bodies` query
  lists it, and one set on a piece replaces it. Setting or clearing the
  body's orientation splits again.

## Print analysis

A print analysis is kept in the document as an [analysis](construction-measure.md#analyses) with
`"type": "print"` (default name `Print1`, `Print2`, …):

| Field | Value |
|---|---|
| `bodies` | body uids, at least one: solids and mesh bodies |
| `bed_face` | a planar face of one of the bodies ([face reference](core.md#references-to-geometry)) lying on the bed: its outward normal is the print direction (down). It follows the model by its topological name, as a section's plane does. `null` (the default): the design's −Z is down (or the direction of the one analysed body whose [print orientation](#a-bodys-print-orientation) is a direction) and each body lies on its lowest point |
| `overhang` | `enabled`, `angle` (degrees from the vertical, 0 to 90; 45 by default) |
| `thin_wall` | `enabled`, `minimum` (mm, greater than zero; 0.8 by default, two line widths) |
| `min_gap` | `enabled`, `gap` (mm, greater than zero; `null`, the default: the design's `print_in_place_gap`, else 0.3 mm): [Narrow print-in-place gaps](#narrow-print-in-place-gaps); `{"enabled": true, "gap": null}` by default |
| `estimate` | `enabled`, `material` (a material id or name, [Visibility and display](app-and-agents.md#visibility-and-display) lists them; `null`: each body's own material, PLA for a body without one), `line_width` (mm, 0.4), `walls` (a whole number, 2), `layer_height` (mm, 0.2), `top_bottom_layers` (a whole number, 4), `infill` (a fraction from 0 to 1, 0.15), `filament_diameter` (mm, 1.75), `price_per_kg` (a number in any currency, `null` for no cost) |

Three queries do the work; the application asks them with a definition's
settings. All take `bodies` (body uids; all bodies at the marker when
empty or left out). A body is analysed where it is shown in the design:
moved by its first shown occurrence (else its first one; a mirroring
placement keeps its triangles facing out), so triangles and points are in
design coordinates.

| Query | Fields | Result |
|---|---|---|
| `print_overhangs` | `bodies`, `down` ([x, y, z], any length) or `bed_face` (a face reference; not both; neither: the one analysed body's [print orientation](#a-bodys-print-orientation) when it is a direction, in design coordinates, else [0, 0, −1]), `angle` (45), `deviation` (mm; the 3MF export's 0.03 when left out) | `down` (unit), `angle`, `bodies`: [{`body`, `name`, `area` (mm²), `overhang_area` (mm²), `share` (0 to 1), `triangles`: [[x, y, z, x, y, z, x, y, z], …]}], `overhang_area`, `area` and `share` of all of them |
| `print_thickness` | `bodies`, `minimum` (0.8), `deviation`, `triangles` (true; false: the summary only), `max_triangles` (at most this many pieces per body) | `minimum`, `bodies`: [{`body`, `name`, `thinnest` (mm, or `null` when no ray met the other side: an open mesh), `at` (the point of the thinnest wall on the surface, or `null`), `to` (the point on its other side), `regions` (connected groups of the thin pieces), `thin_triangles` (how many pieces), `triangles` (where the walls are under the minimum, as above: a thin triangle of the mesh whole, or the thin pieces of one thin only in part; left out with `"triangles": false`), `truncated` (true when `max_triangles` left some out)}], `thinnest`, `at`, `regions`, `thin_triangles` (and `truncated`) of all of them. Over MCP `triangles` is false unless the query gives it |
| `print_estimate` | `bodies`, the `estimate` fields (`enabled` taken and ignored) | `volume`, `area` (mm³, mm²), `shell_volume`, `infill_volume`, `filament_volume` (mm³), `mass` (g), `length` (m of filament), `cost` (or `null` without a price), `material` (its name; the names of several, comma-separated), `material_id` (`null` for several), `density` (g/cm³; of several, the filament's mean), and `bodies`: the same per body with `body` and `name` |

### Print profiles > Export to a slicer

**A part per settings group.** A body's settings are
those of each placement written (of the `occurrences` picked, when some
are). A body whose placements all print alike (the same material,
values and slicers' own keys, wherever each comes from) is one part,
named after the body. One whose placements print otherwise (a material
or a value of an occurrence or of a component up their path) is one
part per group of placements that print alike, in the order of each
group's first placement: each part has its group's placements, its
filament slot (by its material, as any part's) and its own values, and
is named after the body and the group's occurrences, the first three
named (`Body2 (Box:2)`, `Body2 (Box:1, Box:3)`, `Body2 (Box:1, Box:3,
Box:4 and 2 more)`). The parts share the body's mesh; `bodies` and
`meshes` list the body once, `filaments` and `printed` each part.
On the print bed, the pieces and the build's objects take each
placement in its part, as they are put on the bed.

## Purge volumes

| Query | Fields | Result |
|---|---|---|
| `purge_volumes` | `bodies` (uids of the bodies printed, in order; the design's but a [reference wing](solid-features.md#wing-structure-ribs-and-spars) when left out) | `multiplier`; `slots`: `{material, name, color, appearance, purge_into, purge_out, bodies}` (the export's slots, above; the values used: the material's own or its colour's); `volumes[from][to]`: `{computed, volume, edited}` (`volume` the one used, `edited` set by hand) |
| `purge_defaults` | `color` (`#RRGGBB`; mid grey when left out) | `{purge_into, purge_out}`: what a material of that colour without its own values takes (the material editor's empty fields) |

## Print bed faces

- The `bodies` query gives a body's `print_bed_face`: `{"face"` (as
  assigned), `"faces"` (a name of each face it finds at the marker),
  `"error"}` (only when it cannot lie on the bed: `the print bed face is
  gone`, `the print bed face is not planar` when its surface is no plane,
  `a surface body is not printed` for a body that is no solid or mesh
  body (one that became a surface body, or a file that stored one; it can
  be cleared all the same), else why its plane is not found, such as
  a renamed face that two faces fit alike); left out without one. A face
  that is gone stays kept, for when it comes back (undo).

## Print plates

Queries:

- `{"query": "print_plates"}` → `{"plates": [{"id", "name", "index",
  "items": [{"body" | "occurrence", "name", "count", "missing": true when
  gone}], "values": [{"key", "name", "value", "text"}], "pieces",
  "bodies": [{"body", "name", "occurrence", "occurrence_name"}]}],
  "unplaced": [{"body", "name", "occurrence", "occurrence_name"}]}`:
  `pieces` the objects the plate prints (the first plate's with the
  placements on no plate), `bodies` each placement it prints once, as
  the export makes them (a body item's first shown placement, an
  occurrence item's bodies by their paths, `occurrence` empty for a body
  not placed; `print_settings` of each gives the settings
  the export gives it), `unplaced` the placements on no plate. Nozzle
  assignments add `nozzles`, `filaments` and `printer_nozzles` ([Nozzle
  assignments of print plates](#nozzle-assignments-of-print-plates)).

Export (`export` of a 3MF; on the print bed, `on_bed` implied; no
`bodies`, `occurrence`, `occurrences`, `whole` or `bed_face` with it):

- `"plates": "one_file"`: every plate in the one file, for the slicers that
  keep several plates. The Bambu family (and no `dialect`) lays plates out
  on a grid of `ceil(sqrt(n))` columns (one more when the square root rounds
  down), each a plate's width and depth plus a fifth apart, rows towards
  −Y; each plate is a `<plate>` block of `model_settings.config` with
  `plater_id` (from 1), `plater_name`, `locked`, a `model_instance` per
  object on it (`object_id`, `instance_id` 0, `identify_id`) and the plate
  settings the family keeps per plate when the project does not set them
  for every part (`spiral_mode` `true`/`false`, `print_sequence` by its
  name), never as an object's override. PrusaSlicer 2.9 and later reads
  its beds from where the objects lie: the beds on its grid growing in
  rings from the first ((0, 0), (1, 0), (0, 1), (1, 1), (2, 0), …), a bed's
  size plus a gap of 3/10 of its diagonal (at most 100 mm) apart; it keeps
  `spiral_vase` and `complete_objects` for the whole project, so a part's
  own value of one is left out with a warning. Cura has one build plate:
  refused.

- `"plates": "file_per_plate"`: a file per plate beside the path,
  `<name> - <plate name>.3mf` (characters a file name cannot have become
  `_`; a name that gives the file of a plate before it, compared ignoring
  case, takes ` (2)`, ` (3)`, …: `A/B` and `A:B` write `<name> - A_B.3mf`
  and `<name> - A_B (2).3mf`), each plate a project of its
  own; an empty plate writes no file.
  For Cura and PrusaSlicer before 2.9.

- `"plate": "Vase"`: that plate alone, in the path.

Through MCP, `model_export` with `"format": "3mf"` takes these fields and
the other 3MF and print bed fields of `export` (`dialect`, `on_bed`,
`center`, `drop`, `auto_orient`, `bed_face`, `spacing`, `occurrence`,
`occurrences`, `whole`) and answers with this result
(`docs/mcp.md`): `{"name": "model_export", "arguments": {"path":
"kit.3mf", "format": "3mf", "plates": "one_file", "dialect":
"bambu_studio"}}`. Each file of `file_per_plate` must be a new file in
the folders the agent may write to, or an existing one there with
`"overwrite": true`, checked before any is written.
Without `bodies`, `plates` or `plate` (and no `occurrence`, `occurrences`
or `whole`), `model_export` writes the visible bodies only
([Export of the visible bodies](import-export.md#export-of-the-visible-bodies)):
a Print Regions body's hidden source stays out of the slicer's project;
`"bodies": []` writes every body.
The application's File › Export of a 3MF file sends the same fields
(`plates` or `plate`, `dialect`, `on_bed`, `center`, `drop`;
app/COMMANDS.md *Export and 3D Print*).

## Narrow print-in-place gaps

| Query | Fields | Result |
|---|---|---|
| `print_min_gap` | `bodies` (body uids; empty or left out: the printed bodies at the marker, solids and mesh bodies), or `plate` (a [print plate](#print-plates) by id or name: the printed bodies that print on it; not both), `gap` (mm, greater than zero; left out: the design's user parameter `print_in_place_gap` when it is a length greater than zero, else 0.3 mm) | `gap`, `gap_from` (`query`, `parameter` or `default`), `bodies` (how many were checked), `pairs`: [{`a`, `b` (body uids), `names`, `distance` (mm), `on_a`, `on_b` (the closest points, design coordinates), `touches` (the bodies touch elsewhere: the gap is beside their contact)}], the closest first, `closest` (the smallest distance, `null` without pairs), `touching` (pairs that touch or overlap; their contact is `interference`'s), `unmeasured` (pairs that touch whose faces the kernel could not measure: a narrow gap beside their contact is not ruled out) |

- **Errors:** a body that is not there at the marker, or a distance the
  kernel cannot measure, answers `{"error": "..."}`; an unknown plate,
  `bodies` with `plate`, a gap that is not greater than zero and unknown
  fields are refused.

## Filament changes at print heights

| Query | Fields | Result |
|---|---|---|
| `filament_changes` | `plate` (id or name; the design's own schedule when left out), `trial` (one event as `set_filament_changes` takes it, not in the schedule: below) | `plate` (`{id, name}` or null), `inherited` (the plate takes the design's), `layer_height`, `first_layer_height` (the plate's process), `start` (the filament the plate starts with: its first body's `{material, appearance, name}`), `choices` (what a change can change to: each of the design's own materials in each appearance it offers, `{material, appearance, name, color}`; Send to Slicer's rows), `changes`: `[{height, kind, material, appearance, message, material_name, color, boundary, print_z, layer, source, place, at, body, places, left_out, warning, found_as, event}]` (`height` the height used: given, or worked out, null when left out; `boundary` the layer boundary it happens at, `print_z` what the slicer gets, `layer` that layer's number from 1; `source` `height`, `plane` or `face`; `place` where it is, in words: `10 mm`, `Plane3`, `a face of Body1`; `at`, `body` and a face's `places` for an event at a plane or face; `left_out` and its `warning` in words, `left_out` also for the earlier of two on one boundary; `found_as` a face an edit renamed, by the name it is found as; `event` the event as the schedule keeps it, to edit and set again; `error` for an unknown material), `notes`, `schedules`: `[{plate, name, events}]` of the whole design; with `trial` also `trial`: `{height, place, body, warning}` |
| `filament_change_preview` | `bodies` (uids; when left out every shown printed body, a [reference wing](solid-features.md#wing-structure-ribs-and-spars) only when a plate has it) | What Send to Slicer draws over the view while its Filament changes section is open: `bands` (`[{color: "#RRGGBB", triangles: [x, y, z, …]}]`, nine numbers per triangle, design mm: each shown placement cut at its plate's layer boundaries in the colours it prints with, as `print_colors`), `rings` (six numbers per segment: where each change's boundary crosses the placement), `notes` (events left out) |

## Print jobs: geometry only or a print project

The **`print_job`** query answers what a job sends, before Send:

| query | fields | answer |
|---|---|---|
| `print_job` | `bodies` (uid or name, in the list's order), `dialect` (the slicer), optional `materials` (the job's choices so far per body: a material id or `null`; bodies not listed take the design's material, their own or their component's, else `null`; unless every body is listed, a mixed list is made sendable: the bodies without a material take the first body's, so that the list shows what is sent), optional `choose` (`{"body", "material"}`: a choice in the list; without `body` it is Set to all), optional `occurrences` (per body the occurrences picked, as the export takes them; else those shown), optional `plates` (`true`: the design's print plates are sent, not `bodies`, below) | `delivery`, `status`, `bodies`, `common`, `printer`, `process`, `notes`, `left_out`, `settings_notice`, `capabilities`, and `refused` for a refused choice (below) |

The answer: `delivery` (`geometry` or `project`), `status` (`receiver`:
geometry only, the receiver's own settings; `complete`: a printer, a
process and every material chosen; `partial`: some parts come from the
receiver's defaults, or the destination leaves chosen settings out),
`bodies` (`body`, `name`, `material`, `material_name`), `common`
(`{"material", "mixed"}`: the job-level value, the material every body
has or `mixed`), `printer` and `process` (`{"chosen", "name"}`), `notes`
(in words, what comes from the receiver's defaults: no printer, a printer
with only MitCad's own settings, no process), `left_out` (in words, the
chosen settings the destination does not take), `settings_notice` and
`capabilities` (`project`, `printer`, `materials`, `sends`, `note`).

The delivery is by the export's rule on the settings the export reads
(`Document::job_settings`): each body at the occurrences it is sent at,
and the design's filament changes and pauses, which make a project too.
With `plates` it is that of an export of the plates: every body the
plates print, with its plate's own values and filament changes; its
material is the design's unless `materials` gives it one (`null` for
every body the plates print after None and Set to all), and `bodies`,
`common` and `choose` stay about the bodies listed. One case differs: a
filament change above the top of the print is left out only when the
export has made the meshes, so that a file with nothing else chosen is
then geometry only.

## Print service check

| Query | Result |
|---|---|
| `print_service_check` | Optional `bodies` (uids) and `components` (uids or names, or `{"component", "occurrence"}`, as the `properties` query takes them: a component's bodies with its sub-components'); every body of the design when both are left out. Answers `printable` and `not_printable` (body uids), `bodies` (one per body: `body`, `name`, `component` and `component_name` (none for the root's), `printable`, and `places`, one per occurrence path that places it: `path` (`O1/O4`, none for the root's), `path_name`, `printable`, and for a place that is not printable `component`, `component_name` and `library` of the part that forbids it and its `message`), `parts` (each non-printable part's placement once: `component`, `component_name`, `occurrence` (its path by names), `library`, `designation`, `license`, `message`), `components` (those asked for) and `message` |

## A body's print orientation

| Command | Fields | Result |
|---|---|---|
| `set_print_orientation` | `uid` (body), `face` (a planar face of the body at the marker by its topological name) or `down` ([x, y, z], any length; not both); neither takes the orientation away | `print_orientation` as the `bodies` query gives it (null when taken away); undo step `Set Print Orientation of Body1` / `Clear Print Orientation of Body1` unless nothing changes; it recomputes what `set_print_bed_face` recomputes: print-shaped and print-bridged holes and splits for the print bed |

- **The `bodies` query** gives `print_orientation`: `{"face", "faces"}`
  for a face (beside `print_bed_face`), or `{"down": [x, y, z]}`
  for a direction, with `"error"` when it cannot be used (the face's
  reasons; `a surface body is not printed` for a direction too); left out
  without one.

## Bodies sent as one part

The result's `merged` says what was done: `name` (the part's, the file's
name), `joined` and `joined_names` (the bodies in the union), `apart`
(`{body, name, reason}` of each body that went in as it is), `triangles`
and `volume` (mm³, 3MF) of the part. `bodies` and a 3MF file's `meshes`
still list each body written.

## Print appearances

| Command | Fields | Result |
|---|---|---|
| `set_print_appearance` | `uid` (a solid body), `setting` (below; null or left out takes the body's own away) | `print_appearance` as the `bodies` query gives it; one undo step unless nothing changes |

`setting`:

- **`bodies`** lists `print_appearance` for a body with relief: the
  setting's fields and `own` (false for one it takes from the body it was
  made from or its linked source). A pattern's copy takes its source's, on
  the same faces, a copy of a sheet that a sheet feature built again too; a
  linked design's body and a library part's bring theirs, until one is set
  here.

### BUILD: profile assemblies > derived_part

The first body of a placed part's component (named `Part<n>`). To make
it, the model:

2. copies its visible bodies in (with `bodies`, only those);

- **Bodies** (`bodies`): only the source's bodies of these names, in the
  source's order: one part of a library design of several parts
  ([linked-designs.md](linked-designs.md), *Library designs of several
  parts*); every visible body when left out. A body it names that the
  design does not show in the options chosen is a warning; when it shows
  none of them, the feature fails with that reason. Such a part also
  gives the frames of its design's joints, `<feature>:mount(joint.F12.a)`,
  on which a joint between two of its parts joins them.

### Panels in the cut list and wood grain > A panel's grain in the view and edge banding

**A panel's grain in the view.** The `bodies` query gives a body of a
BUILD panel whose grain is set (`build_edit`'s `grain`) `grain`: the way
the grain runs as a unit vector in the body's coordinates, its design's
x `[1, 0, 0]` for `width`, y `[0, 1, 0]` for `height`
(`Document::body_grain`, `core/model/src/build/part_info.rs`). Other
bodies, and a panel whose grain runs along its longer side, have none,
unless the body has a grain direction of its own, which comes first
([A body's grain direction](#a-bodys-grain-direction)).
Textures laid along the grain (`projection` `grain`, [Built-in wood and
panel textures](app-and-agents.md#built-in-wood-and-panel-textures)) follow it by a
seventh rule (`appearance::grain_axes_along`,
`core/model-base/src/appearance/grain.rs`): on a face of such a body, u
and v come from the six rules, then where the body's direction seen in
the plane of u and v keeps at least 0.5 of its length (`GRAIN_ALONG`:
within 60° of the plane), u is that direction seen in the plane and v =
(u × v) × u, so the face is not mirrored. The faces across it (a panel's
end grain) keep u and v. A panel's big faces and the edges along the
grain then show it the way it is set, whatever their longest side. The
application follows the rule exactly (`app/render/GrainProjection.hpp`)
in the shaded view, the rendered view, Render Image, `mitcad-cli render`
and the web page's glTF; the USDZ export reads `body_grain` itself.

## A body's grain direction

- **Which grain counts**: `Document::body_grain` gives the body's own
  direction first, else its Build panel's Grain (`width` along its
  design's x, `height` along its y), else none. The `bodies` query gives
  it as `grain`, with `"grain_own": true` when it is the body's
  own; a Build panel's body has `"build_panel": true` (its Grain is set
  in its own panel, which also drives the cut list and Nest Parts: those
  keep the panel's Grain). The views, the renders and the exports lay
  textures along the grain by it with no change of their own (the
  seventh rule of `appearance::grain_axes_along`: the faces within 60° of
  it take it, the faces across it keep their own rule as end grain);
  the USDZ export reads `body_grain` itself.

## Panelize

- `result`: `bodies` (default) or `components`. With `components` the
  document adds a `component_from_bodies` feature right after the
  Panelize for each panel, in the same undo step: each panel moves into a
  component of its own, placed where it is. An edit keeps those in step
  (new faces get one, faces gone and a change to `bodies` remove them; a
  component that has features, occurrences or drawings of its own
  refuses that: `Left has features, occurrences or drawings of its own;
  delete them first, or keep Result Components`). They use the panels, so
  the Panelize is deleted with its dependents.

## Deleting Build operations

- `bodies`: each component's go by one Remove Body feature.

## Visibility and display

- **Bodies.** The `bodies` query and the design file list `"visible":
  false` for a hidden body. A command that makes a Thicken thicken a
  surface body hides that body
  ([Thicken hides its surfaces](sweeps-surfaces.md#thicken-hides-its-surfaces)).

### Visibility and display > View › Show of the whole design

- A hidden kind is left out of the view in every component, linked ones
  included: `origins` the design's origin planes, axes and point and the
  joint origins, `planes` the construction planes, `axes` the construction
  axes and coordinate systems, `points` the construction points, `curves`
  the Intersection Curves and the other curve features drawn with the
  construction geometry, `planar_sketches` and `sketches_3d` the sketches,
  `surface_bodies` and `mesh_bodies` the bodies of those kinds (by the
  kernel's kind, the `bodies` query's `kind`: `sheet` and `mesh`), `joints`
  the frames of joints and as-built joints, `annotations` the design's
  annotations. A hidden surface or mesh body is not `visible` in the
  `instances` query and not `shown`: File › Export's Visible bodies leaves
  it out. No light bulb (`set_feature_visible`, `set_body_visible`,
  `set_occurrence_visible`, `set_origin_visible`) changes: showing the kind
  again shows what the light bulbs show.

### Visibility and display > The eyes of a component's folders

| Command | Fields | Result |
|---|---|---|
| `set_folder_visible` | `component` (an id such as `C1` or a component's name; left out: the root, `C0`), `folder` (`bodies`, `sketches`, `construction`, `origins`, `joints`, or the root's `annotations`), `visible` | undo step `Hide Sketches` / `Show Bodies` / `Hide Construction` / `Hide Annotations` / `Show Origins of Plate` / `Hide Origins of Plate` (the root's without a name) / `Show Joints` / `Hide Joints`; a component that is not there is refused, and `annotations` of another component than the root (`only the root has an Annotations folder`) |

- A hidden folder leaves everything in it out of the view: `bodies` the
  component's bodies (the `instances` query and what reads it, as an
  occurrence's light bulb does; the command previews too), `sketches` its
  sketches (planar and 3D), `construction` its construction planes, axes,
  points and Intersection Curves, `origins` the component's origin and
  joint origins. The component's folder is one for all its occurrences.
  No item's own light bulb (`set_feature_visible`, `set_body_visible`)
  and no body's Show When condition changes, and they can still be
  changed while the folder is hidden: showing the folder again shows what
  they show.

### Visibility and display > Transparent bodies and occurrences

- The `bodies` query lists `"transparent": true` for a body set so, the
  `components` query's occurrences `"transparent": true` for an
  occurrence set so, and the `instances` query `"transparent": true` for
  a placed body that is transparent itself or lies in a transparent
  occurrence (left out otherwise). The design file keeps
  `"transparent": true` on the body and on the occurrence (left out when
  false). A copy of an occurrence (Paste) starts opaque, as it starts
  shown; Paste New copies the transparency of the occurrences inside it.
  The design comparison lists a change as `transparent` or `opaque`.

### Visibility and display > Folders of the Bodies folder

- The `bodies` query lists `"folder"` for a body in one (left out
  otherwise).

## Appearances

| Command | Fields | Result |
|---|---|---|
| `create_appearance` | `id` (letters, digits, `_`, `-`; the next free `custom<n>` when left out), `name` (`Appearance<n>` when left out), `based_on` (a library or document appearance whose parameters it starts from, its texture and images included; the defaults below without it), any [parameters](#appearance-parameters) | `id`; undo step `Create Appearance Red` |
| `edit_appearance` | `id`, `name` and any parameters (`"texture": null` removes the texture) | undo step `Edit Appearance Red` unless nothing changes; the library's are refused (copy one with `based_on`) |
| `delete_appearance` | `id` | `bodies`: those that used it, which get the default look, and `faces` (`{"body", "face"}`) that used it, which get their body's, in the same undo step `Delete Appearance Red`; it also goes from the materials' lists of appearances and the components' choices |
| `set_body_appearance` | `uid`, `appearance` (an id of the library or the document, or null for the default look), or `expression` (a text: an appearance id, else the name of one appearance, `switch(Color; 'Black'; 'paint_black'; 'White'; 'Paint - White'; 'plastic_white')`; [Bindings](core.md#bindings-values-from-expressions)) | `{}`; undo step `Set Appearance of Body1`; an appearance outside the list of the design's material the body is made of joins that list in the same step ([A body's appearance and its material](#a-bodys-appearance-and-its-material)) |

| Query | Fields | Result |
|---|---|---|
| `appearances` | `ids` (optional: only these appearance ids) | the library's appearances in the application's order, then the document's, each: `id`, `name`, the parameters, `library` (true for the built-in ones), `display_color`, `class`, `bodies`, `faces`, `online_texture` (below) |

- **The listing:** `display_color` is sRGB, the colour of the shaded view
  without textures, exports and drawings: the base colour, times the
  texture's `tint` in linear light where it has one. `class` is its own,
  a library appearance's by its id, else `other`. `bodies` holds the uids
  of bodies that use it, also those not at the marker, `faces` the
  `{"body", "face"}` of faces that use it. The texture is listed with its
  embedded images as digests, no image data for any appearance
  ([Texture map sets](#texture-map-sets)). A library look whose texture
  set can be fetched has `online_texture`
  ([Library textures: CC0 texture sets fetched for library looks](linked-designs.md#library-textures),
  `embed_library_texture`).

### Appearances > Appearances of faces

- The `bodies` query lists them per body as `face_appearances`:
  `[{"face" (as assigned), "appearance", "faces" (a name of each face it
  finds at the marker; empty when the face is gone)}]`, left out when
  there are none. Before them it lists the faces that keep the look of the
  body they came from (a Combine's `keep_appearances`, [Faces keeping tool
  appearances](solid-features.md#faces-keeping-tool-appearances)),
  one entry per face with `"kept": true` and `from` (that body): no
  command sets or clears those, and a face with an appearance of its own
  is not among them.

## Materials

What bodies are made of (`core/model-leaves/src/material.rs`,
`document/materials.rs`, `api/materials.rs`). A material is an object:

| Command | Fields | Result |
|---|---|---|
| `create_material` | `id` (the next free `custom<n>` when left out), `name` (`Material 1`, `Material 2`, ... when left out, never `New …`; a copy `<its source's name> (copy)`, `(copy 2)`, ..., a copy of a copy counted on from its source's name; free among the design's and the libraries' names), `density`, `appearance`, `appearances`, `filament`, `slicer`, `variants`, `class` (stored on the material, but `plastic` for `fdm_plastic` when the material has print settings, which make it an FDM plastic anyway; left out, a copy keeps its source's class and a new one is stored as worked out, see `library_items`; a new `wood` one without `appearance` or `appearances` gets the class's look, `wood_oak`), `sheet_process`, `based_on` (a material whose fields it starts from, by id, or a library's item `{library, id}`: Duplicate, with the appearances it carries; 1 g/cm³ and nothing else without it), `version`, `origin`, `machining`, `properties`, `reference`, `dataset` (an entry of the [material dataset](#material-properties); not with `based_on`), `library` (`user` or `project`: made as a new item file of that library, [Items where they live](printing.md#print-profiles)), `project` | `id`; undo step `Create Material Acme PETG` (with a library item's appearances, one step). With `library`: `id`, `library`, `version` (1), `path`, the file's undo step; `version` and `origin` refused |
| `edit_material` | `id`, and the fields that change: `name`, `density`, `appearance` (null: none), `appearances`, `filament` (its keys are set, a key with null removed), `slicer` (a slicer's own keys by slicer id, a key with null removed), `variants` (every variant, in the place of those it has), `variant` (one: `{"printer", "nozzle", "filament"}` sets its values, a key with null removed, and makes it when the material has none of that printer and nozzle; `{"printer", "nozzle", "remove": true}` removes it), `class`, `sheet_process` (null takes it away), `version`, `origin`, `machining`, `properties`, `reference`; `library`, `project` (that library's item: the change applied key by key on its newest version and the design's copies) | undo step `Edit Material Acme PETG` unless nothing changes; a built-in one is refused (`create_material` with `based_on`, or with its id, makes one the design can change); `dataset` is refused. With `library`: `version` (the library's new one; the old one when nothing changed), `path`, one undo step for the file and the design's copies; `version` and `origin` refused |
| `delete_material` | `id`; `library`, `project` (that library's item file) | `bodies` and `components` that named it: they use the built-in of the same id when the deleted one took its place, else none of their own; its hand-set purge volumes go with it ([Purge volumes](printing.md#purge-volumes)); undo step `Delete Material Acme PETG`. With `library`: `path` (removed), `kept` (the design's copies that stay, its own unsaved items from then on: those bodies or components use), `removed` (unused copies taken out); one undo step with the file |
| `set_component_material` | `component` (uid, `C0` the root, or name), `material` (an id, or null: none of its own), `appearance_id` (one of the material's appearances for the component's bodies without one of their own; left out: the material's default; refused without a material), `library` (`base`, `user`, `project`: `material` is that library's item), `project` | `{}`; undo step `Set Default Material of Arm` unless nothing changes; a library's item is copied in first (or the design's copy of it reused) in the same step |
| `set_body_material` | `uid`, `material` (a built-in id below or one of the design's materials; with `library` that library's item; null: none of its own), `appearance` (`replace`: the material's appearance becomes the body's; `keep`: the body keeps its own; left out: replace unless the body's appearance was set by hand), or `appearance_id` (instead of `appearance`, refused together: the appearance for the body, one the material offers or one that joins its list), `library` (`base`, `user`, `project`), `project`, or `expression` (a text: a material id, else the name of one material; [Bindings](core.md#bindings-values-from-expressions)) | `{}`; undo step `Set Material of Body1` (material, appearance and the material's grown list together; a library's item copied in, or the design's copy of it reused, in the same step); nothing recomputed; the body must exist at the marker |

| Query | Fields | Result |
|---|---|---|
| `materials` | | the built-in materials the design does not replace, in their order, then the design's: the fields above, `built_in`, `replaces_built_in` (a design's material with a built-in's id), `class` (its own or worked out, as in `library_items`), `class_fixed` (true when print settings make it an FDM plastic), `display_color` (its appearance's), `appearances` (every one it offers, its default first; the default alone without a list, none without an appearance), `bodies` (uids of bodies that name it), `components` (whose default it is) and `component_appearances` (`{"C2": "plastic_black"}`: the components that chose one of its appearances) |
| `body_material` | `body`, `occurrence` (the path that places it, `O1/O4` or names) | the material's fields and `source`: `body` (with `made_from`, the body whose material it is, when the body takes the material of the body it was made from), `component` (with `component`, whose default it is) or `default` (the built-in default's fields, steel, which stands for a density only: the body has no material; with `print_material`, `id` and `name` of what a slicer gets meanwhile: the print default `pla`); `appearance_set_by_hand`; for a material with variants `variant` (as `print_settings`' `filament` gives it, null: the base) |
| `material_conflicts` | `bodies`, `material` (null: their components' default) | `bodies`: `{uid, name, appearance}` of those whose appearance was set by hand and would change: the new material does not offer it |

### Materials > A body's appearance and its material

- **Set by hand:** a body's appearance is set by hand when it has one and
  the material it is made of does not offer it. The `bodies` and
  `body_material` queries mark such a body `appearance_set_by_hand`; the
  application asks before replacing one (`material_conflicts`). A
  component's default material does not change its bodies' appearances.

### Materials > Material targets

| Query | Fields | Answer |
|---|---|---|
| `material_targets` | `component` (a uid) or `bodies` (uids) | `{component, default, source_edits, bodies, shared, mixed, bindings, overrides, source_link}` |

- `component`: the bodies the component owns directly at the marker, in
  the order of their uids: hidden bodies too, each once however many
  times the component is placed, never the bodies of its child
  components, and not a linked design's envelope body. A component with
  no bodies of its own has none. `bodies`: those bodies, each once (after
  the component's when both are given).

- `default`: the component's own default material
  (`set_component_material`), null without one or for `bodies`.

- Each of `bodies`: `uid`, `name`, `component`, `visible`, `material`
  (what it is made of as the `body_material` query finds it, null when
  nothing names one: never the built-in default), `material_name`,
  `source` (`body`, `component` or `default`, as `body_material`'s),
  `own` (its own assignment, null without), `expression` (its material
  binding, null without). A body a linked design makes (a component
  linked from a file, or a component of such a design linked with its
  components; not a library part) has `linked` (that linked component),
  `given` and `given_name` (the material the design gives it when the
  link was last read, null for none) and `override` (a material set on
  it here, or a binding, that differs from what the design gives: kept by
  Update Link).

## Surrounding bodies

| Query | Fields | Result |
|---|---|---|
| `surrounding_bodies` | `body` (uid), `occurrence` (the path from the root by ids, `"O1/O4"`, that places it; none or `""` for a body of the root, and none for a component placed once), `within` (mm, default 1, 0 or more) | `within`; `anchor` {`body`, `occurrence`, `name`}; `bodies`: every other placed body whose shortest distance to it is at most `within`, the nearest first (then by body and occurrence), each `body`, `occurrence` (ids, `""` in the root), `name`, `visible` (as the `instances` query says: its own light bulb, its component's Bodies folder and every occurrence on its path), `distance` (mm, 0 for touching or overlapping bodies); `measured` (the pairs the kernel measured) |

## Design review

| Query | Fields | Result |
|---|---|---|
| `design_review` | `scope` (`all` by default, a component uid or name, or an array of feature uids), `checks` (rule ids; all when omitted, none for an empty array), `print` (`auto` by default, `true`, `false`) | `findings`: `rule`, `level` (`error`, `warning`, `info`, the Notice levels), `target` (feature uid, body uid, plate id or user parameter name), `message`, `advice`, `guide` (`topic`, `anchor`); `errors` (print checks that could not run: `rule`, `target`, `message`); `print` (`enabled`, `bodies`, `contexts`, `default_nozzle_diameter`, `default_layer_height`) |

## Display States

| Query | Fields | Result |
|---|---|---|
| `display_states` | | in the order saved: `name`, `origin`, `isolated`, `show` (every kind and group by its key, as the `document` query's), `scoped` (by occurrence path, while any), `folders` (by component, the folders hidden, while any), `features`, `bodies`, `occurrences` (each light bulb by uid: true shown), `named_views` (the named views that bring it, while any), `shots` (the render shots that show by it, by name, while any), `drawing_views` (`{"drawing", "view"}` of the drawing views that show by it, while any) |

## Appearances that follow a feature's faces

| Query | Fields | Result |
|---|---|---|
| `feature_faces` | `uid` (a feature) | `uid`, `name`, `bodies`: `[{"body", "faces" (indices in the body's face order), "names" (a name of each face: the feature's own where it has one)}]`, empty when the feature has no faces at the marker; `appearance` when one follows its faces |

- **Which appearance a face shows:** its own face appearance first, then
  that of the last feature in the timeline whose faces it is among and
  that has one, then its body's. The `bodies` query lists a feature's at
  the start of the body's `face_appearances` as `{"feature",
  "appearance", "faces"}` (no `face`), with only the faces of the body it
  paints, and leaves it out of a body where it paints none; the view, the
  rendered preview, the faces' colours in STEP, IGES and 3MF files, USDZ
  and the filament painting of a slicer's 3MF read the same result.

- Only a body the linked feature or a later one set has its face names
  read for a link (a body's shape at the marker is its last setter's):
  the `bodies` query and `feature_faces` leave the other bodies' faces
  unread.

### Appearances that follow a feature's faces > Filament materials of single faces

- **Listed.** The `bodies` query's `face_appearances` entries have
  `filament_material` when the face has one.

## The material new designs start with

- **`component_appearance`** in a row of the `bodies` query: the appearance
  a body shows from the component whose default material it is made of, when
  one was chosen with it (`set_component_material`'s `appearance_id`, or a
  new design's default material). Left out for a body with an appearance or
  a material of its own, and where none was chosen. The design's pictures,
  shaded drawing views and STEP, IGES, OBJ, USDZ and URDF files show the
  body in it too (`Document::shown_appearance`).

## Simulation: a component placed repeatedly

- **Bodies in commands.** `add_simulation_study` and
  `edit_simulation_study` take each of `bodies` as before (a uid or a
  name: in the file form without `occurrence`, placed by its component's
  first placement) or as `{"body": "F1.b0", "occurrence": "O2"}` (as
  `set_isolation` takes a body): the body by uid or name, the occurrence
  path from the root by uids (`"O1/O4"`) or names (`"Arm:1/Screw:2"`),
  kept as the study body's `occurrence` (uids). An occurrence that is not
  there is refused (`there is no occurrence …`); a path that does not
  end in the body's component is refused (`<study>: body … is not in the
  component that its occurrence places`), and so is one body twice in the
  same placement (`<study>: body … is listed more than once in the same
  placement`; a body given without a path is in its first placement, so
  `"F1.b0"` and `{"body": "F1.b0", "occurrence": "O1"}` are the same
  placement when `O1` is the first).

- **Per body, every placement.** These name a body by uid and apply to it
  in every placement the study has it in: a material override
  (`materials`), a nonlinear study's plastic body (`nonlinear.plastic`; a
  law taken from the material is that of the body's first placement in
  the study), an idealisation (`idealisations`, beam or shell), and a
  heat generation's `bodies` (heated in each placement).

## Simulation: glyphs, probes, sections and mesh sizes

- **Local mesh sizes on whole bodies:** a local size of the mesh settings
  takes `bodies` (uids, each one of the study's bodies; `<study>: body …
  has a local mesh size but is not in the study`) beside or instead of
  `faces`, `edges` and `vertices`: `{"bodies": ["F1.b0"], "size": 2}`.
  The body is meshed with that size as its element size in place of the
  study's `max_size`, finer or coarser (the smallest when several name it;
  its smallest element no larger than that); the local sizes on faces,
  edges and vertices still apply (`MeshSettings::for_body`). The report
  lists it as `Local size on 1 body`.

## Simulation studies

- **Study:** `name`, `kind` (`static`: linear static analysis; `modal`
  and `buckling`: [Modal and buckling
  studies](#modal-and-buckling-studies); `thermal` and
  `thermal_stress`: [Thermal simulation
  studies](#thermal-simulation-studies); the other analyses come with
  their phases), `bodies` (each `body`, and
  `occurrence`, a path from the root, for a body placed by a component),
  `materials` (a material id for a body instead of its own; without one
  the body's own, through its occurrence path), `supports`, `loads`,
  `load_cases` (none: one case of every load with factor 1), `mesh`,
  `solver`, `contact_tolerance` (mm, default 0.1: faces of different bodies
  this close count as touching).

| Command | Fields | Result |
|---|---|---|
| `add_simulation_study` | `name` (when left out, the next free name of its `kind`: `Static1`, `Modal1`, `Buckling1`, `Thermal1`, `ThermalStress1`, `Nonlinear1`, `Topology1`, `Aircraft1` for `aerodynamics`, `DropTest1` for `drop`; `Thermal2` when `Thermal1` exists), `kind`, `bodies` (uids or names, or `{body, occurrence}`: the body in a placement, [a component placed more than once](#simulation-a-component-placed-repeatedly)), `materials` (`{body, material}`, the body by uid or name), `supports`, `loads`, `load_cases`, `mesh`, `solver`, `contact_tolerance` (each in the file form above) | `name`; undo step `Add Bracket` |
| `edit_simulation_study` | `name`, `new_name`, and any of the parts of `add_simulation_study`: each one given replaces the study's | `name`, and `settings_off` when [bodies taken off](#simulation-bodies-taken-off-a-study) had settings; undo step `Edit Bracket` (none when nothing changes) |
| `delete_simulation_study` | `name` | undo step `Delete Bracket` |
| `copy_simulation_study` | `name`, `new_name` (`<name> Copy`, numbered when taken, when left out) | `name`; the study's type, bodies, settings, materials, supports, loads, contacts and probes, without its mesh and results; undo step `Add Bracket Copy` |
| `solve_simulation_study` | `name`, `cache` (a results folder: current results are taken from it, new ones written to it), `vtk` (a `.vtu` file of one load case: the mesh with the displacement, von Mises, stress and strain averaged at the nodes, the shear strains the tensor's components, half of the engineering ones, the body per cell), `load_case` (the VTK file's; the first when left out) | `study`, `from_cache`, `file` (the results file written), `vtk`, and the results in brief as `simulation_results` gives them; refused in words while the check finds problems |
| `clear_simulation_cache` | `cache` (the folder) | `removed`: the results files removed |

| Query | Fields | Result |
|---|---|---|
| `simulation_studies` | | each study in its file form, with `body_names`; a study this version of MitCad cannot open has only `name`, `identity`, `available` (false) and `why` (in words): it stays in the design as it is, and `delete_simulation_study` alone takes it |
| `simulation_check` | `study` | `study`, `ready`, `problems` (in words), `notes` (in words, not problems) |
| `simulation_results` | `study`, `load_case` (one; all when left out), `at` (a point to probe, mm) | `solved` (false when the session has no results of the study), `current` (whether they are of the design as it is now), `key`, `bodies`, `mesh` (`nodes`, `elements`, and `bodies`: per meshed body the checks after meshing: `body`, `nodes`, `elements`, `size` (the largest element, mm), `volume` and `body_volume` (mm³) with `volume_difference` (the mesh's over the body's, minus 1), `node_distance` (the largest distance of a boundary node from its face's surface, mm), `missing_faces` (faces left without a boundary triangle), `straightened` (curved edges kept straight, or curved part of the way, to keep their elements valid and not nearly flat), `unsnapped` (boundary nodes left short of their surface for the same reason), `quality` (`min_dihedral`, `max_dihedral` in degrees, `min_radius_ratio`, `mean_radius_ratio`, `min_scaled_jacobian`, `min_jacobian_ratio` (the curved elements' smallest Jacobian over their straight-sided shape's: 1 when all are straight, near 0 for one folded nearly flat; the mesher keeps at least 0.1), `slivers`, `radius_ratios`: the elements counted by radius ratio in tenths, 0 to 1), `coarse_curves` (rounded faces with fewer elements than the `curvature` asks for, the smallest element being too large for them), `notes` (the mesher's stages that stopped early); and `warnings`: what the mesh makes less sure in the results, in words: elements too large for how a thermal stress study's temperature curves through them, a volume more than 1 % off, faces left out, a mesh that ran out of elements, too few elements on small rounded faces, a nearly flat element at a body's largest stress, which may then read too high, and in a modal or buckling study elements more than 8 times as long as a body's walls are thick, which make its frequencies or multipliers read too high; and, only when there is such an element, `flat_at_peak`: per load case and body its most stressed node's place `at` (mm), `body`, `load_case` and its `jacobian_ratio`), `solver` (`method`, `dofs`, `memory` in bytes, `device`: what the solves ran on), `units`, `cases` (each `name`, `max_displacement` and `max_von_mises` with their `value` and the node's place `at`, `min_safety_factor` (yield strength over von Mises, bodies with a yield strength only), `reactions` per support (`force`, `moment` about the origin), `iterations`), `probe` (with `at`: the `body` and per case the `displacement`, `von_mises`, `principal`, `stress` and `strain` there, as the colors show them, or `outside`; both lists are xx, yy, zz, xy, yz, zx, and a shear strain in it is the tensor's component, half of the engineering shear strain `simulation_field` gives: G is the shear stress over twice it) |
| `simulation_cache` | `cache` (the folder) | `files`, `bytes` |
| `simulation_field` | `study`, `load_case` (the first when left out), `quantity` (`displacement` by default, `displacement_x`, `displacement_y`, `displacement_z`, `von_mises`, `max_principal`, `min_principal`, `tresca`), `scale` (the deformed shape's displacement scale; 0: undeformed; left out: the largest displacement a twentieth of the mesh's size) | `solved`, `current`, `load_case`, `quantity`, `unit` (`mm` or `MPa`), `scale`, `min`, `max`, and the outside of the mesh as `points` (x, y, z after each other), `values` (one per point, stresses averaged at the nodes) and `triangles` (three point indices each, counter-clockwise from outside): the results view's colour contours |

## Thermal simulation studies

Heat conduction and thermal stress (the data in
`core/model/src/simulation/thermal.rs`, the
solver in `mitcad-fea`'s `thermal.rs` and `analysis.rs`). A thermal study is
steady unless it has `over_time`
([below](#thermal-studies-over-time)). Two more `kind`s
of the studies above, with the same commands, queries, results folder and
undo:

- **Thermal conditions** (`name`, `type`, and the entities): `temperature`
  (faces, edges or vertices held at `temperature`, °C); `heat_flux` (faces,
  `flux` W/m² into the bodies, negative out); `heat_generation` (no
  entities: `power` W/m³ in `bodies`, uids, every body of the study when
  left out); `convection` (faces, `coefficient` W/(m²·K) above 0,
  `ambient` °C: `h (T − T∞)` leaves each face); `radiation` (faces,
  `emissivity` above 0 and at most 1, `ambient` °C: `ε σ (T⁴ − T∞⁴)` in
  kelvins leaves each face, nonlinear, solved by Newton's method to a
  change below 1e-10 of the largest absolute temperature, at most 50
  iterations). Faces with no condition are insulated. Names are unique in
  the study; temperatures above absolute zero.

## Simulation: each study's material of a body

The `simulation_studies` query gives each study's `body_materials`, one
per body in the order of `bodies`: `body` (and
`occurrence`), `name` (as `body_names`), `material` and `material_name`
(what the study uses), `override` (true when the study's `materials`
names one for the body: the study's own, used by this study only), `own`
and `own_name` (the body's own material through its occurrence path, which
an override never changes) and `own_set` (false when nothing sets one and
the body takes the built-in default). Study Material and the Browser's
rows under a study read it. `edit_simulation_study`'s `materials` without
a body removes its override. Test: `cli.simulation_study_materials`.

## Simulation: heat loads on whole bodies

A `convection` or `radiation` thermal condition also takes `bodies`:
whole bodies by uid, each one of the study's bodies. A body stands for
all its outer faces, in every placement the study has it in. The
condition keeps the body, not a list of faces, so it follows the body's
faces when the model changes. Where a bonded contact that is not
suppressed covers a face, on either side, the condition does not act:
only the area outside the contacts loses or takes heat, whether the faces
are named or a body's. A body whose only convection or radiation is inside
a joint has no temperature determined by it. `faces` and `bodies` can be
given together,
and a face both names counts once. One of the two must name something:
"Heat: Air: it names no face or body". A `heat_flux` still takes faces
only, and a `temperature` faces, edges or vertices; neither names bodies
("only a heat generation, a convection or a radiation names bodies").

## Simulation: aerodynamics of an aircraft

| Field | Meaning | When left out |
|---|---|---|
| `surfaces` | each `name`, `role` (`wing`, `tailplane`, `fin`) and `bodies`, without its control surfaces, or `wing` | no wing: Check says so |
| `surfaces[].wing` | the Wing or the Wing Structure it takes its shape from ([an aircraft linked to its wing](#linked-wings)); null: none | read off its `bodies` |
| `surfaces[].mirror` | only one half is modelled, the other is its mirror image (it counts in the mass too) | false |
| `surfaces[].stations` | values typed over the ones read: `at` from the root (0) to the tip (1), `chord` (mm), `twist` (degrees, nose up) | as read |
| `surfaces[].section` | a table of the section's `reynolds`, `angle` (degrees), `lift`, `drag` and `moment` coefficients; on a swept wing those of the section across the sweep | from the outlines by `section_source` |
| `surfaces[].section_source` | what gives the sections' coefficients from the outlines: `model`, a trained model, or `estimate`, formulas fitted to measured airfoils | `model` for a wing, `estimate` for a tailplane and a fin |
| `controls` | each `name`, `kind` (`elevator`, `aileron`, `rudder`, or `flap`: both sides go together, and neither the balance nor a pilot's stick moves it), its `surface`, and its `bodies` (one, or the left and the right one) or `from`, `to` and `hinge` | none, or those of the linked Wing Structure |
| `controls[].from`, `to`, `hinge` | its ends from the root (0) to the tip (1) and the hinge's place along the chord (0.3 to 0.98; 0: the whole section turns) | read off its bodies: the gap is the hinge |
| `fuselage` | its bodies | none: a warning says what is missing |
| `forward`, `up` | directions in the design's coordinates | found: the tail lies behind the wing, the fin stands up, else by the wing's section |
| `speed` | m/s, up to 100 | the flight with the highest lift-to-drag ratio |
| `height`, `temperature` | above the sea, m, and the air's there, °C | 0 and 15 |
| `mass` | the whole flying aircraft, kg; the bodies are counted heavier or lighter to match it | the bodies' by their materials, and the added masses |
| `center_of_gravity` | in the design's coordinates (mm) | from the masses |
| `added_masses` | what is not modelled: `name`, `mass` (kg), `at` (mm) | none |
| `rough_surface` | the skin is rough from the nose on, as a 3D printed one: more drag; the highest lift stays a smooth wing's, and `warnings` say that the real stall speed can be 10 to 20 % higher | false |
| `extra_drag_area` | the drag of a landing gear or wires as an area, mm² | 0 |
| `target_margin` | the stability margin wanted, by the mean chord (0 to 0.5), for the results' `balance_advice`; it changes no result and keeps them current | 0.1 |

## Simulation: load cases, forces and reactions

| Command | Fields | Result |
|---|---|---|
| `mesh_simulation_study` | `name` | `study`, `nodes`, `elements`, `bodies` (each body's checks), `idealised`, `from_cache` |

| Query | Fields | Result |
|---|---|---|
| `simulation_mesh_estimate` | `study`, `mesh` (mesh settings in place of the study's) | `study`, `elements`, `at_least`, `nodes`, `bodies` (`name`, `elements`, `at_least`, `refused`), `idealised`, `memory` (`needed`, `limit`, bytes), `fits` |

## Simulation: fatigue

`solve_simulation_study` and `simulation_results` give `analysis` `fatigue`
with:

- `bodies`: the same for each with its `name`, `curve` as above,
  `largest_stress` (von Mises, MPa) with its place, `yield_strength`,
  `yield_safety_factor` (the yield strength over that stress: what the loads can
  grow to before the first of them makes the material yield; null without a
  yield strength; `warnings` says when it is the lower one) and `events`: each
  one's `damage` (with its part of the cycles it makes with another), and of
  its own most damaging cycle there the `amplitude` and `mean`, the fully
  reversed stress that does as much (`reversed`; null when the mean stress
  alone breaks the part) and the `life` of it alone; and `together`, the
  cycle two of them make when they take turns (`names`, `amplitude`, `mean`,
  `reversed`), null where it does no more harm than each one's own;

## Simulation: vibration

`solve_simulation_study` and `simulation_results` give `analysis` `vibration`
and no `cases`; `vibration` holds:

- `bodies`: each one's `name`, largest `stress` with its place `at` and
  `frequency`, `yield_strength` and `safety_factor`;

## Simulation: drop

A study of the kind `drop`, **Drop Test** in the app and named `DropTest1` when
no name is given, lets its bodies fall on a hard floor, or strikes them with a
hard ball, and solves what happens in time with their inertia.
`add_simulation_study` and `edit_simulation_study` take its settings as `drop`;
the whole object replaces the study's:

| Field | |
|---|---|
| `height` or `speed` | what is fallen, in mm, or the speed at the impact, in m/s (at most 1000): the bodies', or the ball's. One of them is needed |
| `direction` or `first` | the way down as a vector, or the one face, edge or corner that hits first (`{"faces": […]}`, `{"edges": […]}`, `{"vertices": […]}`): the bodies fall square onto a face, and with their center of mass above an edge or a corner. Without either the way down is −Z. What cannot hit first, because another part of the bodies is lower then, is refused by the solve |
| `friction` | the coefficient on the floor and between bodies without a contact of their own; 0.3 |
| `ball` | `{"mass": kg, "diameter": mm, "at": {"faces": […]}, "point": [x, y, z], "direction": [x, y, z]}`: a hard ball flies into the bodies, which rest. `mass` is needed, and `at` (a face, an edge or a corner, hit in its middle) or `point`; with a face, `point` chooses the place on it. Without `diameter` it is a steel ball's, without `direction` it flies square into the surface. A struck study may have supports, and has a floor only when `direction` or `first` is given |
| `time` | the time solved, in s; without it, it is found from the size, the speed and the materials, and the solve ends when the impact is over |
| `mass_scaling` | a time step in s: elements that need a shorter one are made heavier. Without it no mass is added |
| `frames` | the moments kept, 1 to 400; 40 |
| `bodies` | what a body does past its elastic limit where that is not its material's own: `{"body": uid}` with `elastic: true`, or `tangent_modulus` (MPa, and `yield_strength` when not the material's), or `curve` (`[[strain, MPa], …]`); `breaking_strain` or `never_breaks: true`; `rate: {"coefficient": C, "reference": 1/s}`, by which the yield stress grows with the speed of straining (`1 + C ln(rate / reference)`) |

**The results** (`solve_simulation_study`, `simulation_results`) have
`"analysis": "drop"` and `drop`:

- `bodies`: for each `name`, `mass` (kg), `highest_stress`, `yield_strength`,
  `tensile_strength`, `passes_yield_strength`, `passes_tensile_strength`,
  `plastic_strain`, `yielded_by` (the first moment kept at which it has
  yielded, null for one that has not), `permanent_displacement`,
  `deceleration` (g, of its center of mass), `broken_elements`, and how it was
  calculated (`elastic`, `breaks`, `follows_strain_rate`);

## Simulation: cooling

**Results.** `simulation_results` has `analysis` `cooling` and `cooling`:

- `bodies`: `body`, `heated` (`power`, `temperature`, `no`), `highest`, `mean`
  (°C), `power` (W made, or what keeps it at its temperature), `to_air`,
  `radiated`, `to_bodies` (W passed on to bodies it touches), `thermal_resistance`;

## Simulation: bodies taken off a study

`edit_simulation_study` with `bodies` takes the settings of each body the study
has no more off it in the same undo step, unless the command gives that part of
the study itself. Its answer names them in `settings_off`, which is left out
when none went:

```json
{"cmd": "edit_simulation_study", "name": "Bracket", "bodies": ["F1.b0"]}
```

```json
{"name": "Bracket", "settings_off": [
  {"body": "F2.b0", "body_name": "Lid", "setting": "material"},
  {"body": "F2.b0", "body_name": "Lid", "setting": "bolt", "name": "Bolt1"}]}
```

| Query | Fields | Answer |
|---|---|---|
| `simulation_bodies_off` | `study`, `bodies` as `edit_simulation_study` takes them | `settings`, the same rows for what would go; nothing changes |

| `setting` | What goes |
|---|---|
| `material` | the body's row in `materials` |
| `mesh_size` | the body in the `bodies` of `mesh.local`, and the whole size when it names nothing else |
| `plastic` | the body's row in `nonlinear.plastic` |
| `drop_law` | the body's row in `drop.bodies` |
| `beam`, `shell` | the body's row in `idealisations` |
| `thermal_condition` | the body in the condition's `bodies`, and the condition when it names nothing else; `name` is the condition's |
| `kept_body` | the body in `topology.keep_bodies` |
| `contact` | the contact whose `itself` it is; `name` is the contact's |
| `bolt` | the bolt whose body it is; `name` is the bolt's |
| `aircraft_part` | the body in a surface, a control surface (`name`) or the fuselage (no `name`); a control surface without its ends and its hinge goes with its last body |
| `heat` | the body's row in `cooling.heat`, its power or its held temperature |
| `emissivity` | the body's row in `cooling.emissivities` |

A body the study has in several placements keeps what names the body alone until
the last placement goes; a kept body, a bolt, an aircraft's part or a heat that
names a placement goes with that placement, and its row has the `occurrence`. A
heat's placement is the one `bodies` names: a heat with an `occurrence` also goes
when `bodies` then gives its body without one. Supports, loads, contacts on faces, sizes on
faces, edges and vertices, and a cooling study's fans and vents stay, and
`simulation_check` says what they no longer find.

## Linked wings

`simulation_surfaces` gives each surface's `linked`: null, or `feature`, `name`
and `type`, `occurrence`, `controls`, and `bodies`, those that weigh as this
surface now.

**What follows a change.** The results are `current: false` after a change of
the wing, its structure and control surfaces, a part's material or the
placement, and current again when it is undone. `simulation_surfaces`,
`simulation_flight` and `simulation_flight_modes` always have the wing as it is;
solving again brings the results after it. A link to a wing that is deleted
stays in the study, and `simulation_check` names it (`Wing: the wing it is
linked to is gone`); a suppressed or failed one is told too. A surface that has
a Wing Structure's parts as its `bodies` cannot be read off them: the message
says to link it.

## Simulation: curves around a section and along a path

- `bodies`: one for each cut body, with its `name`, its two `sides`, and its
  `lowest` and `highest` value (`{pressure_coefficient, place, point}`; null
  where the body has no value). No bodies: the plane misses them all.

- `along_flow` is false, and `bodies` is empty, for a plane that stands square to
  the flow: a body's front and end are not in it.
