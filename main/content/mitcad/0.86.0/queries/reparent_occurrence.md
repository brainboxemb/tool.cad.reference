{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "reparent_occurrence",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/reparent_occurrence.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/reparent_occurrence.json)

Moving an occurrence to another parent

## Native reference text

## Moving an occurrence to another parent

`reparent_occurrence` (mitcad#219, `document/reparent.rs`) moves one
occurrence, with its component and everything placed in it, under another
parent: the root or a placed component. It is a hierarchy move, not a copy:
the occurrence keeps its uid, number, name, light bulb and grounding, its
component keeps its uid, features, bodies, parameters and history. Only its
parent changes, and its own placement, to
`inverse(new_parent_world) * old_parent_world * placement` so that it stays
where it is in the design at the timeline marker (through the parents the
old and the new way do not share; translated and rotated parents alike).

```json
{"cmd":"reparent_occurrence","occurrence":"O1/O2","parent":""}
```

`occurrence` is the occurrence's path from the root and `parent` the path
of the new parent's occurrence (empty: the root), by uids (`O1/O4`) or
names (`Assembly:1/Part:1`). The result has `occurrence`, `component`,
`path` (the new uid path), `path_name`, `parent` (the component),
`updated` (the references that followed it) and `features` (the features
that place it and went with it, below). One undo step, `Move Part:1 to
Root`; undo and redo restore or reapply the hierarchy, the placement, the
references and the carried features together.

**Several occurrences together** (mitcad#1847): `with` lists more
occurrences of the same parent (paths from the root) that go into the new
parent in the same step, as Move to Component does for the selected rows
or a rigid group's members:

```json
{"cmd":"reparent_occurrence","occurrence":"O2","with":["O3","O1"],"parent":"O4"}
```

Each keeps its place in the design as one would. A feature that places
only moved occurrences (a rigid group of them, a joint between two of
them) goes into the new parent whole, its paths as they were; one that
also places occurrences that stay is carried or split as below. The
result adds `moved` (each occurrence's `occurrence`, `component`, `path`
and `path_name`, the first one first; the other fields are the first
one's), the undo step is `Move Bearing:1, Tube:1 to Holder`, and
occurrences of different parents are refused (`Bearing:1 and Plate:1 are
in different components; …`).

Occurrence paths that lead through the moved occurrence follow it in the
same step: sketch planes and projections linked to other components,
combine, sweep, split and extrude body links, construction plane, axis
and point links (`links` and `datum_links`), cut scopes, joints and assembly constraints (their paths are relative to
their component), section analyses, Isolate, the model's annotations, and
the drawings (mitcad#743): their views' occurrence subjects, chosen
bodies' occurrences and the picks of their dimensions, notes, symbols and
balloons. A root drawing's paths go the new way; a component's drawing
keeps paths from its component, which follow while the old and the new
parent both lie inside that component, and the move is refused, naming
the drawing, when the occurrence would leave it. The changed drawings are
listed in `updated`. Print plate items of occurrences and comment targets
whose paths lead through it follow too (mitcad#1318; `updated` lists
`Print plates` and `Comments`), and so do the occurrences of point
clouds placed in it or below it (mitcad#2265; `updated` names each
cloud) and of decals on faces of bodies placed through it (mitcad#2527;
`updated` names each decal). Everything is validated
before anything changes, in one place (`Document::plan_reparent`, which
design policies extend), and refused with the blocker named.

**The features that place it go with it** (mitcad#301): its joints and
as-built joints (it is the first occurrence of a side's path), the rows of
assembly constraint sets with it, rigid groups with it, and its Moves
(`move_occurrence`) and Capture Positions, wherever they are in the
timeline (also after the marker and suppressed). Each becomes a feature of
the new parent and keeps its place in the timeline; its occurrence paths
are rewritten relative to the new parent. The new parent is the one
component where such a feature can still place the occurrence: a joint,
constraint or rigid group moves only occurrences placed directly in its
component, and a Move or Capture Position places only those, so the
lowest component that holds everything the feature refers to after the
move must be the new parent itself. Typical: `Joint1` of `Box` joins
`Part:1` to `Box`'s own block; moving `Part:1` from `Box:1` to the root
makes `Joint1` a root joint from `Part:1` to `Box:1` (its side `b` was the
empty path, now `O1`). Moving `Part:1` into a component that holds the
geometry it is joined to (a joint to `Sub:1`'s block, `Part:1` into
`Box:1/Sub:1`) makes it a joint of `Sub` to `Sub`'s own block.

- A Move turns into the new parent's coordinates: a free move (`free`
  matrix) by `relative * move * inverse(relative)`, where `relative`
  takes the old parent's coordinates into the new parent's; a move along
  the axes (`translate_xyz`) stays as it is when the axes agree.
- A Capture Position's placement becomes `relative * captured`.
- A rigid group of the old parent holds the moved occurrence, in the new
  parent (an ancestor of the old one), to the occurrence that places the
  old parent there (`Box:1`), which stands for the members that stay.
- A feature that also places other occurrences is split: the occurrence's
  rows of a constraint set (with their parameters), its position of a
  Capture Position, its place in a rigid group of three or more, or (for
  a free move) its place in a Move go into a new feature of the new
  parent right after it (`Constraint2`, `Position2`, `RigidGroup2`,
  `Move2`, in the same timeline group), the rest stays.

The query's plan and the command list them in `features`: `name`, `from`
and `from_name` (its component), `to` and `to_name` (the new parent) and
`split` (the new feature's name, null when the feature goes whole):

```json
{"name":"Joint1","from":"C1","from_name":"Box","to":"C0","to_name":"Root","split":null}
```

The refusals:

- the root and an occurrence made by Pattern at Points;
- a placing feature that could not keep its meaning in the new parent
  (`Joint1: it joins Part:1 to Box:1, which is not in Lid; it places only
  occurrences placed directly in its component, so it could not place
  Part:1 there`; in `Root`, which holds both, it would move `Lid:1`
  instead). The reason ends with what to do (mitcad#1847): `Move Shaft:1
  into Holder as well, or delete it and join Bearing:1 again inside
  Holder` when the other side is an occurrence that could go along (with
  `with`), else `Delete it and join Part:1 again inside Lid`; placing an
  occurrence inside a component by a joint of its parent is mitcad#1793's.
  A rigid group whose other members stay where the new parent cannot hold
  them says `… which would not be in Holder. Move the whole group
  together`; a Move along the old parent's axes when they are turned in
  the new parent (`Move1: it moves Part:1 along the x, y and z axes of
  Assembly, which are turned in Root; …`) or by geometry of the old
  parent (an axis or points, which a feature of another component cannot
  use); a Move by values that also moves other occurrences (its
  parameters belong to it, so it cannot be split);
- what a carried feature depends on moving later in the timeline in a way
  the moved occurrence would no longer follow: an occurrence below the
  new parent on the way to geometry it is joined to, or a member of its
  rigid group, placed by a later feature (`Joint1: Pin:1 is placed by
  Move1 later in the timeline, which Part:1 in Root would no longer
  follow`); a parent on the way between the old and the new parent placed
  by a later Move, Capture Position or Pattern at Points (later joints of
  the new parent are solved together with the carried ones); for a Move or
  Capture Position, a parent on the way placed by any later feature (it
  works in the parent's coordinates at its point of the timeline);
- an occurrence whose solved placement differs from its own without a
  timeline feature that places it (`Part:1 is placed by the joints`);
- a source parent placed more than once (the occurrence is in each of
  them, `Assembly is placed 2 times and Part:1 is in each of them; …`) and
  a destination placed more than once (it would appear in each): a single
  occurrence move never edits other instances of a shared component;
  other occurrences of the moved component itself stay as they are;
- linked (read-only) source parents and destinations;
- the current parent (`Part:1 is already in Assembly`), the occurrence's
  own component and anything placed in it (a cycle);
- a joint or constraint whose moved occurrence would change, or whose
  component the occurrence would leave (`Joint1: Part:1 would no longer be
  in Asm:1, the occurrence it moves`);
- Pattern at Points features and instances that refer to it;
- references across the occurrence (one side through it, the other not)
  while an occurrence on the way from the old parent or to the new one is
  placed by a timeline feature (anywhere in the timeline): the relative
  placement could differ where the reference is evaluated
  (`Sketch2: Assembly:1 is placed by Move1 in the timeline, …`).

A component made by a feature (a new-component operation, Component from
Bodies) can move: the feature keeps making its bodies, in that component's
coordinates. The command recomputes the new state before taking it and
refuses it (`the move would make features fail: …`) when a feature that
built before fails after the move, and when any occurrence would be
somewhere else in the design at the marker (`the move would change where
Box:1 is in the design: Joint1 would place the occurrences differently in
Root`; e.g. a joint whose side `a` was the old parent's own geometry,
which cannot move there, while in the new parent `a` is the old parent's
occurrence, which moves first unless grounded). Carried features are also
checked where they stand in the timeline, after the marker too. A refused
command changes nothing.

The query takes `occurrence` and optionally `parent` and `with` (as the
command's):

```json
{"query":"reparent_occurrence","occurrence":"O1/O2","parent":""}
```

It answers `occurrence`, `name`, `path`, `path_name` (`Root/Assembly:1/
Part:1`), `component`, `component_name`, `parent`, `parent_path`,
`grounded` (of the first occurrence), `occurrences` (every occurrence that
moves: `occurrence`, `name`, `path`, `path_name`), `rigid_group` (the
other members of the rigid groups that hold them, and of the groups that
hold those, in the same form: what Move to Component offers to move with
them, mitcad#1847), `contents` (`occurrences`: the paths placed in it
below it, each from its moved occurrence when several move, `components`,
`bodies`, `features`), `problems` (why the occurrence cannot move at all)
and `destinations`: every placement of the root and of each component, as
Move to Component lists them, with `current` (the current parent),
`eligible`, `reason` and `reasons` (each blocker on its own; `reason`
joins them with `; `):

```json
{"component":"C3","name":"Bracket","occurrence":"O4","path":"Root/Bracket:1",
 "parent_occurrence":"","current":false,"eligible":true,"reason":""}
```

With `parent`, `plan` is `eligible`, `problems` (the blockers), and for an
eligible move `parent`, `parent_path`, `from`, `from_path`, `path` (the new
uid path), `moved` (every moved occurrence's new path), `transform` (the
first one's new placement's rows), `updates` and `features` (the carried
features). The query does not recompute: a move
the plan allows can still be refused by the command's recompute (above).
Tests: `core/model-tests/assembly/src/reparent_tests.rs`, `cli.reparent_occurrence` and
`cli.reparent_occurrence_reopened` (real geometry, undo/redo, save/reopen,
a joint that goes to the root with its occurrence), `app.unit` (the
picker), `tools/ui-move-test.sh`, `tools/ui-move-occurrence-group-test.sh` (two selected
occurrences of a rigid group joined to a shaft, mitcad#1847), `tools/ui-browser-reparent-test.sh`
(the Browser's drag onto a parent's row, mitcad#3194, which asks the query
and runs the command as Move to Component does).


### Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `create_component` | `name` (optional), `transform` (optional), `activate` (default true), `policy` (optional: a preset name or settings, [Design policy](commands-2.md#design-policy)) | `component`, `occurrence`, `name`; `placed_in`, `instead_of`, `placement_warning` when it went beside an active component that takes no components ([Design policy](commands-2.md#design-policy)) |
| `components_from_bodies` | `bodies` | `components`: `feature`, `component`, `name` |
| `activate_component` | `component` (uid or name; `C0` the root), `opening` (default false: one undo step; true: as the document opens, mitcad#426, with no undo step and no new revision, so the document stays as modified as it was and nothing is recomputed; the application activates again the component a design read from a file stores as active, mitcad#1678, which checks it can still be active, and the root of an import) | `component`; with `opening` also `previous`, the component that was active |
| `rename_component` | `component`, `name` (unique); or `formula` instead of `name`: a text formula the name follows ([Names by formulas](#names-by-formulas-mitcad3861)) | `renamed_body`: `uid`, `name` of the body renamed with it, or null (always null with `formula`); with `formula` also `name` |
| `ground_occurrence` | `occurrence`, `grounded` (default true) | |
| `set_occurrence_flexible` | `occurrence`, `flexible` (default true) | `flexible`; its component's joints move in its parent for it alone, and its free parts are placed there by the parent's joints alone ([Flexible subassemblies](#flexible-subassemblies-mitcad1793)) |
| `set_occurrence_visible` | `occurrence`, `visible`, or `expression` (a condition; [Bindings](commands-2.md#bindings-values-from-expressions)) | |
| `set_occurrence_transform` | `occurrence`, `transform`, `capture` (default false) | `feature`: the capture, or null |
| `copy_occurrence` | `occurrence`, `transform` (optional) | `occurrence`, `name` |
| `paste_new` | `occurrence`, `transform` (optional) | `component`, `occurrence`, `name` |
| `delete_occurrence` | `occurrence` | `deleted`: features; `notices` for the cut-scope exclusions it dropped. What a joint that goes with it placed stays where it is (mitcad#1811), a move of it on the timeline taken into account |
| `insert_component` | `path` or `library` ([Component libraries](commands-2.md#library-parts)), `link` (default true), `transform`, `name`, `base` (directory of relative paths), `mount` (placed by a mount frame instead of `transform`, [Mount frames](commands-2.md#mount-frames)), `parameters` (linked with options, [Options of inserted components](commands-2.md#options-of-inserted-components)), `config` (with `path`, linked: a row of the design's configuration table, alone or with `parameters`; an unknown row is refused with the rows; not with `library`, whose row is `library.config`), `copy_into_project` (default false: a linked file outside the project copied into it first, [Linked designs from outside the project](commands-2.md#linked-designs-from-outside-the-project-mitcad1719)) | `component`, `occurrence`, `name`, `bodies` (the new component's), `frames` (its mount frames: `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `feature` (the joint origin), `occurrence`), `joint` and `joint_name` (a mount placement's, else null), `mount` (what the placement did, as `mount_preview` answers); with `parameters` also `moves` and `refused`; with `copy_into_project` also `copied` |
| `update_links` | `base` (optional) | `messages` |
| `reparent_occurrence` | `occurrence` (path from the root), `parent` (path; empty: the root), `with` (more paths of the same parent that go along, mitcad#1847) | see [Moving an occurrence to another parent](commands-2.md#moving-an-occurrence-to-another-parent) |

## Selection sets

- **A moved item takes its members along** (mitcad#2219), in the undo
  step that moves it: the features (and the bodies they made) that
  `move_to_component` (into new components or a `destination`) or
  `move_history_into_component` puts into another component are placed by
  the occurrence path that leads there now, and so are the bodies a
  `transfer_bodies` moves (seen at its source's path: at its
  destination's); an occurrence reparented (`reparent_occurrence`) takes
  the paths through it along (the occurrence's own member and what it
  places); Save Component as Design with Replace renames the members'
  references as it renames the comments'. A member that becomes one the
  set has already is kept once. Undo puts them back with the move. Deleting
  or rolling back a body transfer later does not take its bodies' members
  back to the source.

## Interference checks kept in the document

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
until it is edited or the body comes back (an undo). A body's occurrence
that is gone (deleted, or placing another component since) is said the
same way, after the gone bodies: "the occurrence of one of its bodies is
not in the design at the timeline marker: edit the check to choose its
bodies again", "the occurrences of 2 of its bodies …". Moving an
occurrence into another component (`reparent_occurrence`) takes the paths
through it along.

## Sketch profiles of other components through copies, moves, saves and replacements

Follows *Sketch profiles of another component*. A profile reference's
`link` (the occurrence a region of another component's sketch was picked
at, and the one the feature's component is seen at) is kept, or rewritten
as the other occurrence links are, by every edit that moves occurrences,
features or components, in every feature that takes profiles (Extrude,
Revolve, Sweep, Patch, Emboss, Helix, Cell Grid, Sheet Face with its panel
slots, Sheet Cut, Perforate's outline, a Flex item's profile and a Loft's
profile sections). The body stays where the design shows the regions:

- **An occurrence moved into another component**
  (`reparent_occurrence`, where it stays in the design): the links
  through it take its new path, on either side. Before, a Patch, an
  Emboss, a Helix, a Cell Grid, a Loft or a sheet feature with such a
  link refused the move, and an Extrude's link was left at the old path.

## Folders of a component's occurrences

- **Reparenting** an occurrence (`reparent_occurrence`, Move to
  Component) leaves its folder: it comes into its new parent in none.

## Linked parts of a design

A linked insert takes the whole design (as before), or only chosen
parts of it: occurrences of the design, each by its path from the
design's root (the form `reparent_occurrence` uses: `O1/O4`, or names:
`Arm:1/Pin:2`), and bodies of the design's root by their uids.
