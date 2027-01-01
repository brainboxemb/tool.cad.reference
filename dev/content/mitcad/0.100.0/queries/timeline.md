{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "timeline",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/timeline.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/timeline.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `timeline` | | `marker`, `entries` and `marker_entries` (when any: when components were made and copied, [When components were made and copied](assemblies.md#when-components-were-made-and-copied)), `groups` (when any: `name`, `features` in timeline order, `folded` true for one the timeline shows folded at first, a frame along sketch lines' ([A frame along sketch lines](build.md#a-frame-along-sketch-lines))) and `features`: `uid`, `name`, `type`, `suppressed`, `status` (`ok`, `warning`, `error`, `suppressed`, `rolled_back`, `pending` before the first recompute), `error` (only the error of a failed feature; null otherwise), `level` (`error`, `warning`, `info` for an import note alone, or null), `acknowledged` (true for a warning the user acknowledged, left out otherwise; see [Acknowledged warnings](app-and-agents.md#acknowledged-warnings)) and `notices` (when any: the error, the warnings and the import note with their levels; see [Notices](#notices)), `import` (what the importer said about it, when it did: a fallback, a partial item, a placeholder; see [The import's outcomes on the timeline](import-export.md#the-imports-outcomes-on-the-timeline)), `component` (when not the root), `made_component` (for a feature that makes a component, a new-component operation or Component from Bodies: that component, which its bodies are in; the timeline marks the feature in its colour; see [Features that follow an operation change](#features-that-follow-an-operation-change)), `made_components` (all the components the feature makes, a list also of one; `made_component` is left out when there are several, [New Bodies and New Components](solid-features.md#new-bodies-and-new-components)), for a sketch before the marker `dof` (0 when fully constrained) and `project_again` (how many of its linked projections [Project Again](sketch-projections.md#project-again) repairs; left out when none), for a sketch or construction feature `visible` and `visible_set` (its light bulb was set) and `folder` (when [in one](app-and-agents.md#folders-of-sketches-and-construction)), for a feature that uses sketches `sketches` (their uids in timeline order: profiles, paths, guides, curves or points it refers to, also while it is suppressed or after the marker; the browser lists the feature under each), for a [curve feature](sketch-3d.md#curve-features) `curve_feature` (true; left out otherwise) |

### Identities and names > Names after a sketch change

The feature keeps the name it was given (undo and the comparison of
versions see no change) and succeeds with a warning (`timeline` status
`warning`, the feature's `warnings`), shown in the timeline and the
browser as other warnings: `edge E{…c72…} found as E{…c103…} after a
change in Sketch10` (the sketch of the profiles of the feature that made
the face). Its notice says it in plain words, "an edge found again after
a change in Sketch10" (one notice for several edges: "2 edges found
again …"), the names its places ([Notices](#notices)).
Profile regions and face appearances follow the same rule
([Profile references after a sketch change](sketch-projections.md#profile-references-after-a-sketch-change),
[Appearances of faces](app-and-agents.md#appearances-of-faces)).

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

## Feature definitions

Shared rules:

- A feature that succeeds with a caveat has warnings (`timeline` status
  `warning`): a fillet or chamfer whose made faces reach out of the body
  (a folded or spiked corner, [fillet](dress-ups.md#fillet)), a fillet built as rings
  about its circles that leaves an edge on a face it runs onto, a sketch
  text whose font is not installed. A warning reports a fault in the
  result, never the method that built it: a dressup built
  as rings, over cut-outs or with the kernel's own tangent chains warns
  only where its result is faulty.
  Evaluators call `EvalContext::warn` (`warn_at` with the warning's
  places); `Kernel::notes` gives what is wrong with a shape the geometry
  kept (`geometry::Shape::notes`), `Kernel::note_places` their places
  ([Notices](#notices)).

- What a feature's panel points out while it is open, but the user
  accepts with the result, is a remark: a fillet's or a
  chamfer's tangent chain that stops where other sharp edges meet, the
  edges that continue it left sharp ([fillet](dress-ups.md#fillet), `tangent_chain`).
  A remark is no warning and does not count in the feature's `level` or
  `status`: once the feature is accepted nothing in the application marks
  it. Agents keep the fact: each remark is an `info` notice with its
  places, after the feature's other notices, in the `timeline` and
  `feature` queries, a preview's `notices` (without `target`) and the
  results of `add_feature` and `edit_feature`, and its message is listed
  in their `remarks` (the plain words). `design_review` does not count
  it. The command panel shows a preview's `remarks` in its message line
  as information, after its infos; the pointer over the message paints
  their places. Evaluators call `EvalContext::remark` (`warn_notes`
  takes the geometry's); `Kernel::remarks` gives the geometry's with their
  places (`geometry::Shape::remarks`, kept with the feature's result in
  the result store, not in a stored shape).

## Commands

Every result has `"recomputed"`: the number of features the command
evaluated (results from the cache, including a preview's, are not
counted), and `"error"`: the first failed feature (`"Fillet1: …"`) or
null. A command that took results from the [result store](#result-store)
has `"restored"`, their number. A failed feature does not reject the
command: it is skipped, and the `timeline` query shows its error. When
any feature fails, the result also has `"failed_features"`: each one and
whether this command added or edited it ([Failed features in command
results](#failed-features-in-command-results)).

## Features that follow an operation change

The body each feature follows to is found by evaluating the edited feature
with the features before it (from the cache; the features after it are not
evaluated for that). The `timeline` query gives a feature that makes a
component its `made_component` (several of New Components:
`made_components`, and the timeline marks it in the colour of the component
it is in), and the timeline marks it in that
component's colour (the features that followed are in the component,
`component`), at once after the edit.

## Auto Fix

A feature whose stored reference is no longer found exactly is computed
with what the model found instead and keeps a warning naming both: a
region `found as` another region or the sum of several ([Profile
references after a sketch change](sketch-projections.md#profile-references-after-a-sketch-change)),
a face, edge or vertex a sketch change renamed ([Names after a
sketch change](#names-after-a-sketch-change)).
The definition keeps the old reference, so the warning stays. Auto Fix
(`core/model-commands/src/document/auto_fix.rs`, `api/auto_fix.rs`)
writes into the definitions what the model found and used, so that the
bodies stay as they are and the warnings go:

- The `timeline` query gives a feature whose warnings Auto Fix can write
  `auto_fix`: how many (left out when none); the application offers Auto
  Fix then. A thread whose fit would change a named parameter other
  places use also has `auto_fix_choices` (`parameter`, `others`): the
  application asks which way first.

## Errors: message, places and detail

Where a result gives text, that text is the agents': a command's `error`,
`failed_features[].error`, the `timeline` and `feature` queries' `error`,
MCP's results. The person's side is beside it: `error_notice` of a
command's result and `message` and `places` of each failed feature, an
error notice in the feature's `notices`, and a preview's error notice.
A refusal of a command (the `Err` of `command`, `query` or `preview`
through the application's bridge) is its message, then a last line
`[placed: {"message": …, "detail": …, "places": […]}]`; the application
shows only the text before that line, and a sketch refusal's
`[conflicts: …]` line stays last. The geometry kernel throws the same
form (`placed_error`, `geometry/include/mitcad/geometry/user_error.hpp`),
which the bridge reads into the feature's error.

## Errors

An error with nothing to place has `error` only. A result's keys are in
alphabetical order, so its text shows `error` before `error_detail`.
Where they are:

- **The `timeline` and `feature` queries:** a failed feature's `error` is
  the exact text; its short cause and its places are its error notice in
  `notices` (`level` `error`, `message`, `places`).

## Notices

- **Features.** The `timeline` and `feature` queries, and the `joints`
  query's joints, links, constraint sets and rigid groups, give a
  feature's `level` (null when it has nothing to say) and its `notices`
  (when any), from one function (`feature_level`, `feature_notices`):
  failed an error (its error), built with warnings a warning (one notice
  per warning; one for the references of a kind a change in one sketch
  renamed), built with infos information (one notice per info), an
  import note information, then its remarks information
  (listed in its `remarks` too, and not counted in its
  `level`, so a feature with remarks alone has a null level). An import
  note or infos alone do not make the status `warning`: the feature is
  `ok` with the `info` level. `error` carries only a failure, never the
  warnings or the import note.

### Sketch commands > Where a repeated sketch was made

A component placed several times has one set of sketches, which the
application draws at one of its occurrences: where the sketch was made
(app/COMMANDS.md "A finished sketch stays where it was made"). A sketch
whose plane or projections use another component's geometry finds that
occurrence through its links (the timeline's `geometry_links`). For a
sketch without links (on an origin plane, on its own component's face)
the model keeps it, as display state saved with the design:

- The `timeline` gives the place kept as the sketch's `place` (`"O2"`)
  while the path is still in the design and leads to the sketch's
  component (an occurrence deleted: none, again after Undo). The file has
  it under `display` as `sketch_places` (`{"F4": "O2"}`); a design without
  it keeps none.

### Sketch queries > The sketch query

`{"query": "sketch", "uid": "F1"}` answers:

- `warnings`: the sketch evaluation's (as the timeline's), such as linked
  projections that could not follow their sources; then the solve's
  redundant constraints, one warning per offset, pattern and the
  sketch's own for each kind it has (dimensions, constraints, fixed
  entities), counted, without ids: `An offset: 2 dimensions follow from
  the others`, `A pattern: 1 constraint follows from the others`,
  `Redundant: 1 dimension follows from the others`, `Redundant: 1 fixed
  entity follows from the others` (an offset's own are its lines'
  distances and parallels, its helpers' lengths and point-on-curve
  constraints, and its held corners; a pattern's its bindings). The
  entries are strings, the same strings as the `timeline` and `feature`
  queries'. `warning_messages` beside them says each in plain words, as
  the application shows it;

#### Sketch queries > The sketch query > A sketch's own warnings

The `sketch` query tells which of its `warnings` the sketch feature has
itself and whether they are acknowledged, so that a client acknowledges
them where it shows them (the Sketch Palette while the sketch is
edited):

- `feature_warnings`: how many of `warnings` (and `warning_messages`,
  `warning_entities`), from the first, are the feature's own, the ones
  the `timeline` query's notices give it. The rest are the query's own
  (the solve's redundant constraints, one per offset, pattern or the
  sketch). 0 for a sketch without warnings and for one that fails.

- `warnings_acknowledged`: true while those are acknowledged, as the
  `timeline` query's `acknowledged` (false otherwise, also without
  warnings).

#### Feature definitions > reference_faces, reference_edges > Linked and detached references

The `timeline` query gives each reference's `source_link`: `"linked"` or
`"detached"`. Code: `core/model-commands/src/document/reference_links.rs`,
`core/model-api/src/reference_links.rs`.

### Profiles > Profile references after a sketch change

The main region (the piece with the most curves in common, by rule 2's
order) carries the referenced key, so that the faces made from it keep
their names (`F2:end(r{…})`); the other pieces carry their own keys. The
feature keeps its definition and succeeds with a warning, shown in the
`timeline` (status `warning`) and the `feature` query's `warnings`, as
renamed faces do ([Names after a sketch
change](core.md#names-after-a-sketch-change)): `region
r{c5[c11,c13],c11[c5,c12],…} found as r{c3[c11,c13],…} + r{c3[c11,c13],…}
after a change in Sketch1` (the current keys, the main one first); its
notice reads "a region found again after a change in Sketch1. MitCad
built from the profile it found in its place; …" ("a region found as 2
regions …" for a split one), the keys its places of kind `region` with
the sketch's uid and the stored key its `picks` ([Notices](core.md#notices)). A loft
section, one region, lofts the main piece and warns that the section was
split. Reverting the edit restores the keys and removes the warning.

### Projections > Project Again

The `timeline` query's `project_again` counts the projections it repairs;
the application offers it in the sketch's context menu, under the warning
in the Sketch Palette and in the timeline's tooltip.

### Projections > Project Sketch Again

- The `timeline` query gives a sketch that projects whole sketches
  `sketch_projections` (how many sketches), which offers it in the
  Timeline's and Browser's menus.

#### Feature definitions > spatial_sketch > A 3D sketch in the timeline and the browser

A 3D sketch is a sketch there: the `timeline` query gives its `dof` (when
it solved) and its light bulb (`visible`, `visible_set`), which
`set_feature_visible` sets as a planar sketch's (`Hide 3DSketch1`, one undo
step); it is shown unless hidden. The `timeline` query's `sketches` of a
feature lists the 3D sketches it uses beside the planar ones: the browser
lists a Pipe under its route's sketch, and editing the Pipe shows that
sketch for the edit. A 3D sketch is not hidden when a feature uses it
(planar sketches are): its route stays in view.

## Curve features

A curve feature makes one 3D curve and no body: `intersection_curve`,
`helix_curve`, `equation_curve`, `curve_on_face`, `offset_curve`,
`composite_curve`, `curve_through_points`, `isoparametric_curve` and
[`silhouette_curve`](#silhouette_curve) here,
and `blend_curve`, `reference_edges`, a cosmetic weld and a `move` of
curves elsewhere (`FeatureDef::makes_curve`). What they share:

- Every type named above, `blend_curve` and `reference_edges` included
  (`FeatureDef::CURVE_FEATURE_TYPES`, `FeatureDef::curve_feature`), has `"curve_feature": true` in the
  `timeline` query's entry ([Queries](core.md#queries)); the application
  follows that mark (`DocumentSnapshot::Feature::makesCurve`), so these
  are the features it files under Construction, picks in the view and lets
  curve inputs take. A cosmetic weld and a Move of curves make curves for
  the model's inputs but are not marked. The model's test
  `the_application_lists_every_curve_feature_type`
  (`core/model/src/features/mod.rs`) reads `app/browser/DocumentSnapshot.hpp`
  and fails when the application's list of types, for the places that have
  only a type, misses one.

#### Feature definitions > Assembly scope for Extrude Cut > Whole bodies of other components in an automatic cut scope

An `automatic` cut scope finds its targets again at every recompute, so a
component that comes to lie in the tool would be cut without anyone
choosing it: one that goes back to its stored placement when the joint
that placed it is deleted (`delete_feature` of the joint by itself, and its
redo; a joint deleted as a dependent leaves its component where it was),
or one dragged or placed there. Where the cut would leave nothing of a
body of another component (not the cut's own component, and not an
occurrence it machines), that body stays as it is:

- the cut's other targets are cut, and the cut has the warning `The cut
  would take away a whole body of another component, so that body is left
  as it is.` (the `timeline` query's `status` `warning`);

## New Bodies and New Components

**Answers.** `add_feature`, `edit_feature` and `preview` list the areas in
`areas`, one row each: `area` (its number), `profiles` (`sketch`,
`region`), `curves` (`sketch`, `curve`) or `edges` (`body`, `edge`),
`bodies` (uids; none for an area the sketch has no more), and with
`new_components` `component` and `occurrence`. The `timeline` query lists
the components in `made_components`.

## When components were made and copied

An operation that places a component without a feature of its own leaves an
**entry** in the timeline, between the features: `timeline`
lists them, `set_marker` and `reorder_feature` can go between two of them.
An entry evaluates nothing and counts as no feature: `marker`, `position`
and `index` stay feature counts, and rolling the marker back before an
entry hides no component.

The `timeline` query, when the design has any:

- `entries`, in timeline order, each with
  - `occurrence`: the occurrence the operation placed (one entry each);
  - `kind`: `new_component` (`create_component`), `paste`
    (`copy_occurrence`), `paste_new`, `move_features` and
    `move_to_component` (`move_to_component` without and with a new
    `destination`; `move_history_into_component` is `move_features`, in the
    place of the feature it takes away), `insert_component` and
    `insert_from_library` (`insert_component` with `link` false, or of a
    component the design has already in the same values);
  - `name`: the occurrence's name now (`Bolt:2`); `component`: what it
    places; `parent`: the component it is placed in;
  - `position`: the number of features before it. Several entries can have
    the same one; `paste_new` is right before the features it copied;
  - `before_marker`: whether it is before the timeline marker.

- `marker_entries`: of the entries at the marker's `position`, how many are
  before the marker.

```json
{"cmd": "copy_occurrence", "occurrence": "O1"}
{"cmd": "copy_occurrence", "occurrence": "O1"}
{"query": "timeline"}
→ {"marker": 3, "marker_entries": 3, "entries": [
     {"occurrence": "O1", "kind": "new_component", "name": "Bolt:1", "component": "C1",
      "parent": "C0", "position": 3, "before_marker": true},
     {"occurrence": "O2", "kind": "paste", "name": "Bolt:2", …},
     {"occurrence": "O3", "kind": "paste", "name": "Bolt:3", …}], "features": […]}
{"cmd": "set_marker", "position": 3, "entries": 2}
{"cmd": "sketch.create"}
```

The new sketch is after Bolt:2's entry and before Bolt:3's.

## Geometry links in the timeline

A `timeline` feature that uses geometry of another component directly has
`geometry_links`: one entry per used feature and occurrence pair,
`{"feature": "F3", "source": "O1", "target": "O2", "body": "F3.b0"}`.
`feature` is the feature whose geometry is used: for a face the feature
that made it (not the features in its name's key), for an edge or vertex
the features that made its faces, for a sketch's curve the sketch, for a
curve feature or a construction plane, axis or point that feature.
`source` is the occurrence path from the root to the used geometry's
component and `target` the path at which the using feature's component is
seen (the link's own, else the first path to it); `""` is the root.
`body` is there when the reference names the body the geometry is on (a
sketch's face, a projection's source).

### Mount Component on a flat face > Failed features of a placed part's source

- The feature that holds the placed component's bodies (a derived part, or a
  link's base feature) has a warning for each failed feature: "<feature> in
  <source> could not be built: <reason>". The source is named by the library
  part's designation or name, else by the design file's name without its
  ending. They are among the feature's `notices` in the `timeline` query and
  its `warnings` in the `feature` query, and stay while the source fails.

### Import and export > The import's outcomes on the timeline

A feature with a note has the status `warning` while it builds (the
note first in `error`, before its evaluation's warnings); a placeholder
stays `suppressed` with the note as its `error`; a failed feature shows
its error. The `timeline` and `feature` queries give the note as
`import`. A command that changes the feature's definition or one of its
dimensions (the parameters it owns) clears the note when the feature
then does not fail; renaming, suppressing and moving it do not, and undo
brings the note back. The notes of partial items and fallbacks are in
plain words ([Notes in plain words](#notes-in-plain-words)).

## A frame along sketch lines

- **Its timeline group.** The frame's features (each member's edge
  frame, bound length, derived part and joint: four a member) are one
  timeline group named after it, `folded` (the `timeline` query's group
  `"folded": true`, kept in the design file): the timeline shows it
  folded the first time it shows it. When the features cannot be grouped
  (the timeline marker was inside another group), the frame stays
  without a group and `warnings` says so.

## Living Hinge

- **What it says.** The remarks (`remarks` of the preview, the `timeline`
  and the `feature` query): `95 slits (rows: 27, whole: 41, shortened: 26, run
  out: 28)` (`1 slit (rows: 1, …)` for one), and where the slits go through a
  plate of one thickness `t`,
  `the slits close at an inside radius of 9.75 mm and an angle of 206.3°`:
  the radius `t pitch / (2 slit_width) - t / 2` at which the two sides of a
  slit meet, and the angle `2 rows slit_width / t` they all close at. That
  is the slits' geometry, not what the material takes.

## Visibility and display

- **Sketches and construction features.** By default a sketch is hidden
  while a feature uses it and shown while none does
  ([Sketches hidden while features use them](#sketches-hidden-while-features-use-them));
  construction geometry, curve features, coordinate systems and joint
  origins are shown. A light bulb set with `set_feature_visible` wins; it
  is kept and saved with the feature (`"visible": true` or `false`) only
  where it differs from the default, so showing a hidden sketch that no
  feature uses forgets it. The `timeline` query gives a sketch's or
  construction feature's `visible` and `visible_set` (its light bulb was
  set). Deleting a feature forgets its visibility; `paste_new` and copied
  designs start with the defaults. Code: `document/browser.rs`
  (`has_visibility`).

### Visibility and display > Sketches hidden while features use them

- **The preference** *Hide a sketch when a feature uses it* (Preferences ›
  Sketch: All features, the default; Non-construction features; None)
  says which consumers hide a sketch: All features any feature,
  Non-construction features a feature outside the Browser's Construction
  folder (a Helix Curve or Plane Along Path that starts to use a shown
  sketch keeps it shown;
  [Sketches shown for construction](sketch-geometry.md#sketches-shown-for-construction)),
  None none.
  - `Document::set_used_sketch_hiding(UsedSketchHiding::None)` sets it
    (runtime only: neither saved, undone nor recomputed;
    `Document::used_sketch_hiding`, `All` by default). The application's
    bridge holds the preference for the whole process
    (`set_used_sketch_hiding`, `core/ffi`) and sets it on the document
    before each `command`; a file's import (`import_f3d` and the others,
    as a command or in an array) runs with the default. The CLI, scripts
    and the headless MCP server keep the default.
  - With None, a command after which a planar sketch has its first
    consumer (`add_feature`, `edit_feature`, a reorder, a move into a
    component, any command that changes which features use it) sets its
    light bulb on (`visible: true`, `visible_set: true` in the `timeline`
    query) when the sketch was there and shown before the command, in the
    command's own undo step (`Add Extrude1`); undo takes it back with the
    feature. A sketch the command made, and one hidden before (by hand or
    as used already), follows the default and stays hidden. A shown
    sketch stays shown through every use.
  - Light bulbs already set or hidden do not change when the preference
    changes. The losing of the last consumer works the same with every
    choice: the light bulb is forgotten and the sketch is shown by
    default. A light bulb set so is saved like one set by hand
    (`"visible": true` on the sketch), so the design opens the same with
    either preference.

## Acknowledged warnings

- A feature's warning the user has seen: the design keeps the warning's
  text as it was acknowledged (its warnings joined with `; `). While the
  feature builds with that very text, the `timeline` query gives it
  `"acknowledged": true` (left out otherwise); its `status`, `level` and
  `notices` stay those of a warning, so agents still read it. The
  application does not paint it yellow nor count it in the warnings
  badge ([app/COMMANDS.md](../../../../app/COMMANDS.md), "Acknowledged
  warnings").

## Folders of sketches and construction

- The `timeline` and `feature` queries list `"folder"` for a feature in one
  (left out otherwise), `datums` and `datum` for construction geometry.
