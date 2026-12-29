{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "set_marker",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/set_marker.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/set_marker.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/set_marker.json)

## Native command JSON Schema

Moves the timeline marker: the features from position on are rolled back. Its reference: model\_reference \{"command": "set\_marker"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_marker" ` | Yes |  |  |
| ` position ` | ` integer ` | Yes | The number of features before the marker | minimum: ` 0 ` |
| ` entries ` | ` integer ` | No | Of the timeline's entries (made and copied components) at that position, how many are before the marker, so that what is added next goes between two of them; all when left out. Not with temporary, hold\_results or hold\_placements | minimum: ` 0 ` |
| ` hold_placements ` | ` boolean ` | No | For a sketch edit, with what hold\_results does: the occurrences are shown where they were before the move until the marker leaves the sketch, also those only a rolled-back joint places | default: ` false ` |
| ` hold_results ` | ` boolean ` | No | For a sketch edit: the results of the features rolled back stay in memory until the marker is back where it was, so moving it back evaluates none of them again | default: ` false ` |
| ` temporary ` | ` boolean ` | No | For a command's preview only: no undo step, no new revision; the marker must be put back before anything is committed or saved | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_marker",
    "position": 2
  },
  {
    "cmd": "set_marker",
    "entries": 1,
    "position": 2
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves the timeline marker: the features from position on are rolled back. Its reference: model_reference {\"command\": \"set_marker\"}.",
  "examples": [
    {
      "cmd": "set_marker",
      "position": 2
    },
    {
      "cmd": "set_marker",
      "entries": 1,
      "position": 2
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_marker"
    },
    "entries": {
      "description": "Of the timeline's entries (made and copied components) at that position, how many are before the marker, so that what is added next goes between two of them; all when left out. Not with temporary, hold_results or hold_placements",
      "minimum": 0,
      "type": "integer"
    },
    "hold_placements": {
      "default": false,
      "description": "For a sketch edit, with what hold_results does: the occurrences are shown where they were before the move until the marker leaves the sketch, also those only a rolled-back joint places",
      "type": "boolean"
    },
    "hold_results": {
      "default": false,
      "description": "For a sketch edit: the results of the features rolled back stay in memory until the marker is back where it was, so moving it back evaluates none of them again",
      "type": "boolean"
    },
    "position": {
      "description": "The number of features before the marker",
      "minimum": 0,
      "type": "integer"
    },
    "temporary": {
      "default": false,
      "description": "For a command's preview only: no undo step, no new revision; the marker must be put back before anything is committed or saved",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "position"
  ],
  "title": "set_marker",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `set_marker` | `position`: the number of features before the marker; `temporary` (default false); `hold_results` (default false, [A sketch edit's rolled-back results held](sketch-geometry.md#a-sketch-edits-rolled-back-results-held)); `hold_placements` (default false: the results held as with `hold_results`, and the occurrences shown where they were, [Where a sketch edit shows the components](sketch-geometry.md#where-a-sketch-edit-shows-the-components)); `entries` (optional: of the timeline's entries at `position`, how many are before the marker, [When components were made and copied](assemblies.md#when-components-were-made-and-copied)) | |

## Commands

A command that brings a warning to a feature that was there before it
says so in its result: `"warnings"` lists each warning such
a feature has now and did not have before the command, as
`"<feature's name>: <warning>"` in timeline order, the text the `feature`
query gives (with the names, for agents), and `"warning_messages"` says
the same in plain words. So `set_parameter`, `suppress_feature`,
`set_marker`, `undo` and the others tell, for example, that a driven
dimension split an extruded profile and the extrude kept its region as
the pieces (`"Extrude1: region r{…} found as r{…} + r{…} after a change in
Sketch1"`), without a look at the timeline; a warning that stays as it
was is not repeated, and one that goes brings nothing. In `add_feature`
and `edit_feature` they come after the feature's own warnings (which are
without its name; no `"warning_messages"` there); in a sketch command
after its own, in both lists. A feature the command added is left out
(`add_feature` gives its own, an import reports its items). A command
whose `"warnings"` say something else (an export's, a count) keeps them
as they are. In every case each is also a warning among the result's
`"notices"`, with the feature's uid as its `target` and its places.
Tests: `core.model.sketch-refs` (`profile_selection_tests.rs`), `cli.mcp`
(`mcp-test.py`, with `"timeline": "none"`).

### Commands > Timeline and parameters

- `set_marker` with `"temporary": true` evaluates a command editor's
  rollback without adding an undo step, dropping redo or changing the
  revision. The editor must restore the original marker with the same flag
  before committing an edit or saving. Cancellation leaves the marker,
  history, revision and displayed results unchanged. Ordinary marker moves
  keep their existing undo behavior.

### Sketch-wide behaviour > A sketch edit's rolled-back results held

Edit Sketch (2D and 3D sketches, also a sketch of a component's
occurrence) rolls the timeline back with `set_marker` and `hold_results`
true: the results of the features before the move stay held while the
marker is before where it was, and are released once a recompute brings
the marker back there or past it (a `set_marker`, or the undo of the
marker's move), or to the timeline's end when a feature went during the
edit, with the memory cache trimmed to its budget at once.
Held results are not dropped for the budget (nor by `clear_cache`), so
the move back takes every feature nothing changed for from them: nothing
is evaluated after an unchanged edit, whatever the budget, and the bodies
keep their display meshes. A move forward or to where the marker is
holds nothing; a failed or cancelled move keeps what was held before;
Recompute All releases them. `hold_results` defaults to false: a marker
moved by hand holds nothing, and the cache budget applies as usual. The
answer is that of any `set_marker` (`recomputed`: the number of features
evaluated, 0 for the move back after an unchanged edit; `error`); the
undo step is the same "Move Timeline Marker".

```json
{"cmd": "set_marker", "position": 1, "hold_results": true}
→ {"recomputed": 0, "error": null, …}
{"cmd": "set_marker", "position": 4}
→ {"recomputed": 0, "error": null, …}
```

Code: `Document::set_marker_holding` in
`core/model/src/document/held_results.rs`, released in
`Document::set_result`. Test:
`core/model-tests/api/src/held_sketch_results_4952_tests.rs`.

## Where a sketch edit shows the components

A component can be placed by a feature after its sketch: a joint, a Move.
Edit Sketch rolls the timeline back to just after the sketch, so at the
marker the component is where the features before the joint leave it,
usually at the design's origin. `set_marker` with `hold_placements` true
keeps showing every occurrence where it was before the move:

```json
{"cmd": "set_marker", "position": 3, "hold_placements": true}
→ {"recomputed": 0, "error": null, …}
{"query": "components"}
→ {"occurrences": [{"name": "Pulley:1", "world": [[1, 0, 0, 60], …], …}], …}
```

- It also holds the results, as `hold_results` does
  ([A sketch edit's rolled-back results held](#a-sketch-edits-rolled-back-results-held)).

- Everything that says where the design shows something reads the held
  placements: `components` (`transform`, `world`), `instances`, and the
  queries that place their answer in the design. An occurrence that a
  rolled-back feature makes (a component pattern's) is not there.

- What features evaluate is not changed by it. A sketch's plane and its
  linked projections on another component's geometry take the placements at
  the sketch's point of the timeline, before the joint, as they do once the
  timeline is rolled forward. What is picked meanwhile is where it is shown
  ([Geometry a later feature moves](sketch-projections.md#geometry-a-later-feature-moves)).

- The hold ends when the marker leaves the sketch (the move back, its undo,
  any other move) or the sketch is deleted; Recompute All keeps it. A move
  forward, or to where the marker is, holds nothing. It is not part of the
  design: never saved, no undo step of its own.

- Left out, a marker move shows the occurrences where the timeline has them
  at the marker.

## Geometry a later feature moves

While a sketch edit holds the placements (`set_marker` with
`hold_placements`, [Where a sketch edit shows the
components](sketch-geometry.md#where-a-sketch-edit-shows-the-components)),
a feature after the sketch, a joint or a Move, may move another component
relative to the sketch's. A linked projection of its geometry would have it
where it is before that feature, away from where it is shown. So, for the
two components' geometry only when such a feature moves one against the
other (by more than the model's tolerance):

- `plane_geometry` (in the plane, `out_of_plane` and `section`) lists the
  geometry where the design shows it, and its key follows.

- `sketch.project` without `linked` makes the curves where the geometry is
  shown. `keep_source` remembers no source: linked later, they would leave
  that place.

- `sketch.project` with `linked` is refused (`a later feature, such as a
  joint, moves the picked geometry relative to the sketch's component, …:
  project it without Projection Link`), as a linked end of
  `sketch.blend_curve` on a model edge is. With `unlink_if_moved` true it
  is made as without `linked`, and `notes` (`note_messages`) say so.
  `position` (a saved Position) places both components itself: no change.

- `sketch3d.add_point`, `sketch3d.add_line`, `sketch3d.add_arc` and
  `sketch3d.attach` refuse such a source; with `unlink_if_moved` true the
  source is left out, the point stays where the command gives it, and
  `notes` say so (`sketch3d.attach` then changes nothing).
  `sketch3d.include` and `sketch3d.replace_reference` refuse it.

```json
{"cmd": "sketch.project", "sketch": "F5", "source": "E{F2:end(…)|F2:side(…)}",
 "body": "F2.b0", "occurrence": "O1", "linked": true, "unlink_if_moved": true}
→ {"entities": ["p1", "p2", "c3"], "notes": ["projected where it is shown, …"], …}
```

## When components were made and copied

An operation that places a component without a feature of its own leaves an
**entry** in the timeline, between the features: `timeline`
lists them, `set_marker` and `reorder_feature` can go between two of them.
An entry evaluates nothing and counts as no feature: `marker`, `position`
and `index` stay feature counts, and rolling the marker back before an
entry hides no component.

`set_marker` with `entries` puts the marker after that many of the entries
at `position`; what is added next goes there. Not with `temporary`,
`hold_results` or `hold_placements`. More than there are is refused.
Without `entries` the marker goes after them all, except when it comes back
to where a command rolled it back from: then to the side it was on.
`reorder_feature` takes `entries` the same way for the moved feature.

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
