{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "form",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/form.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/form.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `form` | | the design's form: `fields`, `sections`, `rows`, `row`, `problems` ([Parameter forms](#typed-parameters-and-parameter-forms-mitcad2691)) |

Options of inserted components

| Query | Fields | Result |
|---|---|---|
| `form` | (mitcad#2691) `component` (or `occurrence`) | the source's form in the component's values: a bound field is `driven` with `bound` and `parameter`; `parameters`, `config`, `row`, `designation`, `error`, `variants` |
| `form` | (mitcad#2691) `library`, `values` (as `insert_component`'s `parameters`) | the form before it is inserted, with `moves`, `refused`, `library`, `rev`, `component`; nothing changes |

## Typed parameters and parameter forms

Typed and published user parameters, their form properties, the parameter
groups' form properties and the `form` query: see
[parameter-forms.md](../../../docs/parameter-forms.md).

## Turn Threading from the thread table and the picked face

| Query | Arguments | Result |
|---|---|---|
| `cam_thread_standard` | `standard` (as `thread_sizes`; `iso_metric` when left out), `designation`, `inside` (false), `length` (the length X2 is worked out over; a taper pipe thread's standard length when left out), `pitch` (the pitch the depth is for; the standard's when left out), `tool_angle` (the tool's included angle; the form's when left out), `tip_radius` (a partial-profile insert's); without `designation` (mitcad#3641), a thread typed without a standard: `pitch` needed ("Give the thread's pitch."), `tool_angle` 60 when left out | A standard thread's numbers as Threading's panel fills them: `designation`, `form` (`iso`, `whitworth`, `npt`, `trapezoidal`), `angle` (the form's), `pitch`, `diameter` (X1: the major diameter outside, the basic minor diameter inside, `d - P` for a trapezoidal nut; a taper pipe thread's at its small end outside and its opening inside), `diameter_end` (X2 over `length`), `length` (none for a straight thread given none), `taper` (the change of the diameter per mm along the axis: 0.0625, or 0), `full_depth` (a full-profile insert's at `pitch`), `depth` (the depth the generation takes when it is left out) or, when the generation would refuse it, `depth_problem` (why, in words: also a `tip_radius` below 0, the other numbers still given). Without `designation` only `full_depth` and `depth` or `depth_problem` at `pitch`, as the generation takes them without a standard (Threading's panel passes the tip the operation's depth takes). Refused in words: a size not in the table, a multi-start thread, `custom`, a `length` not above zero |
| `cam_turn_face` | `setup` (a lathe setup), `input` (`{"kind": "face", "body", "face", "occurrence"}`), `inside` (false), `sub_spindle` (false: the main spindle's work coordinates) | The face in the setup's work coordinates as the generation measures a threaded face for the values left out, and as the panel fills Z Start, Z End and X1 from it: `z_start` (towards the face), `z_end` (towards the chuck), `diameter` (the largest outside, the smallest in a bore). Refused in words: a setup not on a lathe, a body not in the design, a face not on the turned profile |

## Punch

| Field | Meaning |
|---|---|
| `body` | the sheet-metal body |
| `sketch` | a sketch on the front or back surface of one of its flat faces |
| `points` | the sketch's points (`"p3"`) or the centres of its circles and arcs (`"c5"`), or coordinates in it (`[x, y]`): one form at each; all on the face holding the first |
| `form` | `louver`, `dimple`, `knockout`, `lance` or `flanged_hole` |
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

The sheet keeps its thickness: each form's other surface is its standing
surface offset by the thickness. A louver rises across its width from
its closed side to `height` at its open side, sheared open there, and
its ends ramp down to the face at 45 degrees along its length; a lance
is raised whole by `height` and sheared along both long sides, its ends
ramping at 45 degrees (a height below the thickness is a half-shear); a
dimple's wall slants by the draft to a flat top, its bends round; a
knockout cuts a ring of slots around its disc, broken by its tabs; a
flanged hole is a collar of the sheet's thickness with the hole through
it. The body stays a sheet: the punch is kept in the sheet's state
(`sheet_state`'s `overlays`, `{"type":"punch","feature":…,"panel":{…},
"side":"front","points":[…],"u_axis":[…],"v_axis":[…],"shape":{"form":
"louver",…},"flat":"formed","clearance":4,"thickness":1}`, the points and
axes in the panel's chart, `side` the surface the forms stand out of)
and pressed again wherever the panel lies, so Unfold, Refold, a flange, a
later cut or a rules edit keep it; a `sheet_fold` whose line leaves all
of a punch's forms on its moving side gives the punch to the moving
panel. The Flat Pattern keeps the blank flat and lists the forms
(`flat_pattern`'s `forms`: `feature`, `form`, `flat`, `direction` `up`
when the forms stand out of the viewed side, `points` and `curves` as
lines, arcs and circles in flat coordinates); the DXF draws them on the
layer `FORM`, as `flat` says. A sheet without forms has no `FORM` layer
and an empty `forms`.

## Thread undercuts from public tables

Fields, each optional:

- `form`: `normal` (the default) or `short` (a hole's form D only: `the
  short undercut is for tapped holes: an external thread's undercut has
  one form`).

The `thread_undercut` query gives a size's row for the panels:

| Query | Fields | Result |
|---|---|---|
| `thread_undercut` | `designation`, `standard` (`iso_metric` when left out), `internal` (false when left out), `form` (`normal` when left out); for `custom` `major` and `pitch` instead of `designation` | the size's undercut from the tables: `width`, `diameter`, `radius`, `clear_width` (g1 min, mm) and `angle` (30, degrees to the axis); refused for a pitch or form the tables have no row for |

## Punch: forms of components and vertices as points

| Field | Meaning |
|---|---|
| `form` | also `component`: a form of the user's own |
| `tool` | with `component`, needed: the body pressed into the sheet, the form's outside, read in its own component's coordinates, standing on that component's XY plane (the face) and rising along its Z axis (out of the face, as `direction` says); its X axis is the form's length (`angle` turns it) |
| `cutter` | with `component`, optional: a body cut through the sheet as it is, in the same coordinates (a hole, a slot, a louver's opening) |
| `vertices` | vertices (`{"body", "vertex"}`) of bodies of the punch's component lying on the panel's front or back surface (within 0.00001 mm) and on its material: one form at each too, after the sketch's points |
| `sketch` | may be left out when the points are all `vertices`: the first vertex then decides the face and the surface the forms stand out of, and `angle` turns the forms from the face's own x axis (the axis a sketch made on the face gets) |

### Files and version history > Comparison of versions

| Field | Content |
|---|---|
| `identical`, `summary` | nothing differs; one line, `d3 20 mm -> 25 mm, +1 feature, 2 features modified` |
| `document` | field changes: `field`, `from`, `to` (null: not there), `text` |
| `parameters` | `kind` (`added`, `deleted`, `modified`), `name`, `renamed_from`, `owner`, `owner_name`, `from` and `to` (`expression`, `unit`, `value`, `text`, `comment`, `kind`, `owner`, `published`, `type`, `group` when the parameter is in one), `fields` (what differs; `form`: its form fields), `text` |
| `features` | in `to`'s order, deleted ones where they were: `kind` (also `moved`), `uid`, `name`, `type`, `from_index`, `to_index`, `moved`, `fields` (field changes), `values` (`slot`, `label`, `from_parameter`, `to_parameter`, `from`, `to` in mm or rad, `from_text`, `to_text`, `text`), `sketch` (`entities`, `constraints`, `dimensions`: `from`, `to` counts and `added`, `deleted`, `modified` ids; `moved`), `text` |
| `components`, `occurrences`, `bodies`, `groups`, `views`, `analyses`, `appearances`, `flat_patterns` | `kind`, `uid` (not for groups, views and analyses; the body's for Flat Patterns), `name`, `fields`, `text` |
| `geometry` | with the geometry: `bodies` (those that differ: `kind`, `uid`, `name`, `volume` and `area` as `from`, `to`, `change`, `relative`, `text`), `volume`, `area` (sums), `errors` |

### Configurations: options, rows and rules > Rules

- **Actions**:
  - `{"option": "Length", "values": [...]}` allows only these values, and
    `{"option": "Color", "exclude": [...]}` not these (expressions in the
    option's unit; a text option's are texts);
  - `{"option": "Length", "min": "…", "max": "…", "step": "…"}` restricts
    a number option's range (any of the three; expressions in its unit;
    they may be given with `values` or `exclude` in one action);
  - `{"require": "<condition>", "message": "…"}` and `{"forbid":
    "<message>"}` reject the combination.
  - `{"warn": "<message>"}` allows it with a warning: `warnings` of
    `configure` and `form` (docs/configurations.md, mitcad#2691).
  - `{"in_table": "Made", "columns": {"Color": "Color"}}` requires
    the combination to be a row of a table: [Configurations and
    tables](#configurations-and-tables) (mitcad#806).

## Forms from imported cages

A control cage another program made becomes a [Form](#form-subdivision-surfaces-from-a-control-cage-form-and-form-mitcad1757)'s
cage where it maps onto one:

- **`.f3d` Form bodies** come in as the faces the file stores, their
  cages kept beside them ([Control cages of imported Form
  bodies](#control-cages-of-imported-form-bodies-mitcad1365)). A kept cage
  maps onto a Form's when it is uniform: a surface of degree 3 whose
  control points are its vertices' own (no secondary points), each of
  weight 1, and whose edges all have the same knot interval. Its vertices
  and faces get the ids 1, 2, … in order, its faces are turned to run
  counter-clockwise seen from outside, its creased edges between two
  faces are creases sharp for good and its corner vertices corners.
  `form.create` with `"primitive": {"type": "kept_cage", "body": "F4.b0"}`
  makes an editable Form of it, where it is (`center` is not used), in
  the active component (activate the body's component first); the
  imported body stays as it is: the Form's surface is the Catmull-Clark
  limit surface of the cage, the same as the stored faces on the cage's
  regular quads but not exactly near extraordinary vertices and
  T-junctions, so the import does not replace the body (hide or delete it
  once the Form is as wanted). A cage that does not map is refused in
  words (`a control point of the kept cage has a weight other than 1 (a
  rational surface), which a Form's cage does not have`, `the kept cage
  has control points beside its vertices' own, …`, `the edges of the kept
  cage have knot intervals that are not all the same, …`, `the body has
  no control cage kept with it`). The `.f3d` import report's `form_cages`
  says of each kept cage (`cage`, the file's entry; `body`) whether it
  maps (`form`) and, if not, why in words (`why`); its text, `control cage
  of <body>: opens as an editable Form` or `… does not open as a Form, the
  body stays as stored: <why>`.

## Form: subdivision surfaces from a control cage: `form` and `form.*`

| Command | Fields | Result |
|---|---|---|
| `form.create` | `primitive` (one of: `{"type": "box", "size": [x, y, z], "segments": [nx, ny, nz]}` (default 1 each), `{"type": "cylinder", "diameter", "height", "segments"` (round, default 8), `"rows"` (default 1)`}` about z with a cap at each end, `{"type": "sphere", "diameter", "segments"}` (a box cage of that many a side on the sphere, default 2), `{"type": "plane", "size": [x, y], "segments": [nx, ny]}` (facing +z: a surface body), `{"type": "face", "body", "face", "thickness"}` (a planar face's outline: one face, a surface body; with `thickness`, a slab standing on the face), `{"type": "cage", "cage"}` (a cage as the definition has it)); `center` [x, y, z] (default the origin; a face's outline stays where it is); `symmetry` (optional: `"x"`, `"y"` or `"z"`, the plane through `center` square to that axis, the primitive's segments along it made even (a cylinder's round ones a multiple of four) so that vertices lie on it; or `{"origin", "normal"}`); `operation` (default `new_body`), `participants`, `name` | `uid`, `name` (`Form1`), `vertices`, `faces` (the stored half's counts), `closed`, `error` when the Form failed |
| `form.move` | `form`, `vertices`, `edges` ([a, b]), `faces` (ids in the whole cage), `by` [x, y, z], `preview` | `moved`: the stored vertices that moved; undo step `Move in Form1` |
| `form.rotate` | `form`, `vertices`, `edges`, `faces`, `axis` [x, y, z] (its direction), `origin` (default: the selection's centre), `angle` (radians, right-handed), `preview` | `moved` |
| `form.scale` | `form`, `vertices`, `edges`, `faces`, `factor` (every axis) or `factors` [x, y, z] (not zero), `center` (default: the selection's centre), `preview` | `moved` |
| `form.set_positions` | `form`, `positions` [{`vertex`, `at` [x, y, z]}] (a drag: where each vertex goes, in the whole cage), `preview` | undo step `Drag in Form1` |
| `form.extrude` | `form`, `faces`, `distance` (along the faces' normals, each vertex along the mean of its faces'; negative: inwards), `preview` | `vertices`, `faces` (the side faces on the edges round the selection); the faces moved keep their ids |
| `form.insert_loop` | `form`, `edge` [a, b], `at` (0 to 1 from a, default 0.5), `preview` | `vertices`, `faces` (the halves of the quads it split that got new ids), `edges` (the new edges across them); the loop runs across the quads on either side of the edge, from each to the one beyond its opposite edge, until it closes, meets the cage's boundary or a face that is not a quad (which takes the new vertex) |
| `form.delete_loop` | `form`, `edge` [a, b], `preview` | `removed_vertices`, `removed_faces`: the edge loop through the edge (on along the edge across at each vertex of four quads) goes, the faces either side of it become one and its vertices between two edges go |
| `form.delete_faces` | `form`, `faces`, `preview` | `removed_faces`, `removed_vertices` (those no face uses any more); the cage opens there |
| `form.fill_hole` (mitcad#1941) | `form`, `edge` [a, b] (an edge of the opening: `boundary` in `form_cage`), `quads` (default false), `preview` | `faces`, `vertices` (the new ones), `closed` (whether the whole cage is closed now); undo step `Fill Hole in Form1`. The opening the edge lies on (the loop of boundary edges through it) is filled with one face, or with `quads` and an even number `n` of edges round it with a grid of `a` x `b` quads (`a + b = n / 2`, `a` = `n / 4` rounded down; the corners where the opening turns most; the inner vertices on the Coons patch of its sides), as edge loops across one face would leave; an odd number of edges takes one face. The new faces run as the faces round the opening do. On a symmetric cage the mirrored opening is filled too; an opening across the symmetry plane (a face beside the plane taken out) is refused (`the opening crosses the symmetry plane: take the symmetry away to fill it`), as is an edge with a face on both sides (`a picked edge is not on an opening of the cage: ...`) and an opening that meets another at a vertex |
| `form.bridge` (mitcad#1941) | `form`, `edges` ([a, b]: boundary edges of both sides), `loops` (default false: each edge stands for the whole opening it lies on, one edge a side is enough), `segments` (rows of quads across, 1 to 100, default 1), `preview` | `faces`, `vertices` (the new ones), `closed`; undo step `Bridge in Form1`. The picked edges make two runs along the boundary (two openings, or two runs of open edges, of as many edges each), joined with a strip of quads: the second side runs the other way along the strip, so that its faces run as the faces beside both sides; two openings are turned to where the joins are shortest; the rows between are straight between the joined vertices. On a symmetric cage the mirror image is bridged too, unless the bridge joins a side with its own mirror image. Refused in words: an edge not on an opening, more or fewer than two runs (`a bridge joins two openings or two runs of open edges: the picked edges make 3 apart`), sides of different lengths or an opening with a run |
| `form.crease` | `form`, `edges`, `vertices` (made corners), `sharpness` (left out or null: sharp for good; a number: that many steps; 0: smooth again, and the vertices no longer corners), `preview` | undo step `Crease in Form1` |
| `form.symmetry` | `form`, `plane` (null: none, the mirrored half becomes the cage's own; `"x"`, `"y"`, `"z"` through `center`, default the middle of the cage's box; or `{"origin", "normal"}`: the half on the side the normal points to is kept, the other becomes its mirror image), `center`, `preview` | refused when a face crosses the plane (`a face of the cage crosses the symmetry plane: insert an edge loop on the plane first`) |
| `form.set_cage` | `form`, `cage` (as the definition has it), `preview` | the cage replaced whole (an editor's own edit, an import), undo step `Edit Cage in Form1` |
