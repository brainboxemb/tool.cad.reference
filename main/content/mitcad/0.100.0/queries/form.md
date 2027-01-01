{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "form",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/form.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/form.json)

Queries

## Upstream example (not replay-verified)

```json
{
  "component": "C3",
  "query": "form"
}
```

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `form` | none: the design's own form; or `values` alone: the design's own form with these values tried, as the `configure` command takes them (`null`: the formula back); or `component` (or `occurrence`): an inserted component's, with optional `parameters` (values to try, as `set_component_parameters` takes them; null: the row's value) and `config` (a row of its source to try instead of its own); or `library` and `values` (as `insert_component`'s `parameters`): a library part's before it is inserted ([Options of inserted components](parameters.md#options-of-inserted-components)) | the design's form: `fields`, `sections`, `rows`, `row`, `problems` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)); with `values` the form they would give, with the cascade's `moves` and `refused` (the rule that refuses them, or null) as `configure` answers them, without computing the design; a component's: the source's form in the component's values, a bound field `driven` with `bound` and `parameter`, and `parameters`, `config`, `row`, `designation`, `error`, `variants`; a library part's: the form with `moves`, `refused`, `library`, `rev`, `component`. Nothing changes |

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

## MitCad Cloud: links to a library's component

`link_parse` answers `link` with `form` `library/insert`, `library`,
`version`, `component`, `row` (decoded, or null) and `copy`. `link_target`
reads the library's page and the version's manifest, without a sign-in and
without fetching a file of the library, and answers `target`: `kind`
`library_component`, `title` (the component's name), `author` (the
publisher's), `library` (`key`, `name`, `versions` as `library_info` lists
them), `component` (as an item of `library_components`, at the link's
version), `version`, `row` and `copy`. It is `not_found` with `detail.code`
`library_missing`, `version_missing` (not there, in review, rejected or
hidden) or `component_missing` (not in that version). The row is not
checked: the size table is in the component's design, which is fetched only
by `community_library_fetch`.

# Parameters, configurations and properties

The commands that add, change, rename and delete parameters and their
groups (`add_parameter`, `set_parameter`, `add_parameter_group`, …) and
the `parameters`, `parameter_groups`, `form` and `evaluate` queries are in
[Timeline and parameters](core.md#timeline-and-parameters) and
[Values](core.md#values); this file describes what their fields mean
(limits, allowed values, text parameters, groups) and the commands and
queries of tables, configurations, component options and properties.

### Parameters > Typed parameters and parameter forms

Typed and published user parameters, their form properties, the parameter
groups' form properties and the `form` query: see
[parameter-forms.md](../../../../docs/parameter-forms.md). The commands
and the `form` query are in [Timeline and
parameters](core.md#timeline-and-parameters); a component's form is in
[Options of inserted components](#options-of-inserted-components).

### Configurations: options, rows and rules > Rules

- **Actions**:
  - `{"option": "Length", "values": [...]}` allows only these values, and
    `{"option": "Color", "exclude": [...]}` not these (expressions in the
    option's unit; a text option's are texts);
  - `{"option": "Length", "min": "…", "max": "…", "step": "…"}` restricts
    a number option's range (any of the three; expressions in its unit;
    they may be given with `values` or `exclude` in one action);
  - `{"require": "<condition>", "message": "…"}` and `{"forbid":
    "<message>"}` reject the combination;
  - `{"warn": "<message>"}` allows it with a warning: `warnings` of
    `configure` (the command and the query) and of the `form` query
    (docs/configurations.md);
  - `{"in_table": "Made", "columns": {"Color": "Color"}}` requires
    the combination to be a row of a table: [Configurations and
    tables](#configurations-and-tables).

## Options of inserted components

- **The rows of a closed table** (**Only these rows**; not its open
  options). An option in `parameters` chooses the row as the row's name in
  `config` does: the row sets its other parameters too (a pin's Size
  brings its diameter and length), at the insert, at a later change and
  when a bound value changes. Without `config` the values may name only
  some of the options: when one row alone has them, it gives the others
  (listed in `moves`).
  - Refused in words, with nothing changed: values that no row has
    together (`Pin: no row of its table has Size M9 (its rows have M6, M8,
    M10)`, `… has Length 40 mm with Size M6 (its rows have 20 mm there)`),
    and a value of a parameter that the row sets otherwise, given with the
    option (`D 7 mm does not go with Size M8: that row has D 8 mm`). The
    `configure` and `form` queries refuse neither: they answer the values
    moved to a row, with the `moves`.
  - A change to another row, by its option or its `config`, lets go of the
    component's own constants that go with a row: the parameters the row
    sets, and with `config` also the options. A value given in the same
    command, one bound to this design's parameters, an open option and the
    cut length stay. A `config` that an option bound to this design's
    parameters does not allow is refused (`Size follows a parameter of this
    design, so the row M6 cannot be chosen: …`).
  - A parameter that the row sets may still be given a value of its own in
    a command without an option of the rows.

**What options add to other commands and queries.** These are described
in their own entries; with options they take or give (`insert_component`'s `parameters`, `config`, `moves`, `refused` and `reused`: [Component commands and queries](assemblies.md#component-commands-and-queries)):

| Elsewhere | With options |
|---|---|
| `update_library_parts` | a part with options: its `rev` and `config` as for other parts, which can be in the same command; `changes` |
| `build_place` | `part.parameters` ({option: expression}) beside `part.config`; the command's own `parameters` win for a name in both, and the cut length is `length`'s ([BUILD's commands](build.md#commands)) |
| `form` | with `component` (or `occurrence`): the source's form in the component's values, a bound field `driven` with `bound` and `parameter`; `parameters`, `config`, `row`, `designation`, `error`, `variants`. With `library` and `values` (as `insert_component`'s `parameters`): the form before it is inserted, with `moves`, `refused`, `library`, `rev`, `component`; nothing changes |
| `components` | `has_options` ([Which components have options](#which-components-have-options)); a component whose source keeps values per occurrence: `per_occurrence` ({parameter: text}); one with variants: `variants` (`name`, the Browser entry's; `components`, the family in the design's order) |
| `library_parts`, `parts_list` | a component with options has `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's). `parts_list` counts components with options in one row by source, values (per-occurrence ones left out) and designation |

### Options of inserted components > Which components have options

The `components` query gives `"has_options": true` on a component with
options to change: a library part or a linked design inserted with
options (a derived part made with `parameters`, a BUILD part, or a
design linked with its components and options) whose source design has a
published parameter (a field of its `form`) or a configuration option.
Left out on any other component: one inserted without options, a linked
design whose source has neither, a component of the design's own and the
design itself. These are the components whose `form` query (with
`component`) has fields or whose `configure` query (with `component`)
lists options; the app shows the Browser's gear on their rows only
(docs/ui-conventions.md, "A configurable component's gear"). The source
is read as the design keeps it and nothing is configured: a component
whose values its source cannot be made in still has its options, and its
card says what is wrong.

A library part whose design has options, linked without `parameters`
(placed in its row unchanged: Place Component's card left as it opened),
is linked as its bodies in its row as before (its name, designation and
body names, its version and row with `update_library_parts`), and its
library record says it has options (`"options": true`). It has them all
the same: `"has_options": true`, and the `configure` and `form` queries
with `component` answer its library design's options in its row, with no
values of its own (`parameters` empty). `set_component_parameters` on it
replaces it, in every place (or in the one `occurrence`), by the same
library part inserted with the values and the row given, as
`replace_component` does (its occurrences, the joints on them and its
origins, hidden or shown, stay), in one undo step `Change Options of …`; from
then on it is a component with options. Its stored properties (a typed
`Part number`, `Supplier`, `BOM Structure`) stay too, which
`replace_component` itself does not keep, and so do those of the
components inside it. In every place (its only
`occurrence` is that too) its name follows as **Names** above says:
`ISO 4017 M6x20` with Size M10 is `ISO 4017 M10x20`, a name typed stays.
What is on its faces stays on them in the new size, and what is on one the
new options leave out is marked and named in `link_messages`
([Linked faces followed on a
reread](linked-designs.md#linked-faces-followed-on-a-reread),
"Components with options").
`replace_component` itself keeps the old name, or takes the one it is given.
A copy (`"link": false`) has the design's own parameters and no options.

### Feature definitions > curve_through_points

- `form`: `spline` (the default, left out of the definition) or
  `straight`.

### Bodies > Linked designs without bodies

`insert_component` linked whole (no `parts`, `parameters` or `config`) of a
design whose features before its marker make no bodies (only sketches, 3D
sketches, Curve Through Points curves and construction planes, axes and
points; a linked design of that kind inside it too) and that has at least
one of them takes it as a skeleton:

- The linked component is read only like any linked design, its link's
  feature a base feature without bodies (`linked_tree: true`). After it,
  each sketch and construction feature of the design (the root's and those
  of every shown occurrence of its components, in timeline order) is a
  feature of the linked component with the design's name and light bulb: a
  sketch on `xy` with its own `frame` where the design solved it, its
  curves and points with the design's ids and `fixed`, without
  constraints, dimensions, projections, patterns, offsets, blocks or
  equations (texts stay); a construction plane, axis or point as a `fixed`
  one. A 3D sketch (`spatial_sketch`) the design solved comes on `xy` with
  its own `frame` where the design solved it, its points and curves with
  the design's ids and solved values (normals, radii, spline end tangents),
  without constraints, dimensions, reference curves, patterns or planar
  records (texts stay); one the design could not solve is not brought. A
  Curve Through Points (`curve_through_points`) comes as a curve through
  fixed points (`{"point": […]}`) in the same order, with its `form` and
  each point's corner radius (a parameter owned by the linked feature), a
  spline's `start` and `end` against a fixed plane (`{"origin", "normal"}`)
  touching the support where the end met it, so its end directions are
  the design's; the places are read from the design's evaluation. Points
  made by Points from Coordinates come as fixed construction points, and
  the linked lines and curves end on them. Coordinates are the design's
  root's, or its one component's when the design is inserted as that
  component. The design's mount frames come as for any link. No new
  feature type or field is stored for them.

#### Wing edges, skins, joints > Skins

| Field of `skins[]` | Meaning |
|---|---|
| `id`, `name` | `k1` to `k499`; left out: Skin or Shell |
| `form` | `sheet` (left out): in every panel one body round the nose, or an upper and a lower one where it starts behind the leading edge. `shell`: one closed hollow body over neighboring panels, for printing or laying up |
| `sides` | `both` (left out), `upper` or `lower` |
| `panels` | the sections' ids; left out: all of the structure's |
| `start`, `end` | where on the chord it starts and ends: `ratio`, `distance` from the leading edge, or `spar`, the middle of that spar. Left out: the leading and the trailing edge. `end` at the main spar makes a D-box that follows the spar |
| `thickness`, `lower_thickness` | square to the wing's surface; the lower side's left out: `thickness` |
| `root_wall`, `tip_wall` | a shell's end walls; left out: `thickness` |
| `material`, `grain` | as edge stock's |

#### Wing edges, skins, joints > Joints

| Field of `joints[]` | Meaning |
|---|---|
| `id`, `name` | `j1` to `j499`; left out: Joiner |
| `at` | `root`, or the section at whose outer end the wing comes apart |
| `form` | `straight` (left out) or `angled`: bent at the joint, along each panel |
| `section` | `rod`, `tube`, `rectangle`, `square_tube` or `rectangular_tube`, as a spar's |
| `chord_ratio` or `chord_distance`, `vertical` | where it is in the wing's section, as a spar's |
| `inner_depth`, `outer_depth` | how far it goes into the side nearer the root and the other one, along itself |
| `minimum_depth` | what it goes in at least; left out: one and a half times its height |
| `clearance` | round it in its sockets |
| `sleeve_wall` | the wall of a tube round it in each side; left out: none |
| `pins` | more pins beside it: `id` (`x1` to `x8`), `chord_ratio` or `chord_distance`, `diameter`, `depth` into each side, `clearance` |
| `material`, `sleeve_material`, `pin_material` | materials' ids |

#### Wing edges, skins, joints > More findings

`wing_structure_info` then also has `edges`, `skins`, `joints` and `controls`,
each entry with its `members`: `key`, `name`, `body`, `uid`, `mirrored`,
`material`, `stock`, and `outline`, `axis` or `hinge_line`. A rib has `stock`,
and `lightening` (`id`, `width`, `height`, `outline`) when it has such
openings; a finding has `parts`, the ids of the edge stock, skins, openings,
joints and control surfaces it is about, when there are some. `stock` is what a
part is made from: `form` (`sheet`, `bar`, `rod`, `tube`, `rectangular_tube`,
`block`, `shell`, `hardware`), its sizes, `length`, `end_angles` (radians, from
square), `grain` and `flat`. A refusal names what it is about in `parts`.

## Wing parts

It lists the bodies the structure has now, so an edit leaves no part of before:

- `parts`: `mark`, `name`, `body`, `kind` (`rib`, `spar`, `joined`, `edge`,
  `skin`, `joint`, `control`, `hinge`), `side` (`left`, `right`, seen from the
  seat, or `both`), `panel`, `quantity` (how often the design places it),
  `material` and `material_name` (null without one), `form`, `size` (`12 x 1
  mm`), `thickness`, `length`, `end_angles` (radians), `grain`, `volume`,
  `mass` (kg; null without a material), `output` (`dxf`: cut from its outline,
  or `3d`) and `reason`, why it has no outline;

- `stock`: bars, rods, tubes and blocks by `material`, `form` and `size`, with
  `marks`, `lengths` and `total_length`;

### Feature definitions > knurl

- `form`: `straight` (RAA, grooves along the axis), `diagonal_left` (RBL)
  and `diagonal_right` (RBR, grooves winding as a left-hand or right-hand
  thread's, at 30 degrees to the axis), `crossed_raised` (RGE: both
  diagonal sets, raised points) and `crossed_sunken` (RGV: sunken points).

#### Feature definitions > form > Form commands

| Command | Fields | Result |
|---|---|---|
| `form.create` | `primitive` (one of: `{"type": "box", "size": [x, y, z], "segments": [nx, ny, nz]}` (default 1 each), `{"type": "cylinder", "diameter", "height", "segments"` (round, default 8), `"rows"` (default 1)`}` about z with a cap at each end, `{"type": "sphere", "diameter", "segments"}` (a box cage of that many a side on the sphere, default 2), `{"type": "plane", "size": [x, y], "segments": [nx, ny]}` (facing +z: a surface body; default 1 each), `{"type": "face", "body", "face", "thickness"}` (a planar face's outline: one face, a surface body; with `thickness`, a slab standing on the face), `{"type": "cage", "cage"}` (a cage as the definition has it), `{"type": "kept_cage", "body"}` (the control cage kept with an imported body, where it is: [Forms from kept control cages](#forms-from-kept-control-cages))); `center` [x, y, z] (default the origin; a face's outline and a kept cage stay where they are); `symmetry` (optional: `"x"`, `"y"` or `"z"`, the plane through `center` square to that axis, the primitive's segments along it made even (a cylinder's round ones a multiple of four) so that vertices lie on it; or `{"origin", "normal"}`); `operation` (default `new_body`), `participants`, `name` (default the next `Form<n>`) | `uid`, `name` (`Form1`), `vertices`, `faces` (the stored half's counts), `closed`, `error` when the Form failed |
| `form.move` | `form`, `vertices`, `edges` ([a, b]), `faces` (ids in the whole cage), `by` [x, y, z], `preview` | `moved`: the stored vertices that moved; undo step `Move in Form1` |
| `form.rotate` | `form`, `vertices`, `edges`, `faces`, `axis` [x, y, z] (its direction), `origin` (default: the selection's centre), `angle` (radians, right-handed), `preview` | `moved` |
| `form.scale` | `form`, `vertices`, `edges`, `faces`, `factor` (every axis) or `factors` [x, y, z] (not zero), `center` (default: the selection's centre), `preview` | `moved` |
| `form.set_positions` | `form`, `positions` [{`vertex`, `at` [x, y, z]}] (a drag: where each vertex goes, in the whole cage), `preview` | undo step `Drag in Form1` |
| `form.extrude` | `form`, `faces`, `distance` (along the faces' normals, each vertex along the mean of its faces'; negative: inwards), `preview` | `vertices`, `faces` (the side faces on the edges round the selection); the faces moved keep their ids |
| `form.insert_loop` | `form`, `edge` [a, b], `at` (0 to 1 from a, default 0.5), `preview` | `vertices`, `faces` (the halves of the quads it split that got new ids), `edges` (the new edges across them); the loop runs across the quads on either side of the edge, from each to the one beyond its opposite edge, until it closes, meets the cage's boundary or a face that is not a quad (which takes the new vertex) |
| `form.delete_loop` | `form`, `edge` [a, b], `preview` | `removed_vertices`, `removed_faces`: the edge loop through the edge (on along the edge across at each vertex of four quads) goes, the faces either side of it become one and its vertices between two edges go |
| `form.delete_faces` | `form`, `faces`, `preview` | `removed_faces`, `removed_vertices` (those no face uses any more); the cage opens there |
| `form.fill_hole` | `form`, `edge` [a, b] (an edge of the opening: `boundary` in `form_cage`), `quads` (default false), `preview` | `faces`, `vertices` (the new ones), `closed` (whether the whole cage is closed after the fill); undo step `Fill Hole in Form1`. The opening the edge lies on (the loop of boundary edges through it) is filled with one face, or with `quads` and an even number `n` of edges round it with a grid of `a` x `b` quads (`a + b = n / 2`, `a` = `n / 4` rounded down; the corners where the opening turns most; the inner vertices on the Coons patch of its sides), as edge loops across one face would leave; an odd number of edges takes one face. The new faces run as the faces round the opening do. On a symmetric cage the mirrored opening is filled too; an opening across the symmetry plane (a face beside the plane taken out) is refused (`the opening crosses the symmetry plane: take the symmetry away to fill it`), as is an edge with a face on both sides (`a picked edge is not on an opening of the cage: ...`) and an opening that meets another at a vertex |
| `form.bridge` | `form`, `edges` ([a, b]: boundary edges of both sides), `loops` (default false: each edge stands for the whole opening it lies on, one edge a side is enough), `segments` (rows of quads across, 1 to 100, default 1), `preview` | `faces`, `vertices` (the new ones), `closed`; undo step `Bridge in Form1`. The picked edges make two runs along the boundary (two openings, or two runs of open edges, of as many edges each), joined with a strip of quads: the second side runs the other way along the strip, so that its faces run as the faces beside both sides; two openings are turned to where the joins are shortest; the rows between are straight between the joined vertices. On a symmetric cage the mirror image is bridged too, unless the bridge joins a side with its own mirror image. Refused in words: an edge not on an opening, more or fewer than two runs (`a bridge joins two openings or two runs of open edges: the picked edges make 3 apart`), sides of different lengths or an opening with a run |
| `form.crease` | `form`, `edges`, `vertices` (made corners), `sharpness` (left out or null: sharp for good; a number: that many steps; 0: smooth again, and the vertices not corners), `preview` | undo step `Crease in Form1` |
| `form.symmetry` | `form`, `plane` (null: none, the mirrored half becomes the cage's own; `"x"`, `"y"`, `"z"` through `center`, default the middle of the cage's box; or `{"origin", "normal"}`: the half on the side the normal points to is kept, the other becomes its mirror image), `center`, `preview` | refused when a face crosses the plane (`a face of the cage crosses the symmetry plane: insert an edge loop on the plane first`) |
| `form.set_cage` | `form`, `cage` (as the definition has it), `preview` | the cage replaced whole (an editor's own edit, an import), undo step `Edit Cage in Form1` |

#### Feature definitions > form > Forms from kept control cages

`form.create` with `"primitive": {"type": "kept_cage", "body": "F4.b0"}`
makes an editable Form of it, where it is (`center` is not used), in the
active component (activate the body's component first); the imported
body stays as it is: the Form's surface is the Catmull-Clark limit
surface of the cage, the same as the stored faces on the cage's regular
quads but not exactly near extraordinary vertices and T-junctions, so the
import does not replace the body (hide or delete it once the Form is as
wanted). A cage that does not map is refused in words (`a control point
of the kept cage has a weight other than 1 (a rational surface), which a
Form's cage does not have`, `the kept cage has control points beside its
vertices' own, …`, `the edges of the kept cage have knot intervals that
are not all the same, …`, `the body has no control cage kept with it`).
The `.f3d` import report's `form_cages` says of each kept cage (`cage`,
the file's entry; `body`) whether it maps (`form`) and, if not, why in
words (`why`); its text, `control cage of <body>: opens as an editable
Form` or `… does not open as a Form, the body stays as stored: <why>`.

## Form: one edit that turns and moves

`form.transform` scales a Form's picked cage vertices, edges and faces
along x, y and z, turns them and then moves them, as one undo step
`Transform in Form1` (Edit Form's Transform, whose handles do all three):

| Command | Fields | Result |
|---|---|---|
| `form.transform` | `form`, `vertices`, `edges`, `faces` (ids in the whole cage, as `form.move`), `factors` [x, y, z] (default 1 each), `angles` [x, y, z] (radians, right-handed, default 0 each), `by` [x, y, z] (mm, default 0 each), `origin` (default: the selection's centre), `preview` | `moved`: the stored vertices that moved; undo step `Transform in Form1` |

## Form: an edge or loop slid

`form.slide` moves an edge of a Form's cage, or a chain or loop of edges
that meet, towards the next edges without a change of the cage's
connectivity (Edit Form's Slide Edge):

| Command | Fields | Result |
|---|---|---|
| `form.slide` | `form`, `edges` ([a, b], ids in the whole cage: one edge, or one chain or loop), `by` (-0.99 to 0.99: the part of the way to the next edge), `preview` | `moved`: the stored vertices that moved; undo step `Slide Edge in Form1` |

#### Feature definitions > thread > Thread undercuts from public tables

Fields, each optional:

- `form`: `normal` (the default) or `short` (a hole's form D only: `the
  short undercut is for tapped holes: an external thread's undercut has
  one form`).

The `thread_undercut` query gives a size's row for the panels:

| Query | Fields | Result |
|---|---|---|
| `thread_undercut` | `designation`, `standard` (`iso_metric` when left out), `internal` (false when left out), `form` (`normal` when left out); for `custom` `major` and `pitch` instead of `designation`, and its `basis` (ISO metric when left out) | the size's undercut from the tables: `width`, `diameter`, `radius`, `clear_width` (g1 min, mm) and `angle` (30, degrees to the axis); refused for a pitch or form the tables have no row for |

## Turn Threading from the thread table

| Query | Arguments | Result |
|---|---|---|
| `cam_thread_standard` | `standard` (as `thread_sizes`; `iso_metric` when left out), `designation`, `inside` (false), `length` (the length X2 is worked out over; a taper pipe thread's standard length when left out), `pitch` (the pitch the depth is for; the standard's when left out), `tool_angle` (the tool's included angle; the form's when left out), `tip_radius` (a partial-profile insert's); without `designation`, a thread typed without a standard: `pitch` needed ("Give the thread's pitch."), `tool_angle` 60 when left out | A standard thread's numbers as Threading's panel fills them: `designation`, `form` (`iso`, `whitworth`, `npt`, `trapezoidal`), `angle` (the form's), `pitch`, `diameter` (X1: the major diameter outside, the basic minor diameter inside, `d - P` for a trapezoidal nut; a taper pipe thread's at its small end outside and its opening inside), `diameter_end` (X2 over `length`), `length` (none for a straight thread given none), `taper` (the change of the diameter per mm along the axis: 0.0625, or 0), `full_depth` (a full-profile insert's at `pitch`), `depth` (the depth the generation takes when it is left out) or, when the generation would refuse it, `depth_problem` (why, in words: also a `tip_radius` below 0, the other numbers still given). Without `designation` only `full_depth` and `depth` or `depth_problem` at `pitch`, as the generation takes them without a standard (Threading's panel passes the tip the operation's depth takes). Refused in words: a size not in the table, a multi-start thread, `custom`, a `length` not above zero |
| `cam_turn_face` | `setup` (a lathe setup), `input` (`{"kind": "face", "body", "face", "occurrence"}`), `inside` (false), `sub_spindle` (false: the main spindle's work coordinates) | The face in the setup's work coordinates as the generation measures a threaded face for the values left out, and as the panel fills Z Start, Z End and X1 from it: `z_start` (towards the face), `z_end` (towards the chuck), `diameter` (the largest outside, the smallest in a bore); `thread` when the model has one on the face ([The threads CAM reads from the design](manufacturing.md#the-threads-cam-reads-from-the-design)). Refused in words: a setup not on a lathe, a body not in the design, a face not on the turned profile |

### Feature definitions > sheet_punch

| Field | Meaning |
|---|---|
| `body` | the sheet-metal body |
| `sketch` | a sketch on the front or back surface of one of its flat faces; may be left out when the points are all `vertices`: the first vertex then decides the face and the surface the forms stand out of, and `angle` turns the forms from the face's own x axis (the axis a sketch made on the face gets) |
| `points` | the sketch's points (`"p3"`) or the centres of its circles and arcs (`"c5"`), or coordinates in it (`[x, y]`): one form at each; all on the face holding the first |
| `vertices` | optional: vertices (`{"body", "vertex"}`) of bodies of the punch's component lying on the panel's front or back surface (within 0.00001 mm) and on its material: one form at each too, after the sketch's points |
| `form` | `louver`, `dimple`, `knockout`, `lance`, `flanged_hole` or `component` (a form of the user's own) |
| `tool` | with `component`, needed: the body pressed into the sheet, the form's outside, read in its own component's coordinates, standing on that component's XY plane (the face) and rising along its Z axis (out of the face, as `direction` says); its X axis is the form's length (`angle` turns it) |
| `cutter` | with `component`, optional: a body cut through the sheet as it is, in the same coordinates (a hole, a slot, a louver's opening) |
| `length`, `width` | a louver's or a lance's length (along the form, at `angle`) and width (across), on the face |
| `height` | how far a louver, a lance or a flanged hole's collar stands out of the face |
| `diameter` | a dimple's diameter on the face (its lips' virtual sharps), a knockout's disc, a flanged hole's hole (at the collar's top) |
| `depth` | how far a dimple stands out of the face (its top) |
| `draft` | a dimple's wall (default 30 degrees) or a flanged hole's collar (default 0) slanted from square to the face; a slanted collar is a countersunk form |
| `radius` | the inside radius of a dimple's bends (default: the rules' bend radius) |
| `tabs`, `tab_width`, `slot` | a knockout's tabs holding its disc (1 to 12, default 2), each tab's width on the disc's rim (default twice the thickness) and the slots' width (default the thickness) |
| `open_side` | a louver's open side, `left` (default) or `right` of its length seen from the side it stands out of |
| `direction` | `out` (default): the forms stand out of the sketch's face; `in`: out of the other surface (the face pressed in) |
| `angle` | the forms' length from the sketch's x axis (default 0) |
| `clearance` | how far every form keeps clear of the face's bends (default twice the thickness and the rules' bend radius) |
| `flat` | how the Flat Pattern draws the forms: `formed` (default: the outline on the face and the inner lines, a louver's or a lance's creases where its ends reach the top, a dimple's top, a knockout's slots, a flanged hole's hole and collar), `footprint` (the outer outline only) or `mark` (a cross at each point, along the form's axes) |

### Queries > flat_pattern

A valid answer also has:

- `forms`: one per punch (`feature`, `form`, `"component"` for a component's
  form, `flat`, `direction` `up` when the forms stand out of the viewed side,
  `points`, and `curves` as lines, arcs and circles in flat coordinates); empty
  without forms ([sheet_punch](#sheet_punch)).

#### Components and occurrences > Component commands and queries > Options of inserted components in the components query

- `has_options` is true on a component with options to change: a library
  part or a linked design inserted with options (a derived part made with
  `parameters`, a BUILD part, or a design linked with its components and
  options) whose source design has a published parameter (a field of its
  `form`) or a configuration option; left out on any other component
  ([Which components have
  options](parameters.md#which-components-have-options)).

## Order lists

| Query | Fields | Result |
|---|---|---|
| `order_list` | `supplier` (an id or a name of a supplier; left out: of `shops` the one that sells the most of the parts, else of all); `shops` (the ids of the suppliers bought from); `region` (`FI`: the articles and links of that region; left out: every article, no links); `packs` (`[{"part_number", "packs", "pieces"}]`: the packs to order of a supplier whose part numbers mean packs, below); `pack_suppliers` (ids or names of further suppliers whose part numbers mean packs, for one that MitCad's list does not have); `kind`, `bom_structure`, `view` as `parts_list` has them; `form` (the id of one of the answer's `forms`) and `file_name` (without a type; `order` when empty) | `supplier` (`id`, `name`, `parts`: how many of the parts it sells, `numbers_are_packs`; null when no supplier sells any), `region`, `suppliers` (those to choose from, the most parts first), `lines`, `unresolved`, `left_out`, `totals` (`lines`, `pieces`, `unresolved`, `left_out`), `forms` (`id`, `name`, `extension`), with `form` also `files` (`name`, `text`) |

**Rows of several designs.** `parts_list` with `order` (true) adds
`order_parts` to each row: the parts it stands for with their quantities
in the whole design, their articles and choices, whatever the view and
`group_identical`. The library command `order_list` (`library_command`)
takes such `rows`, each with its `design` (a name) and `design_path` when
they come from several designs, with `supplier`, `shops`, `region`,
`packs`, `pack_suppliers`, `form` and `file_name`, and answers as the
query; a `choice` then has its `design_path`, and `parts` and `unresolved` their `design`. The Bill of
Materials window makes its list this way from the rows it shows.

## Modeled Threads of a library component

| Where | Field |
|---|---|
| `insert_component`, `replace_component` with `library` | `modeled_threads` (default false) |
| `set_component_parameters` | `modeled_threads` (true or false; left out: as it is), alone or with `parameters` and `config`, for every occurrence or for `occurrence` alone. One undo step |
| The answers of `set_component_parameters`, `library_parts`, the `configure` and `form` queries of a component or a library's component, `library_show`, `library_search`, `library_configure` | `threads`: whether the component has a thread, modeled or not (null: not known, a library whose index was written before it kept the threads). `modeled_threads`: the choice, false or true, or null where there is nothing to choose: no cosmetic thread in the row, or no library component |
| `mount_preview` and its `analysis_shape` with `library` | `modeled_threads` (default false): the bodies with their threads modeled, as the insert makes them |
| The answers of `insert_component`, `replace_component` and `mount_preview` with `modeled_threads`, and of `set_component_parameters`, `set_occurrence_parameters` and the `configure` and `form` queries of a component whose choice is on (the two queries without values to try) | `cosmetic_threads`: how many of its threads stay cosmetic all the same (0: all are modeled); with any, `cosmetic_threads_message`: that in words. Neither is there while the choice is off |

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

#### 2D drafting > Drafting constraints > `drafting_add_constraint`

- `sheet` (from 0): its paper space; else the model space. `expression`,
  `name`, `form`, `style` (an annotational one's dimension style, by
  name or handle), `text_at`: a dimensional one's.

- One undo step, `Add Aligned constraint to Drawing1`. Answer: `drawing`,
  `constraint` (`handle`, `kind`, `refs`, `dimensional` with `name`,
  `expression`, `value`: drawing unit or radians, `form`), `groups` (as
  `drafting_constraints`).

#### 2D drafting > Drafting constraints > `drafting_edit_constraint`

- `constraint` by handle or name. `expression` (its group solved again;
  refused when the geometry cannot reach it), `name` (the expressions
  that use it follow), `form`, `style`, `text_at`: at least one.
