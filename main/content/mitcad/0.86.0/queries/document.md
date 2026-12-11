{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "document",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/document.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/document.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `document` | | `features`, `marker`, `bodies` (count), `undo`, `redo` (labels or null), `undo_depth`, `units` {`length`, `angle`}, `warnings` (what loading the file changed, such as renamed parameters), `revision`, `modified` (not the state last marked saved), `display` {`origin`, `isolated`}; with components `components`, `occurrences` (counts), `active_component` |

### Commands > Undo, revisions and the saved state

- One user action is often several commands (a rectangle snapped to the
  origin is `sketch.add_point`, `sketch.rectangle` and a `coincident`
  constraint; a drag a `sketch.drag` per mouse move). The caller reads
  `undo_depth` (`document` query) before the action, runs its commands
  and merges them, or undoes back to that depth to take the action back.

#### Import and export > .f3d import with the timeline > Components of other documents

`report.designs[0].references`: per document `document` (its URN),
`name` (the package description's or the reference folder's, else
the file's name without ` vN`), `version`, `file`, `found` (`chosen`,
`reference folder`, `package`, `by its GUID`, `beside the design`), `status` (`linked`, `missing`, `skipped`, `failed`),
`note`, `components` (MitCad's), `occurrences`, `items` (its own
import's items by outcome) and `references` (its own); and of its own
import (mitcad#2449) `fallbacks` (each item that fell back to the file's
bodies, `name: why`), `light_bulbs` (as the design's), `joints` (as the
design's, when it has any) and `seconds` (how long its import took; left
out where the import had already imported the document for another
reference, which the copies share); and `stored_bodies` and
`matching_bodies` (mitcad#2966: the solids its file stores and those its
import's bodies match by volume within 0.1 %; left out when 0, and in
its line of the text `; x of its y stored solids match by volume`). A
package's top design stores no solids of its own: the Import Report's
volume line then sums these over its linked documents, each document
once (`x of the y solids stored in its linked documents match by
volume`), and a design without any stored solid says so instead of
`0 of the file's 0`. A warning names
the documents not imported; their components stay empty, as before.
`references.json`:

```json
{"format": "…", "format_version": 1,
 "design": {"name": "Assembly", "versionId": "urn:…?version=1", "version": 1,
            "children": [{"name": "Part", "versionId": "urn:…?version=2", "version": 2,
                          "file": "Part v2.f3d", "children": []}]},
 "files": ["Part v2.f3d"]}
```

## Selectable bodies and sketches

- The `document` query's `display` has `"unselectable"` with the same
  entries while there are any: only those that are there at the marker
  (a body that exists, a sketch in the design, an occurrence path that is
  placed), so a deleted body or occurrence leaves no entry, and Undo
  brings it back.

## Fractional inch display and input

- **The `document` query's `units`** has the display as
  `length_display`, beside `length` and `angle`.

## Selectable of a whole occurrence

- Kept as the other entries are: `"display": {"unselectable":
  [{"occurrence": "O1"}]}` in the design file, the `document` query's
  `display.unselectable` while the path is placed. The sketch tools' body
  geometry (`plane_geometry`) leaves the occurrence's bodies out
  (`body_unselectable`).

## Sketch length decimal places

The `document` query's `units` answers `sketch_length_decimals` (the
places of the design's unit) and `sketch_length_decimals_by_unit` (the
places of every length unit by its symbol, 4 for those without a choice).
`export_script` writes the choices into the script's `set_units`.

## New-design sketch display: lengths and angles

The `document` query's `units` answers `sketch_length_trim`,
`sketch_angle_decimals` and `sketch_angle_trim` too. `export_script`
writes the values that are not as before into the script's `set_units`.

## Systems on mount frames and grid boards edge to edge

**Origins of inserted components.** A component's origin and joint
origins can be hidden for it alone: the display's folder `origins`
(`set_folder_visible` with `"folder": "origins"`, labelled `Show Origins`
/ `Hide Origins`, an undo step that recomputes nothing; the `document`
query's `display.folders.<component>.origins`, saved with the design).
`insert_component` takes `show_origins`: left out, a library component's
are hidden and a design file's shown, as before; `false` hides a file's
too, `true` shows a library component's. The setting is part of the
insert's own undo step and applies to the components the insert makes
(not to another occurrence of one the design had). Hidden, they are not
drawn or picked in the view; placing by them, Joint and the queries work
as before. A design without the setting shows every component's origins.
`mount_preview` takes `show_origins` and does not use it.

### Files and version history > Design files

A design is one `.mitcad` file. The file format (version 2, a
single-file design; version 3, a design in a project; the B-rep store,
the per-user display state) is in
[docs/architecture.md](../../../docs/architecture.md#design-file).
What callers see:

- A reference whose data is missing or damaged stays a reference: its
  base feature fails (`body 0: its B-rep data … is missing from the
  project store (.mitcad/brep)`) and the `document` query's `warnings`
  say so. Saving a document with an unresolved reference keeps it, so
  even a single-file design is then version 3.

### Files and version history > Comparison of versions

| Field | Content |
|---|---|
| `identical`, `summary` | nothing differs; one line, `d3 20 mm -> 25 mm, +1 feature, 2 features modified` |
| `document` | field changes: `field`, `from`, `to` (null: not there), `text` |
| `parameters` | `kind` (`added`, `deleted`, `modified`), `name`, `renamed_from`, `owner`, `owner_name`, `from` and `to` (`expression`, `unit`, `value`, `text`, `comment`, `kind`, `owner`, `published`, `type`, `group` when the parameter is in one), `fields` (what differs; `form`: its form fields), `text` |
| `features` | in `to`'s order, deleted ones where they were: `kind` (also `moved`), `uid`, `name`, `type`, `from_index`, `to_index`, `moved`, `fields` (field changes), `values` (`slot`, `label`, `from_parameter`, `to_parameter`, `from`, `to` in mm or rad, `from_text`, `to_text`, `text`), `sketch` (`entities`, `constraints`, `dimensions`: `from`, `to` counts and `added`, `deleted`, `modified` ids; `moved`), `text` |
| `components`, `occurrences`, `bodies`, `groups`, `views`, `analyses`, `appearances`, `flat_patterns` | `kind`, `uid` (not for groups, views and analyses; the body's for Flat Patterns), `name`, `fields`, `text` |
| `geometry` | with the geometry: `bodies` (those that differ: `kind`, `uid`, `name`, `volume` and `area` as `from`, `to`, `change`, `relative`, `text`), `volume`, `area` (sums), `errors` |

### Caches > Memory cache and diagnostics

| Command / query | Fields | Result |
|---|---|---|
| `clear_cache` | | drops the cached results the document's results and preview do not hold: `results`, `bytes`. No undo step, the revision stays |
| `cache` query | `disk` (default false: also read what the store's files hold) | `memory`: `bytes`, `budget` (null for none), `used` (bytes / budget), `results`, `features`, `lookups`, `hits`, `misses`, `restored` (from the store), `evicted`, `evicted_bytes`, `by_feature` (`uid`, `name`, `type`, `results`, `bytes`; the largest first), `by_type` (`type`, `features`, `results`, `bytes`); `store` (null without one): `dir`, `build_id` and what the stores of this process did: `lookups`, `hits`, `misses`, `damaged`, `other_build`, `read_bytes`, `read_ms`, `writes`, `write_bytes`, `write_ms`, `write_errors`, and with `disk` its `disk`: `files`, `bytes`, `other_builds` {`files`, `bytes`}, `damaged`, `by_document` (`document`, `features`, `results`, `bytes`), `by_feature` (`document`, `uid`, `name`, `type`, `results`, `bytes`), `by_type`, the largest first; `last_recompute`: `evaluated`, `restored`, `cached`, `evaluate_ms`, `restore_ms`, `features` in timeline order (`uid`, `name`, `type`, `source`: `evaluated`, `store`, `cache`, `suppressed` or `rolled_back`; `ms`: how long it took now; `evaluated_ms`: how long its evaluation took) |

## Moving features into components

The application asks before it makes a component in a root with
modelled bodies (`app/framework/HybridAssembly.cpp`): Move into a New
Component, Continue as Is or Cancel. "Don't ask again for this design"
runs `set_hybrid_assembly` (undo step `Allow Hybrid Assembly`); the
`document` query has `"hybrid_assembly": true` then, and the design file keeps
`"hybrid_assembly": true`. Tests: `core/model-tests/assembly/src/move_features_tests.rs`,
`tools/ui-hybrid-test.sh`.

## Parameter limits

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

## Center of Mass

- **Display state**, as the Origin folder is ([Visibility and
  display](commands.md#visibility-and-display)): the commands recompute nothing, a
  project does not version them, and the design file keeps the marker in
  its display state, `"display": {"center_of_mass": {"visible": false}}`
  (left out without a marker). The `document` query's `display` has
  `center_of_mass` (`{"visible": bool}`) while there is a marker.

## View › Show of the whole design

- The `document` query's `display` has `"show": {"origins": bool,
  "construction": bool, "sketches": bool}` while a kind is hidden (left
  out while everything is shown).

## The eyes of a component's folders

- The `document` query's `display` has `"folders": {"C0": {"bodies":
  bool, "sketches": bool, "construction": bool, "annotations": bool,
  "origins": bool}}` (true: shown; `annotations` only in the root's;
  `origins` in every component's, mitcad#3997) for each component with
  a hidden folder (left out while every folder is shown).

## Show Dimensions of a sketch

- The `document` query's `display` has `"sketch_dimensions": ["F1"]`,
  the planar sketches in the design that have it on, in uid order (left
  out while there are none; a deleted sketch is left out, and back with
  its undo).
