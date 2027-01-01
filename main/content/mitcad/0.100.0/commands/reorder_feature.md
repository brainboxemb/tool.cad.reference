{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "reorder_feature",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/reorder_feature.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/reorder_feature.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/reorder_feature.json)

## Native command JSON Schema

Moves a feature to another timeline position; refused when it would come before what it depends on. Its reference: model\_reference \{"command": "reorder\_feature"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "reorder_feature" ` | Yes |  |  |
| ` index ` | ` integer ` | Yes | Its new position (the number of features before it) | minimum: ` 0 ` |
| ` uid ` | ` string ` | Yes | The feature | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` entries ` | ` integer ` | No | Of the timeline's entries (made and copied components) at its new position, how many go before it; all when left out | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "reorder_feature",
    "index": 1,
    "uid": "F4"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves a feature to another timeline position; refused when it would come before what it depends on. Its reference: model_reference {\"command\": \"reorder_feature\"}.",
  "examples": [
    {
      "cmd": "reorder_feature",
      "index": 1,
      "uid": "F4"
    }
  ],
  "properties": {
    "cmd": {
      "const": "reorder_feature"
    },
    "entries": {
      "description": "Of the timeline's entries (made and copied components) at its new position, how many go before it; all when left out",
      "minimum": 0,
      "type": "integer"
    },
    "index": {
      "description": "Its new position (the number of features before it)",
      "minimum": 0,
      "type": "integer"
    },
    "uid": {
      "description": "The feature",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid",
    "index"
  ],
  "title": "reorder_feature",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `reorder_feature` | `uid`, `index` (new timeline index); `entries` (optional: of the timeline's entries at its new place, how many go before it; all when left out, [When components were made and copied](assemblies.md#when-components-were-made-and-copied)) | |

## Values

- A reference's value is known only after its sketch: only features after
  the sketch in the timeline may use it, directly or through other
  parameters' expressions, and the sketch's own driving dimensions and
  pattern spacings and angles (next items). A use by a feature before the
  sketch, by a parameter such a feature uses, or by another value of the
  sketch itself (an offset's distance, a text, its placement; a 3D
  sketch's patterns too) rejects the command with an error naming the
  reference, its dimension, the sketch and, for a value of the sketch, that
  value in words (`d3 is what the driven dimension k7 of Sketch1 measures:
  Sketch1's offset distance cannot use it (through parameter d8); only its
  dimensions, pattern spacings and angles, and the features after Sketch1
  can`); so does a `reorder_feature` that would make one
  (`can_reorder` tells). A parameter no feature uses may use it.

### Commands > Timeline and parameters

- `reorder_feature` refuses a position where a feature would come before
  something it refers to (the `can_reorder` query asks first).

## Adding a feature mid-timeline

`add_feature` with `"after": "F12"` (a feature's uid) or `"index": 3`
(the number of features before the new one) inserts the feature there
instead of at the marker:

- The new feature may refer only to features before it, as
  `reorder_feature` requires; a refused insert (that, an unknown `after`,
  both `after` and `index`) leaves the document as it was. A feature that
  is added but fails is in the result's `failed_features` with `edited`.

## Failed features in command results

- `edited`: the command added the feature or edited it: its definition,
  suppression or component changed, or it is the `uid` of
  `edit_feature`, `suppress_feature` or `reorder_feature` or the `sketch`
  of a sketch command (an edit of a dimension's value changes no
  definition);

## Queries

| Query | Fields | Result |
|---|---|---|
| `document` | | `features`, `marker`, `bodies` (count), `undo`, `redo` (labels or null), `redo_revision` (the revision of the state Redo brings back, which no other state had, or null), `undo_depth`, `pose_undo` and `pose_redo` (a drag's pose that comes first, only while there is one: [The history of drag poses](assemblies.md#the-history-of-drag-poses)), `units` {`length`, `angle`, `length_display` ([Fractional inch display and input](#fractional-inch-display-and-input)), `sketch_length_decimals` (the places of sketch lengths in the design's unit), `sketch_length_decimals_by_unit` (the places of every length unit by its symbol, 4 for one without a choice), `sketch_length_trim`, `sketch_angle_decimals`, `sketch_angle_trim` (`set_units`)}, `warnings` (what loading the file changed, such as renamed parameters), `revision`, `modified` (not the state last marked saved), `names_replaced` (true, only while the design is modified by nothing but its opening: [`mark_saved`](documents.md#undo-revisions-and-the-saved-state)), `display` {`origin`, `isolated`}, `export_on_save` (the formats a save writes too, only while any is ticked: [Export on Save](import-export.md#export-on-save)); with components `components`, `occurrences` (counts), `active_component` |
| `timeline` | | `marker`, `entries` and `marker_entries` (when any: when components were made and copied, [When components were made and copied](assemblies.md#when-components-were-made-and-copied)), `groups` (when any: `name`, `features` in timeline order, `folded` true for one the timeline shows folded at first, a frame along sketch lines' ([A frame along sketch lines](build.md#a-frame-along-sketch-lines))) and `features`: `uid`, `name`, `type`, `suppressed`, `status` (`ok`, `warning`, `error`, `suppressed`, `rolled_back`, `pending` before the first recompute), `error` (only the error of a failed feature; null otherwise), `level` (`error`, `warning`, `info` for an import note alone, or null), `acknowledged` (true for a warning the user acknowledged, left out otherwise; see [Acknowledged warnings](app-and-agents.md#acknowledged-warnings)) and `notices` (when any: the error, the warnings and the import note with their levels; see [Notices](#notices)), `import` (what the importer said about it, when it did: a fallback, a partial item, a placeholder; see [The import's outcomes on the timeline](import-export.md#the-imports-outcomes-on-the-timeline)), `component` (when not the root), `made_component` (for a feature that makes a component, a new-component operation or Component from Bodies: that component, which its bodies are in; the timeline marks the feature in its colour; see [Features that follow an operation change](#features-that-follow-an-operation-change)), `made_components` (all the components the feature makes, a list also of one; `made_component` is left out when there are several, [New Bodies and New Components](solid-features.md#new-bodies-and-new-components)), for a sketch before the marker `dof` (0 when fully constrained) and `project_again` (how many of its linked projections [Project Again](sketch-projections.md#project-again) repairs; left out when none), for a sketch or construction feature `visible` and `visible_set` (its light bulb was set) and `folder` (when [in one](app-and-agents.md#folders-of-sketches-and-construction)), for a feature that uses sketches `sketches` (their uids in timeline order: profiles, paths, guides, curves or points it refers to, also while it is suppressed or after the marker; the browser lists the feature under each), for a [curve feature](sketch-3d.md#curve-features) `curve_feature` (true; left out otherwise) |
| `feature` | `uid`, `brief` (optional, false: a sketch's `def` without what it draws, see [A sketch's brief definition](#a-sketchs-brief-definition); a base feature's without its bodies' geometry data and control cages, see [A base feature's brief definition](#a-base-features-brief-definition)) | `uid`, `name`, `type`, `suppressed`, `status`, `error` (only a failure), `level`, `notices` (when any), `visible`, `visible_set`, `folder` (a sketch's or construction feature's, when [in one](app-and-agents.md#folders-of-sketches-and-construction)), `warnings` (when any; also as notices), `import` (the import note, when any), `missing_profiles` (when any: the `profiles` references of its definition that no region of their sketch shares a curve with any more, `{"sketch", "region"}`; an edit panel leaves them out), `def` (parameters by name) |
| `parameters` | | `name`, `expression`, `unit` (`""` for unitless), `value` (mm or rad), `text` (the value in its unit, `"12.5 mm"`), `number_text` (the same without the unit, `"12.5"`; a text parameter's text), `shown_expression` (the expression as the parameters table shows it: the number alone when the expression is one literal in the parameter's own unit, `"10"` for `10 mm` in a millimeter parameter, else the expression as written), `comment`, `kind` (`user`, `model`, `reference`: a driven dimension's, read-only, `linked`: a linked skeleton's, read-only), `owner` (the feature of a model or reference parameter), `dependencies` (names its expression and its limits use), `favorite` and `published`, `type`, and when set `published_own`, `type_set`, the form fields, `overridden` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)), `group` (a user parameter's group, only when it is in one; [Parameter groups](parameters.md#parameter-groups)); for a user parameter something uses `used_by` (what keeps `delete_parameter` from deleting it, in words: features, bindings, CAM setups and operations, `a sketch dimension of the drawing <name>` and `a dimensional constraint of the drawing <name>` (of a component's drawing with ` in <component>`), `the rule <name>`, `the configurations`, and the parameters whose expressions use it, a feature's as `d1 of the feature Extrude1`); with limits also `limits`, `unclamped`, `unclamped_text`, `unclamped_number_text` (without the unit), `limited`, `limit_message`, `limit_references`, and `intrinsic` for a feature's own limits ([Parameter limits](parameters.md#parameter-limits)); for a driven dimension of a linked projection of a linked design's circle or arc `source_parameter` and `source_component` (the parameter that drives that curve there and the linked component's name; [Linked parameter of a driven dimension](linked-designs.md#linked-parameter-of-a-driven-dimension)); for a `linked` one `source_parameter`, `source_component` and `source_gone`, and `group` under the component's name ([A linked skeleton's parameters](linked-designs.md#a-linked-skeletons-parameters)) |
| `parameter_groups` | | `groups`: every group of user parameters, a parent before its subgroups, in the order they were made: `path`, `name` (its own), `parent` (`""` at the top), `parameters` (the names in it, not in its subgroups), its form fields ([Parameter groups](parameters.md#parameter-groups)); `order`: the top level's |
| `form` | none: the design's own form; or `values` alone: the design's own form with these values tried, as the `configure` command takes them (`null`: the formula back); or `component` (or `occurrence`): an inserted component's, with optional `parameters` (values to try, as `set_component_parameters` takes them; null: the row's value) and `config` (a row of its source to try instead of its own); or `library` and `values` (as `insert_component`'s `parameters`): a library part's before it is inserted ([Options of inserted components](parameters.md#options-of-inserted-components)) | the design's form: `fields`, `sections`, `rows`, `row`, `problems` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)); with `values` the form they would give, with the cascade's `moves` and `refused` (the rule that refuses them, or null) as `configure` answers them, without computing the design; a component's: the source's form in the component's values, a bound field `driven` with `bound` and `parameter`, and `parameters`, `config`, `row`, `designation`, `error`, `variants`; a library part's: the form with `moves`, `refused`, `library`, `rev`, `component`. Nothing changes |
| `evaluate` | `expression`, `kind`: `length` (default), `angle` or `unitless`; `parameter` (optional, [Parameter limits](parameters.md#parameter-limits)) | `value` (mm or rad), `text` (in the document's unit, `"40 mm"`), `references` (parameter names used), `expression` (with decimal points: `"d1 * 1,5"` gives `"d1 * 1.5"`); with `parameter` also `limited`, `limited_value`, `limited_text` |
| [appearances](app-and-agents.md#appearances) | | the library's and the document's appearances: its entry in [Appearances](app-and-agents.md#appearances) |
| `appearance_image` | `id`, `map` (`base_color` default, `normal`, `roughness`, `metalness`, `occlusion`) | an embedded image of an appearance's texture set: `data` (base64), `format`, `sha256` ([Textures](app-and-agents.md#textures), [Texture map sets](app-and-agents.md#texture-map-sets)) |
| `render_settings` | | the document's render settings, every section and field ([Render settings](app-and-agents.md#render-settings)) |
| `bodies` | `properties`, `volumes`, `versions`, `bbox`, `bbox_known` | `uid`, `name`, `component` (when not the root's), `visible`, `material`, `appearance`, `face_appearances` ([Appearances of faces](app-and-agents.md#appearances-of-faces)) (when set), `print_appearance` ([Print appearances](printing.md#print-appearances)) (when it has one), `kind` (`solid`, `sheet`: a surface body, faces or open shells without a closed solid, `mesh`, `empty`; for every body, by which the Browser draws a body's icon; none from a kernel that cannot tell), `mesh`: true for a mesh body ([Mesh bodies in surface operations](import-export.md#mesh-bodies-in-surface-operations)); with `"properties": true` also `volume`, `area`, `center`, `bbox` {`min`, `max`} (in the component's coordinates), `faces`, `edges` (counts); with `"volumes": true` only `volume` (cheaper); with `"versions": true` also `version`, the shape's version as 32 hexadecimal digits, which changes whenever the body's shape does (MCP's command results list the bodies a command changed); with `"bbox": true` also `bbox` without the other properties (the boxes in MCP's `changes`), measured beside each other, except for the bodies `bbox_known` names ({uid: version}) at their current versions (MCP's snapshot after a command measures only the bodies it added or changed) |
| `profiles` | `hashes`, `sketch` (optional: a sketch's uid or name, as [Feature names are not unique](#feature-names-are-not-unique) reads it; only that sketch's regions; a name or uid no sketch has is refused), `measures` (optional: each region's `area`, `center` and `box`; MCP asks for them), `point` (optional, `[u, v]` in sketch coordinates: only the region that holds it), `texts` (optional, false: which regions are the letters of a sketch text) | `sketch`, `sketch_name`, `component` (the sketch's component, `C0` for the root's; the profile commands take a region by themselves only of the active component), `region`, `consumed` (an extrude uses it), `face_bounded`: true when an implicit supporting-face boundary participates; `outline` (whether the region is in its sketch's outline set, false for a hole's disc; left out for a face-bounded region and for a sketch whose closed curves cross) and `curves_cross` (true on every region of a sketch whose closed curves cross, see [The outline set](sketch-projections.md#the-outline-set)); with `"hashes": true` also `hash` (16 hex digits of the region's geometry and sketch frame: the same while the profile's face would be the same); with `"measures": true` also `area` (mm², the outer loop less the holes, exact on its curves: lines, arcs, circles, ellipses, elliptical arcs and splines) and `center` (its centre of area, `[u, v]`, exact too) and `box` (`[[u, v], [u, v]]`, its least and greatest corner; a curved edge's from points along it); with `"texts": true` also `text_ink` (the ids of the texts, `["t5"]`, whose letters' strokes the region is or is a piece of) and `text_openings` (those in whose letters it is an opening), each left out when there is none and for a QR code, see [A whole sketch text as one profile](sketch-projections.md#a-whole-sketch-text-as-one-profile); `point` decides on the curves themselves (a point 1e-6 mm inside a curved edge is found), see [Exact profile measures](sketch-projections.md#exact-profile-measures) |
| `faces` | `body`; `geometry`, filters `surface`, `min_area`, `max_area`, `normal`, `normal_tolerance`, and `offset`, `limit` ([Faces and edges with geometry](#faces-and-edges-with-geometry)) | per face: `names`, `surface` (`plane`, `cylinder`, …), `area`; with `"geometry": true` also its surface's geometry and `bbox`; with a filter, `offset` or `limit` an object: `total`, `offset`, `faces` (each also with `index`) |
| `edges` | `body`; `geometry`, filters `curve`, `min_length`, `max_length`, `radius`, `between`, and `offset`, `limit` ([Faces and edges with geometry](#faces-and-edges-with-geometry)) | per edge: `name`, `curve` (`line`, `circle`, …), `length`; with `"geometry": true` also its curve's geometry and `bbox`; with a filter, `offset` or `limit` an object: `total`, `offset`, `edges` (each also with `index`) |
| `dependents` | `uid` | `dependents`: `uid`, `name` of the features that refer to it, directly or through others, in timeline order (what `delete_feature` with `dependents` deletes too); a cut-scope exclusion is no reference, so a cut that only excludes the feature's component or body is not listed; `cam` (left out when there is none): the CAM's nests, setups and operations that pick the feature or one of those, `{"cam_nest"\|"cam_setup"\|"cam_operation": id, name}`, an operation also with `setup` and `setup_name`: they stay when the features are deleted, without what they picked |
| `can_reorder` | `uid`, `index` | `ok`, and `error` (the reason `reorder_feature` would give) when not |
| `threads` | `cosmetic` (optional, false: only the cosmetic threads, the ones the view draws; a modelled thread is in the geometry, and its faces are not measured then); `linked` (optional, false: the cosmetic threads of linked bodies and library components instead of the design's own, [The threads of linked bodies](linked-designs.md#the-threads-of-linked-bodies)) with `bodies` (optional: of these bodies only) | threads on the bodies (thread features and tapped holes): `feature`, `name`, `body`, `face`, `standard`, `designation`, `class`, `right_handed`, `modeled`, `major_diameter`, `minor_diameter`, `pitch`, a multi-start thread's `starts` and `lead`, a tapped hole's thread along part of its wall its `depth` (mm from the hole's start: its offset and length, as the hole's callout gives it; the drawing sheet's hole callouts write it), and from the face `internal`, `radius`, `start`, `end` (points on the axis where the thread begins and ends; a cosmetic thread's end chamfers move them to where their cones meet the cylinder). A modelled thread whose crest lies on its face leaves pieces of the face between its grooves, and the face at the marker is measured. A modelled thread feature whose crest lies off its face (a class's diameters, a radial clearance) takes or covers all of the face along its part, leaving nothing of it (over the whole face) or only what lies outside the part, which does not show where the thread runs: it is listed with the face measured on the body before the feature, as long as the faces it made from it are on the body, and its end chamfers move `start` and `end` to where their cones meet the crest. A tapped hole's modelled thread whose crest lies off its wall (a radial clearance) is listed on the wall as the hole measured it before cutting the thread, as long as the thread's faces made from it are on the body. A tapped hole's cosmetic thread is listed on every copy of its wall too, whatever feature made the copy: a mirror or a pattern (of the hole, of faces or of bodies), a `move` with `copy` or a `derive` (so on a mirrored component's body too), through copies of copies (`F7:inst1(F3:hole0.wall)`): under the hole's `feature` with the copy's `body` and `face`, its size, class, hand and part as the hole's, measured on the copy's wall from the copy's start; a modelled one's copies are in the geometry and are not listed. A copy a pattern scales (a Size per Step's) is listed at the size it is built with: the size of the thread's series at or below its major diameter times the copy's factor (an M10 hole's copies at 90 %: M9x1.25, M8x1.25, M7x1), with that size's `designation`, diameters and `pitch`, a custom thread's major diameter times the factor at its pitch, named `<major>x<pitch>`; a thread with no size that small is not listed on that copy (the pattern makes no such copy of a hole). Copies that are not scaled are listed at the hole's size. Where a pattern steps the thread's length, its offset, its starts or a custom thread's major diameter or pitch for a copy of the hole, or a table pattern's row sets them, the copy is listed with those values, as its hole callout writes them. Every thread is listed where its body is after later moves and scales, at the size it has there ([The thread of a body scaled after it](#the-thread-of-a-body-scaled-after-it)). A cosmetic thread feature is listed on the copies of its faces the same way (`F6:inst1(F4:side(c1))`): under the thread's `feature` with the copy's `body` and `face`, its size, class, hand, part and end chamfers as the thread's, measured on the copy from the copy's own end, for the copies of a mirror or pattern (a table pattern too, but for a row that leaves the thread out) whose features include the thread (or a mirror or pattern that does), of a mirror or pattern of bodies or faces after the thread, and of a `move` with `copy` or a `derive` after it (so on a mirrored component's body too), through copies of copies; a copy made without the thread (its feature mirrored alone, the body mirrored, moved or derived before the thread) is listed under no thread. A cosmetic thread feature that a pattern or mirror repeats alone is listed on each face it puts the thread on, a face at the place of the thread's own moved there (another hole of an earlier pattern of the plain hole), under the thread's `feature` with that face's `body` and `face`, and on the copies of those that a later mirror or pattern of bodies or faces makes. A copy that a thread feature threads itself (a hole's wall's too) is listed under that feature only, and so are the copies made of it after that feature. Copies are listed in the order of their names |
| `thread_sizes` | `standard` (`iso_metric`, `unified`, `whitworth`, `npt`, `tyre_valve`, `forming_screw`, `trapezoidal`, `iso_taper`, `iso_parallel` or `custom`; all when left out) | `standards`, ISO metric first, then Unified, Whitworth (bolt sizes, then the pipe sizes `G 1/4`), NPT, tyre valve, forming screw and trapezoidal threads (`Tr8x1.5`, the preferred pitch first), ISO 7-1's taper threads (`R`, `Rc`) and its parallel internal ones (`Rp`, `"internal_only": true`: for holes only), and last `custom` (`"custom": true`, no sizes and no classes; its size is given): `standard`, `title` (the thread type's name), `default` (true for ISO metric), `sizes` (smallest first: `size` as the table names it, `10`, `1/4`, `#10`; `major_diameter` mm; `designations`, the coarse pitch or UNC first, each one `thread` and `hole` accept; `"pitch_required": true` where the standard has no coarse pitch, so that the size alone, `M65`, is no designation), `classes_external`, `classes_internal`, `default_class_external` (6g, 2A, Medium, Standard, 7e), `default_class_internal` (6H, 2B, Medium, Standard, 7H); a taper pipe thread's size also `tap_drill` (mm: the minor diameter of the internal thread its effective length into it, NPT's L2 and ISO 7-1's gauge length); a size whose designations name the side (ISO 7-1's taper threads) also `designations_external` (a shaft's: `R 1/4`) and `designations_internal` (a hole's: `Rc 1/4`) |
| `thread_chamfer` | `designation`, `standard` (`iso_metric` when left out), `internal` (false when left out); for `custom` `major` and `pitch` instead of `designation`, and optionally the `diameters` of [a profile of its own](holes-machine-elements.md#a-custom-threads-own-profile-diameters) | the size's default end chamfer ([thread](holes-machine-elements.md#thread)): `diameter` (mm, from the size table), `angle` (45, degrees to the axis) |
| `named_views` | | in the order added: `name`, `eye`, `target`, `up`, `perspective` (when true), `orthographic_faces` (when true), `height`, `display_state` (the [Display State](app-and-agents.md#display-states) the view brings, when set) |
| `recompute_times` | | the features the last recompute evaluated (cache hits left out), in timeline order: `uid`, `name`, `type`, `ms` (wall time of its evaluation); and `ms`, their sum |
| `changes_since_saved` | | `known` (the state last marked saved is on the undo or redo stack, or is this one), `steps`: oldest first, the labels of the undo steps made since (`Change d3`), or `Undo <label>` for those undone since, leaving out those that changed only what is isolated; empty when nothing else changed or not known (never saved, a step dropped by a new command after undo) |
| `report` | | `timeline` and `bodies` with properties; with components also `components` and `instances` (with properties) |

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

### Mount Component > The mounts listed

A feature's place: the `feature` query answers `index`, the feature's
place in the timeline the user sees, as `reorder_feature` takes it.
