{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "dependents",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/dependents.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/dependents.json)

Queries

## Upstream example (not replay-verified)

```json
{
  "query": "dependents",
  "uid": "F2"
}
```

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `dependents` | `uid` | `dependents`: `uid`, `name` of the features that refer to it, directly or through others, in timeline order (what `delete_feature` with `dependents` deletes too); a cut-scope exclusion is no reference, so a cut that only excludes the feature's component or body is not listed; `cam` (left out when there is none): the CAM's nests, setups and operations that pick the feature or one of those, `{"cam_nest"\|"cam_setup"\|"cam_operation": id, name}`, an operation also with `setup` and `setup_name`: they stay when the features are deleted, without what they picked |

### Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `add_feature` | `def`, `name` (optional), `component` (optional: a component's uid or name; the active component when left out), `after` or `index` (optional: where in the timeline, see [Adding a feature mid-timeline](#adding-a-feature-mid-timeline)); `fit_faces` and `shared` (a thread, at the marker: its faces fitted to it in the same undo step, [Fitting the face to the thread](holes-machine-elements.md#fitting-the-face-to-the-thread)); `uid` (optional: the feature's uid instead of the next one, refused when a feature has it; counting goes on after the larger of the two, [Scripts from the timeline](#scripts-from-the-timeline)); `pieces` (optional, with `uid`: what the feature remembers of the pieces of its splits, as the design file's `split_pieces`); `display_size` (optional, mm: a `construction_plane`'s (one side or `[width, height]`) or `construction_axis`'s drawn size, greater than 0 and at most 1 000 000; left out or null: none), `display_offset` (optional, `[x, y]` mm: how far a `construction_plane`'s drawing is moved) and `screen_size` (optional, true: Keep Screen Size; refused on another feature type before anything is added, [A construction plane's or axis's display size with its feature](construction-measure.md#display-size-and-keep-screen-size)) | `uid`, `name`, `parameters` (created); with `fit_faces` `fitted` and `fit_left`; for New Bodies and New Components `areas` ([what each area made](solid-features.md#new-bodies-and-new-components)); for a new-component operation placed beside a component that takes no components `placed_in`, `instead_of`, `placement_warning` ([Design policy](#design-policy)); one undo step, the display size in it |
| `edit_feature` | `uid`, `def` (same type); `display_size`, `display_offset` (optional, as for `add_feature`: null clears it, left out keeps it; refused before the feature changes) and `screen_size` (optional: left out keeps it); `name` (optional: the feature's name from now on, set in the same undo step; an empty one is refused before the feature changes) | `parameters` (created); `user_parameters` and `notes` when a value that uses its slot's own parameter kept that parameter as a user parameter ([Values](#values)); `areas` as for `add_feature`; when the edit makes a new component placed beside a component that takes no components `placed_in`, `instead_of`, `placement_warning` ([Design policy](#design-policy)); one undo step, the edit's label (`Resize Plane1` when only the display size changes) |
| `delete_feature` | `uid`, `dependents` (default false) | `deleted`: uids in timeline order; `notices` for the cut-scope exclusions it dropped ([Assembly scope for Extrude Cut](solid-features.md#assembly-scope-for-extrude-cut)). What a joint that goes as a dependent placed stays where it is, with what is joined to it |
| `suppress_feature` | `uid`, `suppressed` (default true), or `expression` (a condition: suppressed while it holds, `Holes == 'No'`; [Bindings](#bindings-values-from-expressions)); `dependents` (default false: with `suppressed: true`, the active features that use it too, [Suppressing with the dependents](#suppressing-with-the-dependents)) | with `dependents` `suppressed`: the uids whose suppression changed, in timeline order; undo step `Suppress Extrude2`, `Unsuppress Extrude2`, with an expression `Suppress Extrude2 When` (an empty one: `Clear Suppress When of Extrude2`) |
| `reorder_feature` | `uid`, `index` (new timeline index); `entries` (optional: of the timeline's entries at its new place, how many go before it; all when left out, [When components were made and copied](assemblies.md#when-components-were-made-and-copied)) | |
| `rename_feature` | `uid`, `name` | |
| `rename_body` | `uid` (body), `name`; or `formula` instead of `name`: a text formula the name follows ([Names by formulas](#names-by-formulas)) | with `formula`: `name`, the name it gives |
| `set_marker` | `position`: the number of features before the marker; `temporary` (default false); `hold_results` (default false, [Rolled-back results held](sketch-geometry.md#rolled-back-results-held)); `hold_placements` (default false: the results held as with `hold_results`, and the occurrences shown where they were, [Where a sketch edit shows the components](sketch-geometry.md#where-a-sketch-edit-shows-the-components)); `entries` (optional: of the timeline's entries at `position`, how many are before the marker, [When components were made and copied](assemblies.md#when-components-were-made-and-copied)) | |
| `add_parameter` | `name`, `value` (number in mm, or an expression) or `expression`, `unit` (optional), `comment`, `min`, `max`, `step`, `strict` ([Parameter limits](parameters.md#parameter-limits)), `group` (a path nested with `/`, made when it does not exist; [Parameter groups](parameters.md#parameter-groups)), and the form fields of `set_parameter` but `reset` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)), one undo step | |
| `set_parameter` | `name`, and any of: `value` (number in mm or rad, written in the parameter's unit, or an expression; `true`/`false` for a boolean) or `expression`, `unit`, `comment`, `favorite`, `min`, `max`, `step`, `strict` ([Parameter limits](parameters.md#parameter-limits)), `group` (a user parameter's; `""` takes it out of its group, [Parameter groups](parameters.md#parameter-groups)), `type`, `published`, `label`, `help`, `widget`, `value_labels`, `value_pictures`, `visible_when`, `formula`, `reset` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)); one undo step | `changed`: parameters whose values changed, the text parameters whose texts changed among them, whether `value` or `expression` was given |
| `rename_parameter` | `name`, `new_name` | |
| `remove_parameter_name` | `name`: a dimension's or a feature's parameter (or a driven dimension's reference) | `name`: its automatic name now (the next free `d<n>`), `rewritten`: the parameters whose expressions were rewritten ([Values](#values)) |
| `delete_parameter` | `name`; refused while something uses it, naming each (the `used_by` of `parameters`): a feature, another parameter, a binding, a dimension of a drawing sketch (`parameter Reach is used by a sketch dimension of the drawing Drawing1`), a drawing's dimensional constraint (`… by a dimensional constraint of the drawing Drawing1`), … | |
| `add_parameter_group` | `group`: a path nested with `/` (`Cabinet/Doors`); the parent groups it lacks are made too ([Parameter groups](parameters.md#parameter-groups)) | `group`: its path |
| `rename_parameter_group` | `group`, `new_group` (the whole new path) | `group`: the new path |
| `delete_parameter_group` | `group`: its parameters move to its parent group, its subgroups up a level | `moved`: the parameters that were in it |
| `set_parameter_group` | `names` (user parameters), `group` (`""`: out of their groups) | `group` |
| `set_parameter_group_properties` | `group`, any of `label`, `help`, `icon`, `collapsed`, `visible_when`, `published`, `order` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)) | `group` |
| `order_parameter_group` | `group` (`""`: the top), `parameters` and/or `subgroups` in form order | `group` |
| `set_units` | `length`: the document's length unit (`mm`, `cm`, `m`, `in`, `ft`, …); optional, each in the same undo step: `sketch_length_decimals` (an object of length units by their symbols and their decimal places for sketch lengths, 0 to 12 each, [Sketch length decimal places](sketch-geometry.md#sketch-length-decimal-places)), `sketch_length_trim` (bool: decimal sketch lengths drop their trailing zeros), `sketch_angle_decimals` (0 to 12: sketch angles' places in degrees), `sketch_angle_trim` (bool) ([New-design sketch display](sketch-geometry.md#sketch-length-decimal-places)) | `changed`; one undo step for all of it: `Change Units to in` when the unit changes, else `Sketch Length Decimal Places` when only lengths' places change, `Sketch Angle Decimal Places` when only the angles' settings change, `Sketch Decimal Places` otherwise; none when nothing differs. Places beyond 12 are refused (`sketch lengths are shown with 0 to 12 decimal places, not 13`, `sketch angles are shown with 0 to 12 decimal places, not 13`), and a key that is no length unit (`“deg” is not a length unit`): nothing changes then, not the unit either |
| `group_features` | `features` (uids of a run of features next to each other in the timeline, in any order, none in a group yet), `name` (default the next free `Group<n>`) | `name` |
| `ungroup` | `name` | the features stay |
| `rename_group` | `name`, `new_name` | |
| `recompute` | `all` (default false): every feature evaluated again from the start, without cached or stored results ([Recompute All](#recompute-all)) | `notices`: one information for each drawing of an older design file whose views were pinned to the bodies shown (*Drawings in the design*), when there are any; with `all`, `changed` |
| `sketch.*` | see [Sketch commands](sketch-geometry.md#sketch-commands) | |

- `delete_feature` refuses while other features refer to the feature
  (`Extrude1 is used by Fillet1; …`); with `"dependents": true` they go
  too (the `dependents` query lists them). A cut whose `cut_scope` only
  excludes the feature's component or body does not refer to it:
  the delete goes ahead, the cut stays, and an exclusion of
  a body the feature made is dropped with an `info` notice.
  A joint that goes as a dependent (one on a face, an edge, a frame or a
  joint origin of what goes) leaves what it placed where it is,
  as `build_remove` and `delete_occurrence` do:
  its sides keep their pose, a move of them on the
  timeline taken into account (`Document::held_placements`), and so does
  every component that other joints, rigid groups, constraints and motion
  links join to them ([What stays when a joint
  goes](assemblies.md#occurrences-and-placements-in-commands)); only the
  joints to what goes are removed, and undo brings back the features,
  the joints and the occurrences' own placements. A free part of a
  flexible occurrence such a joint placed stays as that occurrence's own
  placement of it ([Flexible
  subassemblies](assemblies.md#flexible-subassemblies)). A joint deleted by
  itself (its own `uid`) lets what it placed go back where it was
  placed.
  The parameters the deleted features owned go with them, also when they
  use each other's in expressions, whichever way; one that something left
  uses (a feature, another parameter's expression) becomes a user
  parameter with its expression and value. The same holds for features
  that `delete_occurrence`, `build_remove` or several commands joined by
  `merge_undo` delete ([Merging steps](documents.md#undo-revisions-and-the-saved-state)).
  Tests: `core/model-tests/assembly/src/deleted_together_params_6722_tests.rs`.

#### Commands > Timeline and parameters > Suppressing with the dependents

A suppressed feature leaves the features that use it active, and they
fail: a cut whose body no longer exists at that point of the timeline.
`{"cmd": "suppress_feature", "uid": "F2", "dependents": true}` suppresses
the feature and every active feature the `dependents` query lists for it
(those that refer to it, directly or through others), in one undo step,
`Suppress Extrude1 and the features that use it` (`Suppress Extrude1` when
none was active). Its result `suppressed` lists the features whose
suppression changed, in timeline order; an empty list changed nothing and
adds no undo step.

- A dependent whose suppression follows a condition (`expression`) is
  left to its condition; the feature's own condition is removed, as
  `suppress_feature` without `dependents` removes it.

- `dependents` is refused with `suppressed: false` and with `expression`:
  nothing records which features a suppression with the dependents took,
  so they are brought back one by one, or by Undo.

- Without `dependents` (or with `false`) only the feature changes, and
  the result is empty.

## What deleting several features takes

- `delete`: those that can go, and `dependents`: the features not listed in
  `uids` that go with them, each once. What only a kept feature would take
  along is not among them.

- `cam`: the nests, setups and operations that pick what goes, as the
  `dependents` query lists them; left out when there is none.

### 3D sketch commands > Editing 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.remove` | `items` (`p3`, `c4`, `t5`, `k5`), `dependents` (default false) | relations and dimensions, then curves (with their own relations; their points stay where another curve or relation uses them), then points; a point that a curve or relation not listed uses is refused naming them, unless `dependents`; a relation that only lists a point in a plane (`on_sketch_plane`, `on_plane`, a plane-bound shape's) is no use of it: the point leaves its list and the others stay. A text goes by its id (its frame stays); a pattern's `k<n>` removes the pattern and leaves its copies, unbound; deleting a pattern's original deletes its copies ([Mirrors and patterns](#mirrors-and-patterns-in-a-3d-sketch)); deleting a curve a later feature's path lists is refused (`Pipe1 would no longer work: ...`); `Delete` |
| `sketch3d.drag` | `points` [{`point`, `to` [x, y, z]}], `tangents` [{`curve` (an open fit-point spline), `end` (`start` or `end`), `to` [x, y, z]: the wanted end tangent C'(t), the spline's parameter running from 0 to 1}] (a tangent handle's drag, at an end that is free or held by a tangency; a natural end is refused), at least one of the two; `preview` (default false; the command's own field, also inside a script step) | pulls the points and the end tangents toward the targets as far as the relations allow (soft goals: no relation is stored; a tangent reached is kept with the spline as its `tangents`), one undo step `Drag in 3DSketch1`; `preview`: only `points` (every point where it would go), `curves` (each curve's `geometry` as the query gives it, where the drag would take it) and `status`, nothing changes and no step is left |
| `sketch3d.fillet` | `sketch`; `a`, `b` (two lines that share an end: their corner) and/or `points` (corners: points where exactly two ordinary lines end; construction lines are rounded by naming them); `radius` (value: a number, a parameter's name or an expression) | one undo step `Fillet in 3DSketch1` for all the corners; `made` the arcs, `fillets` [{`corner`, `lines` [first, second], `arc`, `center`, `tangent_points` [on the first line, on the second], `corner_lines` (the two construction lines to the corner), `full_lines` (construction lines that took the lines' segment relations)}], `dimension` (the radius dimension), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |
| `sketch3d.trim` | `sketch`; `curve` and `at` ([x, y, z], a place on or near the piece), or `pieces` [{`curve`, `at`}]; `preview` | removes each piece up to the nearest cuts on either side, one undo step `Trim in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |
| `sketch3d.extend` | `sketch`, `curve`, `at` (nearest to the end); `to` (`{"construction": "F3"}`, `{"face": {"body", "face"}}`, `{"sketch": "F4"}` or `{"frame": "z"}`; the next curve when left out); `preview` | `Extend in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |
| `sketch3d.break` | `sketch`, `curve`, `at` ([x, y, z] or a point `p3`); `mode` (`crossings`, the default, or `point`); `preview` | splits it and keeps every piece, `Break in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |
| `sketch3d.offset` | `sketch`, `curves`, `distance` (value); `toward` ([x, y, z]), `corners` (`sharp`, the default, or `round`); `preview` | a copy of a chain in its plane, `Offset in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |

#### 3D sketch commands > Editing 3D sketches > Editing in the application

Editing in the application (app/COMMANDS.md "3D sketch editing") sends
these commands as an API client would: a relation or a dimension added
from the selection (`sketch3d.add_constraint`, `sketch3d.add_dimension`
without `value`: at what it measures; several alignments merged into one
step), `sketch3d.set_dimension` and `sketch3d.set_driven` from the list,
`sketch3d.remove` of a relation, a dimension or the selection
(`dependents` once the user takes them), `sketch3d.fix`,
`sketch3d.detach`, `sketch3d.attach` and `sketch3d.replace_reference` with
a source picked in the view, and `sketch3d.drag` with `preview` while a
point, a curve (its points by one offset) or a tangent handle is dragged,
without it on release. Tests: `core/model-tests/api/src/sketch3d_tests.rs`
(`tangent_handles_curves_and_dimensions_are_edited`),
`core/model/src/spatial_sketch_tests.rs` (`a_dragged_tangent_handle_stays`)
and CLI `sketch3d_edit` (W2, W3 and W17 through the commands).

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

#### Components and occurrences > Component commands and queries > Occurrences and placements in commands

- **What stays when a joint goes.** A joint, a rigid group or a constraint
  set that goes with something else places nothing any more: with a component
  it is on (`delete_occurrence`, `build_remove`), with a feature its geometry
  is of (`delete_feature` with `dependents`), with either in `delete_set`,
  with a mount (`build_mount_remove`), or with a member that an edit of a
  spacing set or a timber frame takes away (`build_edit`). What it placed
  stays where it is; the members that such an edit keeps go where it lays
  them out.

### Flexible subassemblies > Free parts of a flexible occurrence

- **When the parent's joints go.** When the joints of the parent that
  place a free part go with what they are joined to (`delete_occurrence`,
  `delete_feature` with `dependents`, `build_remove`), the part stays
  where they left it, kept the same way (`Document::held_free_parts`), as
  an occurrence of the parent keeps its pose then; undo brings the joints
  back and drops it. A joint deleted by itself lets the part go back, as
  it does for an occurrence of the parent: where a drag left it, else
  where its component places it.

## Deleting Build operations

- `features`: with those that use them, as `delete_feature` with
  `dependents` takes them: what a joint that goes along placed stays where it
  is, with what is joined to it, and a joint of the list itself lets its parts
  go back. The
  derived part of a Build part stands for the part, those of all members of a
  frame along sketch lines for the frame.
