{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "document",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/document.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/document.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `document` | | `features`, `marker`, `bodies` (count), `undo`, `redo` (labels or null), `redo_revision` (the revision of the state Redo brings back, which no other state had, or null), `undo_depth`, `pose_undo` and `pose_redo` (a drag's pose that comes first, only while there is one: [The history of drag poses](assemblies.md#the-history-of-drag-poses)), `units` {`length`, `angle`, `length_display` ([Fractional inch display and input](#fractional-inch-display-and-input)), `sketch_length_decimals` (the places of sketch lengths in the design's unit), `sketch_length_decimals_by_unit` (the places of every length unit by its symbol, 4 for one without a choice), `sketch_length_trim`, `sketch_angle_decimals`, `sketch_angle_trim` (`set_units`)}, `warnings` (what loading the file changed, such as renamed parameters), `revision`, `modified` (not the state last marked saved), `names_replaced` (true, only while the design is modified by nothing but its opening: [`mark_saved`](documents.md#undo-revisions-and-the-saved-state)), `display` {`origin`, `isolated`}, `export_on_save` (the formats a save writes too, only while any is ticked: [Export on Save](import-export.md#export-on-save)); with components `components`, `occurrences` (counts), `active_component` |

### Values > Fractional inch display and input

- **The `document` query's `units`** has the display as
  `length_display`, beside `length` and `angle`.

### Caches > Memory cache and diagnostics

| Command / query | Fields | Result |
|---|---|---|
| `clear_cache` | | drops the cached results the document's results and preview do not hold: `results`, `bytes`. No undo step, the revision stays |
| `cache` query | `disk` (default false: also read what the store's files hold) | `memory`: `bytes`, `budget` (null for none), `used` (bytes / budget), `results`, `features`, `lookups`, `hits`, `misses`, `restored` (from the store), `evicted`, `evicted_bytes`, `by_feature` (`uid`, `name`, `type`, `results`, `bytes`; the largest first), `by_type` (`type`, `features`, `results`, `bytes`); `store` (null without one): `dir`, `build_id` and what the stores of this process did: `lookups`, `hits`, `misses`, `damaged`, `other_build`, `read_bytes`, `read_ms`, `writes`, `write_bytes`, `write_ms`, `write_errors`, and with `disk` its `disk`: `files`, `bytes`, `other_builds` {`files`, `bytes`}, `damaged`, `by_document` (`document`, `features`, `results`, `bytes`), `by_feature` (`document`, `uid`, `name`, `type`, `results`, `bytes`), `by_type`, the largest first; `last_recompute`: `evaluated`, `restored`, `cached`, `evaluate_ms`, `restore_ms`, `features` in timeline order (`uid`, `name`, `type`, `source`: `evaluated`, `store`, `cache`, `suppressed` or `rolled_back`; `ms`: how long it took now; `evaluated_ms`: how long its evaluation took) |

### Commands > Undo, revisions and the saved state

| Command | Fields | Result |
|---|---|---|
| `undo` | optional `keep_redo` (default true) | `label`: the label of the step taken back, or null when there is none. The state before the step becomes the state again and the step goes on the redo stack. With `keep_redo: false` the step is dropped instead of kept for `redo`, and the redo steps already there stay: an action taken back as if it had not been made (the Browser's eye swipe cancelled with Esc) |
| `redo` | | `label`: the label of the step brought back, or null when there is none. The step's state becomes the state again and the state it replaces goes back on the undo stack |
| `merge_undo` | `depth` (the undo depth before the action, at most the current depth), `label`; optional `sketch_steps` (default true) | `undo_depth`. The undo steps after `depth` become one step named `label`, and the redo steps are dropped; with no step after `depth` nothing changes. The state and its revision stay, unless the merge drops a parameter that a deletion among the steps left (below). Unless `sketch_steps` is false, the sketch work steps the merged commands recorded become one per sketch ([The work steps of a sketch](sketch-geometry.md#the-work-steps-of-a-sketch)); `false` leaves them as recorded (a whole sketch edit of several tools, at Finish Sketch or Cancel Sketch, keeps a work step per tool). A `depth` past the last step is refused: `undo depth 5 is past the last step (3)` |
| `begin_command` | | `token`: an opaque string naming a checkpoint of the current definition, its revision, the saved state and both undo and redo stacks. Refused while another checkpoint is active |
| `restore_command` | `token` | the checkpoint restored after its state computes; the token stays valid for retries. A stale or unknown token is refused |
| `discard_command` | `token` | the checkpoint released, the definition and the undo and redo stacks unchanged. A stale or unknown token is refused |
| `mark_saved` | optional `names_replaced` (default false) | `revision`; the definition state is the design file's (saved or opened). No undo step, nothing recomputed. With `names_replaced: true` it is the state an opening left, in which names of linked designs took the place of names of the file (`update_links`' [`names_replaced`](linked-designs.md#linked-designs-read-again-while-open)): it stays `modified`, and the `document` query says `names_replaced: true` until the next change or save |

- The `document` query ([Queries](core.md#queries)) gives the labels of
  the steps `undo` and `redo` would take (`undo`, `redo`; null for none,
  and while a design is edited in place for a step made before the mode),
  `redo_revision` (the revision of the state `redo` brings back, which no
  other state had: it tells two redo steps with the same label apart) and
  `undo_depth` (the number of undo steps). `pose_undo` and `pose_redo` tell
  of a drag's pose that the application's Undo or Redo takes first
  ([The history of drag poses](assemblies.md#the-history-of-drag-poses)).

**Merging steps.** One user action is often several commands (a rectangle
snapped to the origin is `sketch.add_point`, `sketch.rectangle` and a
`coincident` constraint; a drag a `sketch.drag` per mouse move). The
caller reads `undo_depth` (`document` query) before the action, runs its
commands and merges them with `merge_undo`, or undoes back to that depth
to take the action back. The library files the merged steps wrote go
with the merged step. MCP's live server makes each `model_command` call
one undo step by itself. Features that several of the merged steps deleted
(the selected features deleted together, a command each) went together:
the own parameter of one that a step left as a user parameter only because
a feature deleted by a later step used it goes at the merge, and the state
gets a new revision then.

### Files and version history > Design files

A design is one `.mitcad` file. The file format (version 2, a
single-file design; version 3, a design in a project; the B-rep store,
what is hidden or shown) is in
[docs/architecture.md](../../../../docs/architecture.md#design-file).
What callers see:

- A reference whose data is missing or damaged stays a reference: its
  base feature fails (`body 0: its B-rep data … is missing from the
  project store (.mitcad/brep)`) and the `document` query's `warnings`
  say so. Saving a document with an unresolved reference keeps it, so
  even a single-file design is then version 3.

### Files and version history > Comparison of versions

- What is hidden or shown is one field change of `document`, `display`,
  whose text names what of it changed (`display: the folders' eyes, View ›
  Show`). Isolate is not compared (it is per user).

| Field | Content |
|---|---|
| `identical`, `summary` | nothing differs; one line, `d3 20 mm -> 25 mm, +1 feature, 2 features modified` |
| `document` | field changes: `field`, `from`, `to` (null: not there), `text` |
| `parameters` | `kind` (`added`, `deleted`, `modified`), `name`, `renamed_from`, `owner`, `owner_name`, `from` and `to` (`expression`, `unit`, `value`, `text`, `comment`, `kind`, `owner`, `published`, `type`, `group` when the parameter is in one), `fields` (what differs; `form`: its form fields), `text` |
| `features` | in `to`'s order, deleted ones where they were: `kind` (also `moved`), `uid`, `name`, `type`, `from_index`, `to_index`, `moved`, `fields` (field changes), `values` (`slot`, `label`, `from_parameter`, `to_parameter`, `from`, `to` in mm or rad, `from_text`, `to_text`, `text`), `sketch` (`entities`, `constraints`, `dimensions`: `from`, `to` counts and `added`, `deleted`, `modified` ids; `moved`), `text` |
| `components`, `occurrences`, `bodies`, `groups`, `views`, `analyses`, `appearances`, `flat_patterns` | `kind`, `uid` (not for groups, views and analyses; the body's for Flat Patterns), `name`, `fields`, `text` |
| `cam` | left out when nothing of the CAM differs: `setups` (in `to`'s order, deleted ones where they were), `machines`, `nests`, `posts` and `holders`. Each change: the item's id (`cam_setup`, `cam_operation`, `cam_pattern` with one of its operations' ids, `cam_machine` with its name, `cam_tool` with its number, `cam_nest`, `cam_post`, `cam_holder`), `kind` (also `moved`), `name`, `moved`, `place` (`added after Pocket 1`), `fields` (`field`, `label`, `from`, `to`, `from_text`, `to_text`, `text`), `items` (a setup's operations and patterns, a machine's tools), `text` |
| `geometry` | with the geometry: `bodies` (those that differ: `kind`, `uid`, `name`, `volume` and `area` as `from`, `to`, `change`, `relative`, `text`), `volume`, `area` (sums), `errors` |

## Export on Save in the design file

The design file keeps which STEP, STL and 3MF files a save writes, their
options and their folder as `export_on_save` (`formats`, `folder`), only when
that is not the default: a design with nothing ticked is written as before.
A folder on one computer alone is not in the file, which then says
`{"in": "computer"}`. The `document` query has `export_on_save`, the list of
the formats, while any is ticked. The commands, the query and what a save
writes: [Export on Save](import-export.md#export-on-save).

### Parameters > Parameter limits

**Elsewhere.** The `document` query lists the parameters a limit changed in
`limited_parameters` (`name`, `limited`, `text`, `unclamped_text`,
`message`; left out when there are none). The `sketch` query's dimensions
have `limited` and `limit_message` when their parameter's value is
limited. The `evaluate` query with `"parameter": "Width"` evaluates the
expression as that parameter's new expression, in its unit, and adds
`limited`, `limited_value` (mm or rad) and `limited_text`; for a strict
parameter a result outside its limits rejects the query with the reason,
so a client can say at once that a typed value will be clamped or
refused.

### Sketch-wide behaviour > Sketch length decimal places

The `document` query's `units` answers `sketch_length_decimals` (the
places of the design's unit), `sketch_length_decimals_by_unit` (the
places of every length unit by its symbol, 4 for those without a
choice), `sketch_length_trim`, `sketch_angle_decimals` and
`sketch_angle_trim`. `export_script` writes the values that are not at
their defaults into the script's `set_units`.

## Show Dimensions of a sketch

- The `document` query's `display` has `"sketch_dimensions": ["F1"]`,
  the planar sketches in the design that have it on, in uid order (left
  out while there are none; a deleted sketch is left out, and back with
  its undo).

## Center of Mass

- **Display state**, as the Origin folder is ([Visibility and
  display](app-and-agents.md#visibility-and-display)): the commands recompute nothing, and
  the design file keeps the marker, versioned in a project, in
  its display state, `"display": {"center_of_mass": {"visible": false}}`
  (left out without a marker). The `document` query's `display` has
  `center_of_mass` (`{"visible": bool}`) while there is a marker.

### Components and occurrences > Selectable of a whole occurrence

- Kept as the other entries are: `"display": {"unselectable":
  [{"occurrence": "O1"}]}` in the design file, the `document` query's
  `display.unselectable` while the path is placed. The sketch tools' body
  geometry (`plane_geometry`) leaves the occurrence's bodies out
  (`body_unselectable`).

### Moving items between components > Moving features into components

**The hybrid assembly prompt.** The application asks before it makes a
component in a root with modelled bodies
(`app/framework/HybridAssembly.cpp`): Move into a New Component, Continue
as Is or Cancel. "Don't ask again for this design" runs
`set_hybrid_assembly` (undo step `Allow Hybrid Assembly`); the `document`
query then has `"hybrid_assembly": true`, and the design file keeps
`"hybrid_assembly": true`; `"allowed": false` makes the application ask
again. Tests: `core/model-tests/assembly/src/move_features_tests.rs`,
`tools/ui-hybrid-test.sh`.

### Joints > Joints drawn in the view

- The `document` query: `display.joints`, the uids of the joints whose own
  eyes are on (left out when none; a deleted joint's is dropped), and in
  `display.folders` a component's entry `"joints": true` while its Joints
  folder is shown (left out when hidden). Saved in the design file under
  `display.shown_joints` and `display.folders.<component>.joints_shown`.

Code: `core/model/src/document/display.rs` (`set_joint_shown`,
`joints_shown`, `joint_drawn`, `Folder::Joints`), `core/model-api/src/lib.rs`
(`SetJointShown`, the `document` query's `display`). Tests:
`core/model-tests/joints/src/joint_eye_4351_tests.rs`.

## An occurrence's origin drawn by its eye

- **The `document` query** gives `display.occurrence_origins`: the paths
  by uids of the occurrences whose eye is on and that are still in the
  design (left out when none). A deleted occurrence's eye
  is left out, and an undo that brings the occurrence back brings it
  back. The eyes stay on their occurrences through Make Unique, Reparent
  Occurrence and the other commands that change the paths to them ([Component
  links in copies and moves](#component-links-in-copies-and-moves)). Saved in the design file under `display.occurrence_origins`; a
  design saved before has none. The application allows the command in a
  read-only document.

## The history of drag poses

- **Which comes next.** The `document` query has `pose_undo`, the number of
  the drag that comes before the step `undo` would take, only while there is
  one, and `pose_redo` for Redo. While it has it, `undo_pose` is next, else
  `undo`; `undo_pose` does nothing while a step of the design is newer.

### Mount frames > Origins of inserted components

A component's origin and joint origins can be hidden for it alone: the
display's folder `origins` (`set_folder_visible` with `"folder":
"origins"`, labelled `Show Origins of <component>` / `Hide Origins of
<component>`, an undo step that recomputes nothing; the `document` query's
`display.folders.<component>.origins`, saved with the design).
`insert_component` takes `show_origins`: left out, a library component's
are hidden and a design file's shown; `false` hides a file's too, `true`
shows a library component's. The setting is part of the insert's own undo
step and applies to the components the insert makes (not to another
occurrence of one the design had). Hidden, they are not drawn or picked in
the view; placing by them, Joint and the queries work as when shown.
`mount_preview` takes `show_origins` and does not use it.

#### Import and export > .f3d import with the timeline > Components of other documents in an .f3d design

`report.designs[0].references`: per document `document` (its URN),
`name` (the package description's or the reference folder's, else the
file's name without ` vN`), `version`, `file`, `found` (`chosen`,
`reference folder`, `package`, `by its GUID`, `beside the design`),
`status` (`linked`, `missing`, `skipped`, `failed`), `note`,
`components` (MitCad's), `occurrences`, `items` (its own import's items
by outcome) and `references` (its own); and of its own import
`fallbacks` (each item that fell back to the file's bodies,
`name: why`), `light_bulbs` (as the design's), `joints` (as the
design's, when it has any) and `seconds` (how long its import took; left
out where the import had already imported the document for another
reference, which the copies share); and `stored_bodies` and
`matching_bodies` (the solids its file stores and those its import's
bodies match by volume within 0.1 %; left out when 0, and in its line of
the text `; x of its y stored solids match by volume`). A package's top
design stores no solids of its own: the Import Report's volume line then
sums these over its linked documents, each document once (`x of the y
solids stored in its linked documents match by volume`), and a design
without any stored solid says so instead of `0 of the file's 0`. A
warning names the documents not imported; their components stay empty.
`references.json`:

```json
{"format": "…", "format_version": 1,
 "design": {"name": "Assembly", "versionId": "urn:…?version=1", "version": 1,
            "children": [{"name": "Part", "versionId": "urn:…?version=2", "version": 2,
                          "file": "Part v2.f3d", "children": []}]},
 "files": ["Part v2.f3d"]}
```

## Visibility and display

- **The display state** (the Origin folder, isolation, View › Show, the
  folders' eyes, Selectable) is the design's: its file keeps it as
  `"display": {"origin": true, "isolated": [...], …}` (left out when
  nothing is set), versioned in a project, where a change of it alone is a
  change of the design that Save records. Only `isolated` is
  per user in a project, kept outside the design file, an undo step that
  the project's versions leave out
  ([Design files](documents.md#design-files)). The `document` query's
  `display` gives it. Isolation lists only the items there at the marker;
  none left isolates nothing. What a command adds to a component that
  hidden occurrences or an isolation keep out of sight is shown
  ([New content under hidden parents](#new-content-under-hidden-parents)).

### Visibility and display > View › Show of the whole design

- The `document` query's `display` has `"show"` with every kind and group
  by its key (true: shown; a group is shown while every kind of it is)
  while a kind is hidden in the whole design (left out while everything
  is shown), and `"scoped"`, the same by occurrence path, while a kind is
  hidden in an occurrence that is there.

### Visibility and display > The eyes of a component's folders

- The `document` query's `display` has `"folders": {"C0": {"bodies":
  bool, "sketches": bool, "construction": bool, "annotations": bool,
  "origins": bool, "joints": true}}` (true: shown; `annotations` only in
  the root's; `joints` only while that Joints folder is shown) for each
  component whose folders are not all as by default (left out while
  every component's are).

### Visibility and display > Selectable bodies, sketches and occurrences

- The `document` query's `display` has `"unselectable"` with the same
  entries while there are any: only those that are there at the marker (a
  body that exists, a sketch in the design, an occurrence path that is
  placed), so a deleted body or occurrence leaves no entry, and Undo
  brings it back.

## Display States

| Query | Fields | Result |
|---|---|---|
| `display_states` | | in the order saved: `name`, `origin`, `isolated`, `show` (every kind and group by its key, as the `document` query's), `scoped` (by occurrence path, while any), `folders` (by component, the folders hidden, while any), `features`, `bodies`, `occurrences` (each light bulb by uid: true shown), `named_views` (the named views that bring it, while any), `shots` (the render shots that show by it, by name, while any), `drawing_views` (`{"drawing", "view"}` of the drawing views that show by it, while any) |
