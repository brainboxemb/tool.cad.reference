{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "cam_setups",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/cam_setups.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/cam_setups.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_setups` | | `setups`: each setup's fields (`visible` always) with `operations` (each with its `state`, `tool_name`: the name of its tool in the setup's machine, left out where the machine has no such tool, `warning`: its drill is larger than its holes, in words), `work` (`{origin, x, y, z}` in model coordinates, `stock_min`, `stock_max`, `model_min`, `model_max`, `bodies_top`, `safe_z` in work coordinates; or `{error}`), `effective_dialect`, the toolpath patterns' values as they come to now and their `copies`, or `error`, and `warning` ([Toolpath patterns](#toolpath-patterns)), and, when the setup cannot be computed, its own `error`; `machines`: `[{id, name, controller, tools}]` |

### CAM: setups, operations and machines > Values, ids and messages

- **Program units:** the program is written in millimetres or inches by
  the setup's `post.units` (`millimetres`, `inches`). The choice is
  recorded: `post.units` is stored in the file and reported by
  `cam_setups` (and `cam_operations`' setup) only when it was given to
  `cam_setup_add` or `cam_setup_edit`; a design file that has it reads it
  as chosen. A setup without it posts in millimetres. `cam_setup_edit`
  without `post` keeps the choice; a `post` given again replaces all the
  post settings, so one without `units` leaves none chosen. The
  application's New Setup copies the last setup's units only when they
  were chosen, else it starts from the design's length unit
  (app/COMMANDS.md, "New Setup like the last setup's chosen Program
  Units").

  ```json
  {"cmd": "cam_setup_add", "setup": {"machine": "mill"}}
  {"query": "cam_setups"}
  → {"setups": [{"id": 1, "post": {"arcs": true, "arc_tolerance": 0.01, …}, …}], …}
  {"cmd": "cam_setup_edit", "setup": 1, "changes": {"post": {"units": "millimetres"}}}
  {"query": "cam_setups"}
  → {"setups": [{"id": 1, "post": {"units": "millimetres", "arcs": true, …}, …}], …}
  ```

  Code: `SetupPost` in `core/model/src/cam/setup_post.rs`
  (`CamSetup::post`, `CamSetupInput::post`). Test:
  `core/model-tests/cam/src/program_units_5152_tests.rs`.

### CAM: setups, operations and machines > Work coordinates

- `cam_setups`' and `cam_setup_work`'s `work` gives `model_min` /
  `model_max` (work coordinates) where there are bodies. The Setup
  panel's Work Zero *Box point* shows both boxes' points as dots in the
  view (Show Points: both, the stock's or the model's); a click takes one
  (`InputDef::onToggle`).

### CAM: setups, operations and machines > The setup's and an operation's eye

- A setup's: `cam_setup_edit` with `{"visible"}` alone is one undo step
  named as a body's eye (`Hide Setup 1`, `Show Setup 1`), checks nothing
  else and marks no toolpath out of date; `cam_setups` reports it on every
  setup.

- An operation's: `cam_operation_edit` with `{"visible"}` alone is its
  eye: one undo step named as a body's eye (`Hide Adaptive 1`, `Show
  Adaptive 1`), nothing checked and no toolpath out of date; a hidden
  operation still posts and simulates; `cam_setups` reports it when false.

### CAM: setups, operations and machines > Out of date, failed operations and a setup's error

- **Failed operations:** an operation that fails at `cam_generate` for
  its own reason (its tool not in the machine's tool library, nothing to
  cut, a value it cannot use) is given by `cam_setups` and
  `cam_operations` with `state` `failed` and its `error` in words, as
  long as its inputs are what they were at that Generate (its
  fingerprint). An edit or an undo that changes its inputs leaves the
  failure behind (`out_of_date` or `not_generated` again); one that brings
  them back brings it back, as Generate would fail the same way. A later
  successful Generate clears it; Generate of one setup changes only that
  setup's operations. Up to date and suppressed operations keep their
  states. The failures are runtime state of the open document (a side
  cache): not saved, not undone, not in the file. The application's
  Browser shows a failed operation's row in the error's color with
  "Generate could not compute it: …" in its tooltip, and Generate's
  message band says how many operations failed and, apart, how many
  setups could not be computed, each with the first one's reason.

- **A drill larger than its holes:** a drilling whose drill is over its
  holes' diameter, or over a tapped hole's tap drill by more than 0.1 mm,
  has a `warning` in words in `cam_setups` and `cam_operations` ("Drill 1:
  the Ø19.5 drill is over the tap drill Ø17.473 of its 1/2-14 NPT holes:
  the thread would be shallow."), whatever its state, so also in a design
  just opened; `cam_generate` gives them as the setup's `warnings`, as
  `cam_post` does. The operation is computed as it is and never changed;
  `oversize_ok` in its `kind` ends the warning. None on a lathe. The
  Browser shows the row in the warning's color with the words in its
  tooltip.

- **A setup's error:** a setup that cannot be computed at all has its own
  `error`, in `cam_setups` and in `cam_generate`'s answer alike: its
  `work`'s error (the work frame or the stock not found, a lathe's bar too
  short), or, on a setup with no machine while it has an operation that
  is not suppressed, "Choose a machine for the setup: the tools are in its
  tool library.". Generate lists its operations failed with that reason,
  but they are not marked failed in `cam_setups` (the failure is the
  setup's; the setup's `work` gives a work frame's error). The error goes
  when a machine is chosen, when every operation is suppressed or deleted,
  and with the undo of the change that took the machine away; a setup
  with no operations has none. The Browser marks the setup's row with it
  in the error's color.

### CAM: setups, operations and machines > CAM setup and operation commands

| Command | Fields | Result |
|---|---|---|
| `cam_setup_add` | `setup`: `{name, bodies, stock, wcs, work_offset (1-6: G54-G59), safe_height, machine, dialect, post, probe_work_zero, notes (for the operator: on the setup sheet and as comments after the setup's name in a milling program; "" clears them), placement, visible, patterns}`, each optional (`Setup <n>`, the design's only machine, 15 mm above the stock, shown); a lathe setup's own fields in [CAM: turning on a lathe](#cam-turning-on-a-lathe) | `{"setup": id}`; undo `Add CAM Setup`. Refused: an unknown machine, a body not at the marker, a reference or value that does not resolve, an occurrence that is gone or missing (a component placed twice) |
| `cam_setup_edit` | `setup` (id or name), `changes` (the fields of `cam_setup_add`; `machine`, `dialect` and `placement` null to clear; `patterns` all of them, `[]` clears them) | `{}`; undo `Edit CAM Setup`; `{"visible"}` alone: undo `Hide <setup>` / `Show <setup>`, none when unchanged. Refused: a `dialect` set to one MitCad does not write for ("MitCad does not write G-code for that controller."); one the design file had (another build's) stays through other changes and `cam_post` refuses it |
| `cam_setup_delete` | `setup` | `{}`; with its operations; undo `Delete CAM Setup` |
| `cam_setup_move` | `setup`, `index` | `{}`; undo `Move CAM Setup` |
| `cam_setup_sort_by_tool` | `setup` (a mill setup) | `{changed, tool_changes, tool_changes_before, kept: [{operation, after, why}], seconds_before, seconds_after}` ([Sort by Tool](#sort-by-tool)); undo `Sort CAM Operations by Tool`, none when the order stays. Refused on a lathe setup ("Sort by Tool sorts a mill setup's operations: a lathe setup keeps its order.") and when an operation's toolpath fails ("Sort by Tool needs the setup's toolpaths: …") |
| `cam_operation_add` | `setup`, `operation` (`kind` and `tool` needed; [the operation's fields](#cam-an-operations-fields)), `index` (last when left out) | `{"operation": id}`; named `Pocket 2` and the like unless `name`; undo `Add CAM Operation`. Refused: a tool the setup's machine lacks, an input whose body or sketch is not at the marker, a field on an operation it is not for (in the words of its section), a ramp or helix on facing or drilling |
| `cam_operation_edit` | `operation`, `changes` (its fields; the optional values null to clear), `setup` (another setup to move it into with the changes, last there) | `{}`; undo `Edit CAM Operation`. With another `setup` the operation is checked as it will be there: `changes` may name that setup's tool and [points profile](#operations-that-follow-a-points-profile). `{"visible"}` alone is the operation's [eye](#the-setups-and-an-operations-eye). A change of `inputs` without `flipped_outlines` carries the flips by outline ([a Contour's outlines](#a-contours-outlines-and-their-sides)) |
| `cam_operation_delete` | `operation` | `{}`; undo `Delete CAM Operation` |
| `cam_operation_move` | `operation`, `index`, `setup` (another setup to move it into) | `{"needs_picks": [name]}`: the operation when it left its [points profile](#operations-that-follow-a-points-profile) behind in the other setup, else empty; undo `Move CAM Operation`. Refused: a move that splits a toolpath pattern's run |
| `cam_operation_duplicate` | `operation`, `setup` (another setup to put the copy in), `index` (its place there; past the end: last) | `{"operation": id}`: [a copy](#duplicating-an-operation) right after it, or in `setup` at `index`; undo `Duplicate CAM Operation` |
| `cam_generate` | `setup` (every setup when left out), `operations` (only these operations of one milling setup, each with every earlier operation of it, which it may follow; the later ones are not computed and go out of date where they follow them; the setup is the one they are in when left out) | `{"setups": [{id, name, operations: [{id, name, state (up_to_date, failed, suppressed), cut_length (mm), duration (minutes), moves, notes, resolved_bottom, bottom_source, warnings, error}], findings, spatial_checks_skipped, checks_partial, warnings, error}]}`; undo `Generate Toolpaths` when a fingerprint changed. A setup's `warnings`: its drills larger than their holes, left out without any. `findings`: the machine check's, then for each operation whose rapids cut the uncut stock when it runs on its own `{kind: alone, message, operation (index in the program), move, at}`, and those of a pattern's copies with `copy`; `spatial_checks_skipped` ([the machine check](#cam-posts-machines-and-tool-libraries)) on a milling setup; `checks_partial` with `operations`, or when an operation failed or the program cannot be built: the checks saw that part of the program only (Simulate and Post check it whole; [the machine check](#cam-machines-and-the-machine-check)); `error`: the setup's own (its work frame, or no machine). An operation's failure stays in `cam_setups` until its inputs change. Refused with `operations`: none named ("Name the operations to generate."), an operation not there ("There is no operation 7.", "The setup Setup 1 has no operation 7."), a lathe setup ("A lathe setup is generated whole: generate the setup.") |

### CAM: toolpath patterns and Sort by Tool > Toolpath patterns

- `cam_setups` gives each pattern's values as they come to now: `count` (all
  its copies), `counts` (along each direction), `spacings` and `directions`
  (work X and Y), or round an axis its `center` and `angle`, and `copies`
  (`{number, shift}` as cut, with `turn`, the degrees it is turned about the
  work zero before the shift, when it is turned), or its `error`; and a
  `warning` when the stock of two copies overlaps, each turned with its copy
  (not refused). `cam_setup_work` with `patterns` in its `changes` gives
  their rows the same way as `patterns` without changing the design;
  `cam_simulate` / `cam_playback` / `cam_timeline` rows and
  places, and the machine and run-alone findings, carry `copy` for a
  pattern's operations (a place may name one: `until: {operation, move,
  copy}`).

## CAM: turning on a lathe

| Query | Fields | Result |
|---|---|---|
| `cam_points_path` | `setup` (a lathe setup), `points` (a points profile's rows, as `lathe.profiles` keeps them) | `{work, toolpath: {moves}}`: the contour the rows make, as Points Profile draws it while its panel is open: a rapid to the first point, then lines and arcs along the rows with their corners, in work coordinates; `work` the setup's frame as `cam_setups` gives it (its `error` while the frame cannot be made; the rows are still checked). `{error}` in words with the row's refusal when the rows cannot be made ("The first point needs both X and Z.", [Points profile rows](#points-profile-rows)). The design is unchanged. Refused for a setup not on a lathe |

### CAM: turning on a lathe > Lathe setups

- **`cam_setups`** gives a lathe setup `"turning": true` and its `work`
  with `turning` `{part, stock_back, change}`: the turned profile (outside
  and bore as chains `{x, z, bulge}`, x a radius) and the stock.

### CAM: turning limits and the spun target > The spun target

A lathe setup's `lathe` takes `spun_target` (true; left out of the file
when off). The turned profile is then the bodies spun about the spindle
axis: the outside at every Z as far from the axis as any body reaches
there at any spindle angle, the bore as near as any reaches into it
(within the bore's Z), so turning leaves every feature off the section's
plane (a boss, a flat, a lug) for the live tools. The stock `around_bodies`
is sized round the spun outside. The live tools' operations read the
bodies as they are; only the turning profile (`work.turning.part` in
`cam_setups`, the turning operations, the simulation's target) changes.

### CAM: points profiles for turning > A lathe setup without bodies

- **Refusals** in `cam_setups`' `work.error` (and each operation's error
  at Generate) say what to change:
  - no bar size (or only one of the two): "The setup has no bodies to
    turn: give the bar's diameter and length to turn points profiles
    without a model.";
  - a bar no longer than its top margin: "The bar must be longer than the
    stock in front of its face: make Bar Length longer than Top Margin.";
  - the work zero at the part's back (`wcs.origin` `part_back`), which
    leaves no part: "With the work zero at the back of the part, a setup
    without bodies has no part to turn: put the work zero at the front of
    the part or of the stock.";
  - a stock body that does not reach past the work zero: "The stock body
    does not reach from the work zero towards the chuck: put the work zero
    at the front of the stock or on the stock body.";
  - the sub-spindle's hand-over: "The sub-spindle takes a part over only
    in a setup with bodies to turn."

## CAM: Reverse Z on a lathe setup

The direction is decided where the setup's frame is built
(`Document::turn_frame`), before anything is derived from it, so:

- the turned profile, the paths, the program, the lathe check and the
  simulation all read that frame (`cam_setups`, `cam_toolpaths` and
  `cam_simulate` give the same `work`).

## CAM: the sub-spindle

Code: `core/cam/src/turning/` (`lathe`, `live`, `post`, `check`, `stock`,
`solid`), `core/model-cam/src/document/cam.rs`, `cam/live.rs` and
`cam/turning.rs`. Tests: `core/cam/src/turning/axes_tests.rs` (the exact
Fanuc program of the hand-over), `core/cam/src/turning/sub_live_tests.rs`
(the exact Fanuc program of a pin parted off into the sub-spindle, its
back faced, a hole drilled and a flat milled there, read back; G83; the
sub-spindle's own stop in the check; the codes' and the data's refusals;
the lathe check of the travel, the speeds, the chuck and the turret's
travel; the maps and the stock in 3D), `core/cam/src/turning/sub_body_tests.rs`
(the data kept and refused; where the sub-spindle is as each operation
cuts; the lathe check of its chuck, its housing and a moving zone where it
holds the part and of its chuck where it waits; the exact Fanuc program of
a Z-only control, read back; the mirrored operation),
`core/cam/src/turning/sub_turret_tests.rs` (the data kept and refused; the
profile's body; the outline and where it is drawn; the turret's body
against the chuck and a moving zone; a nose of the profile),
`core/model-tests/cam/src/axes_tests.rs`,
`core/model-tests/cam/src/sub_live_tests.rs` (the api),
`core/model-tests/cam/src/sub_body_tests.rs` (the api: the misplaced
operation at Generate, in `cam_setups` and when posted; a moving zone in
Generate's findings and the simulation; the back's hole's C turned round
for a Z-only control), `core/model-tests/cam/src/sub_turret_tests.rs` (the
api: kept and refused; `cam_simulate`'s `sub_spindle` moving through the
hand-over; the turret's finding at Generate and in the simulation),
`app/tests/cam_sub_order.cpp` and the UI test
`tools/ui-cam-mill-turn-sub-test.sh` with
`app.ui-windows-cam-mill-turn-sub` and `app.ui-macos-cam-mill-turn-sub`.

### CAM: the sub-spindle > Operations on the main spindle after the sub-spindle's

An operation on the main spindle after the sub-spindle's operations (its
first not suppressed one) is refused at Generate: `cam_generate` gives it
`state` `failed` with the `error` "It is on the main spindle after the
sub-spindle's operations: move it before them." and computes the others;
`cam_setups` and `cam_operations` give it a `problem` with the same words;
`cam_post` and `cam_simulate` refuse the setup with it ("Turn Facing 3:
It is on the main spindle after …"). Such a roughing does not count for a
plunging finish ([Turn Roughing into
undercuts](#turn-roughing-into-undercuts)).

### Nest Parts > A nest's lengths

Nothing moves by itself: `out_of_date` in `cam_nests`, and in the `nest` of
its sheets' setups in `cam_setups` when there is a reason, says `A length the
components were nested with has changed.`, `A length of the nest cannot be worked
out any more.` or `A component has another size than when it was nested.`
`nest_parts` with the `nest` alone lays it out again. The layout keeps the
lengths it was worked out with (`lengths`) only when one is an expression.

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

## CAM: Copies of operations and setups

| Command | Fields | Result |
|---|---|---|
| `cam_operations_paste` | `setup` (the setup the copies go into), `operations` (ids of this design's operations) or `copied` (another design's operations, each whole as that design's `cam_operations` gives it), `index` (the first copy's place; last when left out), `machine` (put into the design first, as `cam_machine_put` puts it) | `{setup, operations, follows_none, needs_picks, needs_tabs, left_out, patterns_left_out}`; undo `Paste CAM Operations` |
| `cam_setup_paste` | `setup` (a setup of this design) or `copied` (another design's, whole as that design's `cam_setups` gives it), `name` (the copy's; the next free one when left out), `machine` | The same, `setup` the copy's id; the copy is the last setup; undo `Paste CAM Setup` |

## The threads CAM reads from the design

- `thread_notice` of an operation of `cam_setups` and `cam_operations`, and
  among the `values` of `cam_operation_auto`: a `turn_thread` or a
  `thread_mill` whose thread is not the one the model has on its picks.
  `{message, changes}`; `changes` go to `cam_operation_edit` as they are and
  take the model's thread. They are left out where the operation cannot cut
  it (Threading and a thread of several starts). A fit is no difference: a
  typed diameter within 0.35 of the pitch. `cam_post` lists the message among
  its `warnings`.

## CAM: the stock is a material of the design

`cam_setups` gives the choice as `stock_material` (left out when not given)
and what it means now as `stock_material_now`, null when not given:

| Field | Meaning |
|---|---|
| `from` | `body` or `picked` |
| `id`, `name`, `appearance` | the material |
| `group`, `cuts_like` | its cutting group's word and name; null when it has none |
| `own_numbers` | it has cutting numbers of its own |
| `source`, `owner` | From Body: whose it is (`stock_body`, `body`, `component`, `design`), and that one's name |
| `missing` | why there is no material: `no_material`, `several`, `gone` |
| `body_material` | `{id, name}` of the bodies', beside one picked by hand |
| `warning`, `help` | what to see to, in words, and what helps: `choose` a material, `from_body`, `set_values` (its cutting values) |

## Comments

**Targets** take the field names of the `measure` query's picks:

| `target` | Pinned to | `label` | `place` |
|---|---|---|---|
| `{"feature": "F7"}` | a timeline feature, while it is in the timeline (also rolled back or suppressed) | its name, `Hole1` | its first body's (`F7.b0`) box centre; null without one |
| `{"body": "F2.b0", "occurrence": "O1/O4"}` | a body | its name, `Body1` | its box centre |
| `{"body": …, "face": "F2:side(…)", "occurrence": …}` | a face by topological name, or its pieces after splits | `Body1 › Extrude1 side face` (the feature that made the face and its role) | a planar face's middle on its plane (as `measure` gives it), else its box's middle |
| `{"body": …, "edge": "E{…}", "occurrence": …}` | an edge | `Body1 › edge` | its middle, else a straight edge's ends' middle or a circle's centre |
| `{"body": …, "vertex": "V{…}", "occurrence": …}` | a vertex | `Body1 › vertex` | its point |
| `{"sketch": "F1", "curve": "c4"}`, `"point": "p3"`, `"constraint": "k2"`, `"dimension": "k5"` | a sketch's curve, point, constraint or dimension (constraints and dimensions share the `k` numbers) | `Sketch1 › line c4`, `Sketch1 › point p3`, `Sketch1 › horizontal k2`, `Sketch1 › dimension k5` | the middle of the points it uses as the sketch last solved |
| `{"parameter": "width"}` | a parameter, by its name: a rename (`rename_parameter`, or a value slot's `name = expression`) rewrites the target in its own undo step, so the comment follows it and is not orphaned | its name | null |
| `{"at": [x, y, z], "component": "C3", "occurrence": "O1/O4"}` | a free point in its component's coordinates (`component` empty or left out: the root), following the occurrence as an annotation's `at` does | `Point` | the point placed |
| `{"design": true}` | the whole design: a request about the design as a whole, also in an empty design before any geometry; alone (no other field, no `occurrence`); always found, so never orphaned; `false` is no target | `Design` | null |
| `{"cam_setup": 1}`, `{"cam_operation": 4}` | a CAM setup or an operation, by its `id` in `cam_setups`; alone. Ids are not given again, so a renamed or moved one keeps its comments, and a copy of an operation has none | its name, `Pocket 1` | null |
| `{"cam_pattern": 4}` | the toolpath pattern an operation is in, by that operation's id (a pattern has no id); alone. When the operation leaves the pattern, the target names another of its operations in the same undo step | its name, `Pattern 1` | null |
