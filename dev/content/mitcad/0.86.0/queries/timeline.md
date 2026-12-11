{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "timeline",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/timeline.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/timeline.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `timeline` | | `marker`, `groups` (when any: `name`, `features` in timeline order) and `features`: `uid`, `name`, `type`, `suppressed`, `status` (`ok`, `warning`, `error`, `suppressed`, `rolled_back`, `pending` before the first recompute), `error` (only the error of a failed feature, mitcad#1040; null otherwise), `level` (`error`, `warning`, `info` for an import note alone, or null), `acknowledged` (true for a warning the user acknowledged, left out otherwise; see [Acknowledged warnings](#acknowledged-warnings-mitcad1935)) and `notices` (when any: the error, the warnings and the import note with their levels; see [Notices](commands-2.md#notices)), `import` (what the importer said about it, when it did: a fallback, a partial item, a placeholder; see [The import's outcomes on the timeline](#the-imports-outcomes-on-the-timeline)), `component` (when not the root), `made_component` (for a feature that makes a component, a new-component operation or Component from Bodies: that component, which its bodies are in; the timeline marks the feature in its colour; see [Features that follow an operation change](#features-that-follow-an-operation-change-mitcad2185)), for a sketch before the marker `dof` (0 when fully constrained) and `project_again` (how many of its linked projections [Project Again](#project-again) repairs; left out when none), for a sketch or construction feature `visible` and `visible_set` (its light bulb was set), for a feature that uses sketches `sketches` (their uids in timeline order: profiles, paths, guides, curves or points it refers to, also while it is suppressed or after the marker; the browser lists the feature under each, mitcad#177) |

### Identities and names > Faces, edges and vertices a sketch change renamed

The feature keeps the name it was given (undo and the comparison of
versions see no change) and succeeds with a warning (`timeline` status
`warning`, the feature's `warnings`), shown in the timeline and the
browser as other warnings: `edge E{…c72…} found as E{…c103…} after a
change in Sketch10` (the sketch of the profiles of the feature that made
the face). Its notice says it in plain words, "an edge found again after
a change in Sketch10" (one notice for several edges: "2 edges found
again …"), the names its places ([Notices](commands-2.md#notices), mitcad#1334).
Profile regions and face appearances follow the same rule
([Profile references after a sketch change](#profile-references-after-a-sketch-change),
[Appearances of faces](#appearances-of-faces)).

## Feature definitions

Shared rules:

- A feature that succeeds with a caveat has warnings (`timeline` status
  `warning`): a fillet or chamfer whose made faces reach out of the body
  (a folded or spiked corner, [fillet](#fillet)), a fillet built as rings
  about its circles that leaves an edge on a face it runs onto, a sketch
  text whose font is not installed. A warning reports a fault in the
  result, never the method that built it (mitcad#1327): a dressup built
  as rings, over cut-outs or with the kernel's own tangent chains warns
  only where its result is faulty.
  Evaluators call `EvalContext::warn` (`warn_at` with the warning's
  places); `Kernel::notes` gives what is wrong with a shape the geometry
  kept (`geometry::Shape::notes`), `Kernel::note_places` their places
  ([Notices](commands-2.md#notices)).

- What a feature's panel points out while it is open, but the user
  accepts with the result, is a remark (mitcad#1914): a fillet's or a
  chamfer's tangent chain that stops where other sharp edges meet, the
  edges that continue it left sharp ([fillet](#fillet), `tangent_chain`).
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

### Feature definitions > Profile references after a sketch change

The main region (the piece with the most curves in common, by rule 2's
order) carries the referenced key, so that the faces made from it keep
their names (`F2:end(r{…})`); the other pieces carry their own keys. The
feature keeps its definition and succeeds with a warning, shown in the
`timeline` (status `warning`) and the `feature` query's `warnings`, as
renamed faces do ([Faces, edges and vertices a sketch change
renamed](#faces-edges-and-vertices-a-sketch-change-renamed)): `region
r{c5[c11,c13],c11[c5,c12],…} found as r{c3[c11,c13],…} + r{c3[c11,c13],…}
after a change in Sketch1` (the current keys, the main one first); its
notice reads "a region found again after a change in Sketch1" ("a region
found as 2 regions …" for a split one), the keys its places of kind
`region` with the sketch's uid ([Notices](commands-2.md#notices), mitcad#1334). A loft
section, one region, lofts the main piece and warns that the section was
split. Reverting the edit restores the keys and removes the warning.

## Commands

Every result has `"recomputed"`: the number of features the command
evaluated (results from the cache, including a preview's, are not
counted), and `"error"`: the first failed feature (`"Fillet1: …"`) or
null. A command that took results from the [result store](commands-2.md#result-store)
has `"restored"`, their number. A failed feature does not reject the
command: it is skipped, and the `timeline` query shows its error. When
any feature fails, the result also has `"failed_features"`: each one and
whether this command added or edited it ([Failed features in command
results](commands-2.md#failed-features-in-command-results)).

#### Commands > Visibility and display > Acknowledged warnings

- A feature's warning the user has seen (GitHub mitcad/Mitcad#380): the
  design keeps the warning's text as it was acknowledged (its warnings
  joined with `; `). While the feature builds with that very text, the
  `timeline` query gives it `"acknowledged": true` (left out otherwise);
  its `status`, `level` and `notices` stay those of a warning, so agents
  still read it. The application does not paint it yellow nor count it in
  the warnings badge ([app/COMMANDS.md](../../../app/COMMANDS.md),
  "Acknowledged warnings").

#### Commands > Visibility and display > A sketch that stays shown when a feature uses it

A planar sketch is hidden by default while a feature uses it, and the
command that gives it its first consumer forgets its light bulb, so it
hides in that command's undo step (mitcad#7, see `set_feature_visible`).
The user's preference *Hide a sketch when a feature uses it* (Preferences ›
Sketch, GitHub mitcad/Mitcad#652) turns that off when set to None (for
construction features only with Non-construction features: see
[Sketches kept shown for construction features](#sketches-kept-shown-for-construction-features-mitcad3414)):

- With None, a command after which a planar sketch has its first consumer
  (`add_feature`, `edit_feature`, a reorder, a move into a component, any
  command that changes which features use it) sets its light bulb on
  (`visible: true`, `visible_set: true` in the `timeline` query) when the
  sketch was there and shown before the command, in the command's own undo
  step (`Add Extrude1`); undo takes it back with the feature. A sketch the
  command made, and one hidden before (by hand or as used already),
  follows the default and stays hidden. Light bulbs already set or hidden
  do not change when the preference changes, and the losing of the last
  consumer works as before: the light bulb is forgotten and the sketch is
  shown by default.

## Sketch commands

The `sketch` query (`{"query": "sketch", "uid": "F1"}`) returns:

- `warning_entities` (mitcad#264): one list of entity ids per warning, in
  the order of `warnings`, of what the warning is about, so that a client
  need not read the text: a linked projection's warning lists all of its
  entities when it is `kept` or `lost`, else its `stale` curves when it has
  any, else its `unfollowed` entities; the warning about collapsed curves
  (mitcad#365: a line of no length, a circle or arc of no radius, which make
  no region) lists those curves, also as `degenerate` beside `dof` and
  `redundant`; a warning about redundant constraints lists the entities
  they name (an offset's or a pattern's own bindings: its results or
  entities; a fixed entity itself); a warning about anything else (a
  font replaced) has an empty list. The `warnings` entries stay strings
  (the `timeline` and `feature` queries' are the same strings), so their
  readers are unchanged;

### Sketch commands > Project Again

The `timeline` query's `project_again` counts the projections it repairs;
the application offers it in the sketch's context menu, under the warning
in the Sketch Palette and in the timeline's tooltip.

### Import and export > The import's outcomes on the timeline

A feature with a note has the status `warning` while it builds (the
note first in `error`, before its evaluation's warnings); a placeholder
stays `suppressed` with the note as its `error`; a failed feature shows
its error. The `timeline` and `feature` queries give the note as
`import`. A command that changes the feature's definition or one of its
dimensions (the parameters it owns) clears the note when the feature then
does not fail; renaming, suppressing and moving it do not, and undo
brings the note back. The report's texts are the source: the timeline's
notes are made from the report at the end of the import.

## Features that follow an operation change

The body each feature follows to is found by evaluating the edited feature
with the features before it (from the cache; the features after it are not
evaluated for that). The `timeline` query gives a feature that makes a
component its `made_component`, and the timeline marks it in that
component's colour (the features that followed are in the component,
`component`), at once after the edit.

## Reference Faces and Reference Edges

`detach_reference` refuses another feature ("only a reference of faces
or edges is detached"), a detached reference and one without a result at
the marker. `link_reference` refuses a linked reference, and a link that
would fail: "the reference cannot be linked to its sources: " with the
reason the feature would give; it then stays detached (an `edit_feature`
with new sources and no `detached` links it to them). The `timeline`
query gives each reference's `source_link`: `"linked"` or `"detached"`.

## Geometry links between components in the timeline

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

## A sketch's own warnings in the sketch query

The `sketch` query tells which of its `warnings` the sketch feature has
itself and whether they are acknowledged, so that a client acknowledges
them where it shows them (the Sketch Palette while the sketch is edited,
GitHub mitcad/Mitcad#1358):

- `feature_warnings`: how many of `warnings` (and `warning_messages`,
  `warning_entities`), from the first, are the feature's own, the ones
  the `timeline` query's notices give it. The rest are the query's own
  (the solve's redundant constraints, one per offset, pattern or the
  sketch). 0 for a sketch without warnings and for one that fails.

- `warnings_acknowledged`: true while those are acknowledged, as the
  `timeline` query's `acknowledged` (false otherwise, also without
  warnings).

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

## Notices

- **Features.** The `timeline` and `feature` queries, and the `joints`
  query's joints, links, constraint sets and rigid groups, give a
  feature's `level` (null when it has nothing to say) and its `notices`
  (when any), from one function (`feature_level`, `feature_notices`):
  failed an error (its error), built with warnings a warning (one notice
  per warning; one for the references of a kind a change in one sketch
  renamed, mitcad#1334), built with infos information (one notice per info,
  mitcad#1106), an import note information, then its remarks information
  (mitcad#1914; listed in its `remarks` too, and not counted in its
  `level`, so a feature with remarks alone has a null level). An import
  note or infos alone no longer make the status `warning`: the feature is
  `ok` with the `info` level. `error` carries only a failure; until mitcad#1040 it
  also carried the warnings and the import note, joined with `; `.

## Auto Fix

A feature whose stored reference is no longer found exactly is computed
with what the model found instead and keeps a warning naming both: a
region `found as` another region or the sum of several ([Profile
references after a sketch change](commands.md#profile-references-after-a-sketch-change)),
a face, edge or vertex a sketch change renamed ([Faces, edges and
vertices a sketch change renamed](commands.md#faces-edges-and-vertices-a-sketch-change-renamed)).
The definition keeps the old reference, so the warning stays. Auto Fix
(mitcad#1223; `core/model/src/document/auto_fix.rs`, `api/auto_fix.rs`)
writes into the definitions what the model found and used, so that the
bodies stay as they are and the warnings go:

- The `timeline` query gives a feature whose warnings Auto Fix can write
  `auto_fix`: how many (left out when none); the application offers Auto
  Fix then. A thread whose fit would change a named parameter other
  places use also has `auto_fix_choices` (`parameter`, `others`): the
  application asks which way first.

## 3D sketches: `spatial_sketch` and `sketch3d`

**In the timeline and the browser** (mitcad#1524) a 3D sketch is a sketch:
the `timeline` query gives its `dof` (when it solved) and its light bulb
(`visible`, `visible_set`), which `set_feature_visible` sets as a planar
sketch's (`Hide 3DSketch1`, one undo step); it is shown unless hidden.

### 3D sketches: `spatial_sketch` and `sketch3d` > Pipe and Sweep along 3D sketch curves

**The browser and the timeline.** The `timeline` query's `sketches` of a
feature (mitcad#177) lists the 3D sketches it uses beside the planar ones:
the browser lists a Pipe under its route's sketch, and editing the Pipe
shows that sketch for the edit. A 3D sketch is not hidden when a feature
uses it (planar sketches are, mitcad#7): its route stays in view.
