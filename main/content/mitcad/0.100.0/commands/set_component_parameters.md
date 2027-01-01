{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_component_parameters",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_component_parameters.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_component_parameters.json)

Options of inserted components

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_component_parameters.json)

## Native command JSON Schema

Sets an inserted (library or linked) component's options, in all its occurrences (and its variants, which differ only in values kept per occurrence), or with occurrence in that one only: it moves to the component of those values, one the design has or a new one, and a component left without occurrences goes. Result: component, name, part, moves, refused and its options as the library\_parts query gives them; with occurrence also occurrence, reused and removed. Its reference: model\_reference \{"command": "set\_component\_parameters"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_component_parameters" ` | Yes |  |  |
| ` component ` | ` string ` | No | The component: its uid (C2; C0 the root) or name |  |
| ` config ` | ` string ` | No | Another configuration row to start from (not for a BUILD part: build\_edit sets its row) |  |
| ` modeled_threads ` | ` boolean ` | No | A library component's threads modeled (true) or thread data only (false); left out: as they are. For a component whose configure answer has modeled\_threads other than null |  |
| ` occurrence ` | ` string ` | No | One occurrence of the component only (uid, name or path); component may then be left out |  |
| ` parameters ` | ` object ` | No | \{option: an expression of this design's parameters or a number; true or false for a boolean option\}; null removes the component's own value, so the configuration row's holds | default: ` {} ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_component_parameters",
    "component": "Shelf board",
    "parameters": {
      "holes": null,
      "length": "600 mm"
    }
  },
  {
    "cmd": "set_component_parameters",
    "occurrence": "Shelf board:2",
    "parameters": {
      "length": "800 mm"
    }
  },
  {
    "cmd": "set_component_parameters",
    "component": "ISO 4762 M6x20",
    "modeled_threads": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets an inserted (library or linked) component's options, in all its occurrences (and its variants, which differ only in values kept per occurrence), or with occurrence in that one only: it moves to the component of those values, one the design has or a new one, and a component left without occurrences goes. Result: component, name, part, moves, refused and its options as the library_parts query gives them; with occurrence also occurrence, reused and removed. Its reference: model_reference {\"command\": \"set_component_parameters\"}.",
  "examples": [
    {
      "cmd": "set_component_parameters",
      "component": "Shelf board",
      "parameters": {
        "holes": null,
        "length": "600 mm"
      }
    },
    {
      "cmd": "set_component_parameters",
      "occurrence": "Shelf board:2",
      "parameters": {
        "length": "800 mm"
      }
    },
    {
      "cmd": "set_component_parameters",
      "component": "ISO 4762 M6x20",
      "modeled_threads": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_component_parameters"
    },
    "component": {
      "description": "The component: its uid (C2; C0 the root) or name",
      "type": "string"
    },
    "config": {
      "description": "Another configuration row to start from (not for a BUILD part: build_edit sets its row)",
      "type": "string"
    },
    "modeled_threads": {
      "description": "A library component's threads modeled (true) or thread data only (false); left out: as they are. For a component whose configure answer has modeled_threads other than null",
      "type": "boolean"
    },
    "occurrence": {
      "description": "One occurrence of the component only (uid, name or path); component may then be left out",
      "type": "string"
    },
    "parameters": {
      "additionalProperties": {
        "type": [
          "number",
          "string",
          "boolean",
          "null"
        ]
      },
      "default": {},
      "description": "{option: an expression of this design's parameters or a number; true or false for a boolean option}; null removes the component's own value, so the configuration row's holds",
      "type": "object"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_component_parameters",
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

Options of inserted components

| Command | Fields | Result |
|---|---|---|
| `set_component_parameters` | `component` (an inserted component with options), or `occurrence` (uid, name or path; `component` may then be left out, and an occurrence of another component than the one given is refused, with nothing changed); `parameters` ({option: expression or number, or `true`/`false` for 1/0; null removes the component's own value, so that the row's holds, and is no error when there is none}); `config` (another row to start from; not for a BUILD part, whose row is `build_edit`'s); `modeled_threads` (a library component's threads modeled or not, [Modeled Threads](linked-designs.md#modeled-threads-of-a-library-component); left out: as they are) | `component`, `name`, `part`, `moves`, `refused` and the component's options as `library_parts` gives them; with its threads modeled `cosmetic_threads` and `cosmetic_threads_message`; with `occurrence` also `occurrence`, `reused`, `removed`. Undo step `Change Options of Shelf board` |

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

## Save targets with a shared source

The design presets and the explicit source saves (File > New Design,
`new_design_document_from_preset`, `finish_edit_in_place`'s `discard`
and `keep_pending`, the holder's Save writing the holder only) on a
source shared by two assemblies, as the tests below check them:

- **Holder operations.** An Assembly preset places a linked slide twice,
  moves one placement to another row (`set_component_parameters` with
  `occurrence`) and drives the other's slider (`drive_joint` with
  `occurrence`). Saving it leaves the slide's file byte for byte as it was;
  reopened, both placements, the root's policy and a second assembly that
  links the slide read back as they were made.

## Options of inserted components

- **Options belong to the component.** All of its occurrences share them;
  a second configuration is a second component (both use one source).
  `set_component_parameters` with `occurrence` moves that occurrence to
  the component of the new values (one the design has, else a new one),
  and a component left without occurrences goes; without it, the
  component's variants change too. A component made this way for one
  occurrence of a linked design, and those inside it, have their origins
  hidden or shown (`set_folder_visible` with `origins`) as those they came
  from; one the design has keeps its own setting. The stored properties of
  the component it came from are given to a component made this way, not to
  one the design has. A source that keeps values per
  occurrence (`per_occurrence` user parameters) takes them with
  `set_occurrence_parameters`.

- **The source's rules hold.** A **bound** value (its expression names
  this design's parameters, or it is one) is never moved; a **constant**
  is. The cascade runs when the options are set (insert,
  `set_component_parameters`, `update_library_parts`, `update_links`):
  the constants it moves are written into the part and listed in `moves`
  (`option`, `from`, `to`, `from_expression`, `to_expression`, `rule`,
  `text`: `Length 1500 mm → 1000 mm: Black is short`). When a bound value
  breaks a rule, the part fails with the rule (`the rule Black is short:
  …`): the component has the error status of a failed feature, the answers
  give it as `refused` (`rule`, `message`, `text`), and the design's own
  change (`set_parameter` of the bound parameter) goes through. A constant
  that a later change of a bound value does not allow is moved in the
  evaluation, with a warning on the part.

- **A design with components.** A design with components inserted linked
  with `parameters` or `config` keeps its components, joints and motion
  links and is read in its options; `set_component_parameters` configures
  the kept source again and updates the tree in place ([A design linked
  with its components](linked-designs.md#a-design-linked-with-its-components),
  "Options"). A design without components is a derived part as above.

**The `configure` query of a component.** With `component` (an inserted
component, a BUILD part or a design linked with its components and
options) and optional `parameters` (values to try, by option, as
`set_component_parameters` takes them) and `config` (a row to try instead
of its own; an unknown row is refused with the rows), the `configure`
query answers as for the design ([Commands and
queries](#commands-and-queries): `options`, `row`, `rows_by_options`,
`designation_values`, `moves`, `refused`, `problems`, `warnings`) for that
component's source with its values, and `designation`, `parameters` (its
values as written) and `error` (as `library_parts` gives them); its bound
options are `driven` and have `bound` true and `parameter` (the
expression). The tried constants may move; nothing changes. For the edit
panel it also gives the rows a derived part may take: `rows` (the
source's configuration rows' names, in the table's order; empty for a
source without rows), `config` (the part's own row, null when it takes
the source's default), `default_row` (that default, null without rows),
`closed` (whether the source's table is closed, so that the panel offers
an open table's options beside its rows, a part cut to length's L beside
its stock rows, and a closed table's by its rows only) and `open` (a
closed table's open options, which the panel offers beside the rows).
With `rows_by_options` true Edit Options offers no row chooser beside the
options. A BUILD part changes its row with `build_edit`'s `config`,
another component with `set_component_parameters`' `config`.

### Options of inserted components > Which components have options

A library part whose design has options, linked without `parameters`
(placed in its row unchanged: Place Component's card left as it opened),
is linked as its bodies in its row as before (its name, designation and
body names, its version and row with `update_library_parts`), and its
library record says it has options (`"options": true`). It has them all
the same: `"has_options": true`, and the `configure` and `form` queries
with `component` answer its library design's options in its row, with no
values of its own (`parameters` empty). `set_component_parameters` on it
replaces it, in every place (or in the one `occurrence`), by the same
library part inserted with the values and the row given, as
`replace_component` does (its occurrences, the joints on them and its
origins, hidden or shown, stay), in one undo step `Change Options of …`; from
then on it is a component with options. Its stored properties (a typed
`Part number`, `Supplier`, `BOM Structure`) stay too, which
`replace_component` itself does not keep, and so do those of the
components inside it. In every place (its only
`occurrence` is that too) its name follows as **Names** above says:
`ISO 4017 M6x20` with Size M10 is `ISO 4017 M10x20`, a name typed stays.
What is on its faces stays on them in the new size, and what is on one the
new options leave out is marked and named in `link_messages`
([Linked faces followed on a
reread](linked-designs.md#linked-faces-followed-on-a-reread),
"Components with options").
`replace_component` itself keeps the old name, or takes the one it is given.
A copy (`"link": false`) has the design's own parameters and no options.

### Feature definitions > sheet_punch

**A form of a component.** The tool body `T` is pressed in a thickness
thick, as a dimple is: `T` is joined (less anything below the sheet's
middle), and the region under `T`'s surface moved a thickness into the
material is cut: the box under the face, from the other surface, less the
air outside `T` grown by the thickness on every side
(`Kernel::offset_solid`, its corners sharp). The cutting body is cut as it
is. Both are made once in the component's coordinates and placed at every
point by the punch's frame (`u` the component's X, `v` its Y, `w` its Z).
A punch of a component's form takes no sizes of its own: a change of the
component's options (`set_component_parameters`) or of a parameter its
bodies use changes its bodies and the punch follows, as it reads them
where it is in the timeline (the component's features come before it).

#### Components and occurrences > Component commands and queries > Inserting with options, and through MCP

- **Class.** `insert_component` with a design file is a file IO command;
  with `library` alone (none of `path`, `base`, `copy_into_project`,
  `parts`) it is the model's own (`command_class_with`,
  `core/model-api/src/classes.rs`). MCP runs it only so: a component of a
  library installed in MitCad, read from this computer and never fetched;
  `path`, `base`, `copy_into_project` and `parts` are refused, and so is a
  library that is not installed (its refusal names the subscription that a
  [library for subscribers](linked-designs.md#libraries-for-subscribers)
  needs). The `installed_libraries` query (`search` finds a component)
  lists what it can name; the `configure` query with `library` reads the options
  before, `set_component_parameters` changes them after.

#### Joints > Joints in library designs > Joints of library designs with options

- **Its options change in place.** `set_component_parameters` (Edit
  Options..., undo `Change Options of Hinge box`), a change of this
  design's parameters its values are bound to, and `update_library_parts`
  with another version or row read it again in place, as Update Link
  reads a linked file: its joints keep their uids, a flexible occurrence
  keeps its own values within the new limits, parts and joints the design
  read again does not have go with a line. Another version becomes the source the
  design keeps, configured in the same values; a value its rules do not
  allow is refused for that part. `update_library_parts` takes such parts
  together with others. `component_options` and `configure`
  show its options as a linked file's.

#### Joints > Joints in library designs > Joints between the parts of a library design

Code: `Document::insert_library_tree_with_options`,
`Document::update_library_tree_options`, `TreeOrigin` and `tree_file` in
`core/model/src/document/link_tree_options.rs` (dispatched from
`insert_library_read`, `set_component_parameters` and
`update_library_parts`; `library_link_updates` leaves these parts to their
kept source); `part_joints` and `DocState::join_parts` in
`core/model/src/document/design_parts.rs` (called from
`insert_with_options` in `component_options.rs`); the frames in
`evaluate_source` and `joint_frame_name` in
`core/model/src/features/derived_part.rs`. Tests:
`core/model-tests/links/src/library_joint_options_tests.rs` (mock kernel,
a box whose hinge opens from 0 to its option Open, built by a script of
commands, in a library in memory: inserted with Open 60°, its components
and hinge kept, driven to 60° in a flexible occurrence and refused at
80°, Edit Options to 90° in place with the hinge's uid and own value
kept, another version, saved and opened without a read; bound to a
parameter of the design that widens; as a design of two parts, joined by
the hinge, driven to 90° and refused at 120°, undone in one step; with
options, the options' limit; a part alone without the hinge).

## Linked faces followed on a reread

**Components with options**. The faces of a component
inserted with options are named after those of its design,
`F7:part(F2:top)`, not by numbers. When its version, row or values change
(`update_library_parts`, `set_component_parameters`, a parameter of this
design that a value uses, its file read again), what uses them follows:

- In **another version** as above: by the names in the design, then by the
  place; a face found by neither is marked, `F7:replaced(F7:part(F2:top))`.

- In **other options of the same version** a name is its face wherever it is
  now, but for a wall of a sheet whose name is only a number, which goes as
  above. A face that the options leave out (a boss suppressed in a row) keeps
  its name: what uses it fails and is marked on the timeline, the message is
  `Joint1: a face it uses on Stand is not there in these options; it stays,
  marked as broken, until the options have the face again or it is given
  another face`, and it holds again with options that have the face.

- **The first change of options** of a library part placed unchanged, and
  the options of one `occurrence` alone, put the component in its new
  options in the old one's place
  ([Which components have options](parameters.md#which-components-have-options)).
  What uses its faces, edges and vertices goes by their names in the design,
  wherever the other size has them, then by their place, never to a face that
  is another one by its names. The wall of a sheet that a sketch curve or its
  feature's own scheme names is told by that name too; one whose name is a
  number that only counts goes by its place alone. What is left without geometry is marked, and
  the answer's `link_messages` say so: `Joint1: geometry it uses on Stand is
  not there in these options; it stays, marked as broken, until it is given
  other geometry`.

## Names and ids of a linked design's bodies

- **Names with options or in a row.** A design linked with `parameters`
  or `config` gives its bodies the same names as one linked without them.
  They follow the evaluated design: another row or value
  (`set_component_parameters`), a change of a parameter that a value uses
  and an update of the link give each body the name it has in the design
  then, in the same undo step. The link records the names given
  (`LinkLook::name`), so that a name given here stays. A component saved
  before takes the names with the next edit that recomputes the design. A
  library part does the same, with options or without; one of a single
  body is named by its designation. Tests:
  `core/model-tests/links/src/option_body_names_6286_tests.rs`.

## Linked sketches and construction

**Read again in place** (the same feature uids, as `update_link` reads a
link with `references`): `update_link` / `update_links` (and opening) of a
changed file; for a link in a row also `set_component_parameters` with
another `config` or `parameters` (in its undo step) and an edit of this
design's parameters that changes a value bound to them (in the edit's undo
step). A sketch the row or the values no longer have that a feature of
this design uses keeps its last geometry, its line (`… is not in <path> as
this design uses it; …`) in the update's `messages`, or in `link_messages`
of the command that changed the options or the parameter ([Linked lines
read again in an edit](#linked-lines-read-again-in-an-edit)); an unchanged file
read on `update_links` says it again. A value the source's rules refuse
leaves them as they were (the part fails with the rule). The bodies (the
derived part) and `link_options` of a link in a row are read as any
derived part's.

## Linked lines read again in an edit

A design linked with its components and options is read again in its
options not only by `update_link` and `update_links` but also by Edit
Options (`set_component_parameters`) and by the refresh after a parameter
edit that changes a bound value (`set_parameter` and every other command
that changes this design's parameters: the tree follows them in the same
undo step); so is a design without components linked in a row with its
sketches. Reading it again writes the lines `update_link` gives in its
`messages`, for example `"slide:1: its own value of Joint1 is dropped, as
slide.mitcad no longer has the joint"` when the new options leave out a
joint that a flexible placement held its own value of. Every command's
answer gives them as `link_messages` (an array of texts, left out when
there are none), in the same words as Update Link's line for the same
change. What fails in the new options is among them ([Failed features of a
placed part's source](#failed-features-of-a-placed-parts-source)):

```json
{"cmd": "set_component_parameters", "component": "slide", "config": "L450"}
→ {"component": "C3", …, "refused": null,
   "link_messages": ["slide:1: its own value of Joint1 is dropped, as slide.mitcad no longer has the joint"]}
{"cmd": "set_parameter", "name": "Drawer", "expression": "450 mm"}
→ {"recomputed": 6, …,
   "link_messages": ["slide:1: its own value of Joint1 is dropped, as slide.mitcad no longer has the joint"]}
```

The undo step is the edit's own: the lines are kept beside the document
(`Document::take_link_messages`) only once the edit's step is taken, and
each command's answer takes those it wrote; an edit that is refused or
cancelled, an undo or a redo gives none. A refresh that the options' rules
refuse keeps the tree as it was and sets its options' `error`, with no
line; the lines are separate from that `error`. The application shows
each line in the message area as it shows Update Link's (`app/COMMANDS.md`,
"Linked lines read again in an edit"). Tests: the model's
`a_dropped_own_value_is_reported_by_edit_options_and_a_parameter_edit`
(`core/model-tests/links`: a slide whose row L450 has no Joint1, switched
to by Edit Options and by the bound parameter, gives the line Update Link
gives when the file loses the joint) and the app.unit test `link_lines`.

### A design linked with its components > Options of a linked tree

- `set_component_parameters` (`component`, `parameters` with null
  dropping a value, so that the row's holds, no error when there is
  none; `config`) configures the kept source again (a design linked
  without options reads its file and keeps it) and updates the tree in
  place as Update Link does: uids stay, so a flexible occurrence's own
  values stay within the new limits and joints of this design on its parts
  hold. One undo step, `Change Options of slide`; the answer as for a
  derived part, `part` being the linked component's base feature. Values
  that no row of a closed table has together are refused ([Options of
  inserted components](parameters.md#options-of-inserted-components), "The
  rows of a closed table").

- **Cut to length.** A library design whose components are joined by
  joints (a piano hinge, a rail with its carriage) and that the manifest
  cuts to length (`build.length`) has its length as an option even when
  the design at its version has none, with the manifest's `min` and `max`
  as its limits, as a single part has ([Parts cut to
  length](#parts-cut-to-length)): for `insert_component` with `library`
  and `parameters`, `set_component_parameters` (Edit Options),
  `update_library_parts` (another version or row), an edit of a parameter
  the options are bound to, `set_occurrence_parameters`, the component's
  options (`component_options`) and the `configure` query, and Show as
  Envelope in its options. So a hinge inserted with `L` = 360 mm is named
  and designated by its length (`Piano hinge L=360`), its options offer `L`
  from the shortest to the longest, and another option changed keeps the
  length. A design with the option, a design not cut to length and a
  design file linked with options (which has no manifest) are read as they
  are. The parts library has no design with components up to 2.13.0, and
  the butt hinge after it is not cut to length; a library of one's own may
  have one that is. Code:
  `core/model/src/document/link_tree_options.rs`,
  `core/model/src/document/component_options.rs` (`insert_library_read`),
  `core/model/src/document/component_reuse.rs`. Test:
  `core/model-tests/links/src/cut_length_trees_5168_tests.rs`.

### Component libraries > Library designs of several parts

- **Options stay shared.** Each component records its part and the insert
  it came with (the component's `library.part`: `id`, `name` and
  `together`, the first part's component). `set_component_parameters` (Edit
  Options...) on any of them changes the options and the row of every part
  inserted with it, as one undo step; `update_library_parts` takes every
  part inserted with a changed one to the same version and row, each
  taking its bodies as that version's `parts` name them (a version without
  the part is refused). Parts inserted apart keep their own options.

- **Paste New of a part.** A linked component is copied as its bodies (a
  base feature) without its library record, so a copy of a part's
  occurrence joins no options group: Edit Options on the parts inserted
  together leaves it as it is, and it has no options of its own
  (`set_component_parameters` on it is refused). Copy and Paste
  (`copy_occurrence`) places the same component again, which stays in its
  group as every occurrence of it does.

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **Linked with options** (`parameters`, [Options of inserted
  components](parameters.md#options-of-inserted-components)): the derived
  part's bodies take what the source design, in the part's row and
  values, gives them, by the same rules: when it is inserted, when its
  source is read again (`update_library_parts` with another version or
  row, `update_links` and `update_link` for a linked file that changed)
  and when `set_component_parameters` changes its row. To know which
  bodies the source shows, its design is evaluated once more then, unless
  it gives no body a material, an appearance or a grain direction. What it gave each body is
  recorded on the component's link (`given`); a body whose material or
  appearance was set by hand, or by a binding, keeps it. Changed values
  alone, given with `set_component_parameters` or by a parameter of this
  design that a value uses, read them again in the edit's undo step when
  the source then shows other bodies, when it binds a body's
  appearance or material, or a face's appearance, to an expression of its
  parameters (a library screw's Finish) or paints faces, or when a body of
  it has a grain direction and it places components, which a value may turn. A copy has the
  design's own parameters and takes no options (`"link": false` with
  `parameters` is refused); it brings its materials as every copy does.

### Component libraries > Library rows' standards, suppliers

- **`insert_component`** takes the library's `standard` (`{"id", "url",
  "rev", "component", "config", "standard": "DIN 912"}`): the part is
  named by it when its row has it. The component's `library` records
  `standard` (the standard it is named by) and `supplier_parts` (its
  row's articles, with the suppliers' names); `update_library_parts`
  keeps the standard where the new row has it. A part with options
  (inserted with `parameters`, or changed by `set_component_parameters`)
  records the standard and the articles of the row its values match; no
  articles when they match no row.

### Mount frames > Origins of inserted components

A library part that `replace_component` inserts takes the setting of the
library part it replaces, hidden or shown, in the same undo step; in place
of a component that is from no library it is hidden. So does the
component that `set_component_parameters` or `set_occurrence_parameters`
makes of a library part: in place of a part in its row at its first change
of options, or for one `occurrence` alone, whose old component keeps its
setting for the others. A replacement the design already has (`with`, or a
component `reused` in the new values) keeps its own. Code: `Document::replacement`
(`core/model/src/document/replace_component.rs`). Tests:
`a_change_of_options_leaves_show_origins_as_it_was_7602`
(`core/model-tests/links/src/component_options_tests.rs`),
`an_occurrence_gives_its_origins_setting_only_to_a_component_made_for_it`
(`component_reuse_tests.rs` beside it) and
`a_library_components_origins_are_hidden_for_it_alone_unless_asked`
(`core/model-tests/joints/src/mount_system_3997_tests.rs`: a board on its
mount frame goes with the new size).

## Placing on a hole frame

The size is chosen once, when the component is placed: a hole made larger
later moves the pin with it but does not change the pin's size
(`set_component_parameters` and `update_library_parts` do).

## Modeled Threads of a library component

| Where | Field |
|---|---|
| `insert_component`, `replace_component` with `library` | `modeled_threads` (default false) |
| `set_component_parameters` | `modeled_threads` (true or false; left out: as it is), alone or with `parameters` and `config`, for every occurrence or for `occurrence` alone. One undo step |
| The answers of `set_component_parameters`, `library_parts`, the `configure` and `form` queries of a component or a library's component, `library_show`, `library_search`, `library_configure` | `threads`: whether the component has a thread, modeled or not (null: not known, a library whose index was written before it kept the threads). `modeled_threads`: the choice, false or true, or null where there is nothing to choose: no cosmetic thread in the row, or no library component |
| `mount_preview` and its `analysis_shape` with `library` | `modeled_threads` (default false): the bodies with their threads modeled, as the insert makes them |
| The answers of `insert_component`, `replace_component` and `mount_preview` with `modeled_threads`, and of `set_component_parameters`, `set_occurrence_parameters` and the `configure` and `form` queries of a component whose choice is on (the two queries without values to try) | `cosmetic_threads`: how many of its threads stay cosmetic all the same (0: all are modeled); with any, `cosmetic_threads_message`: that in words. Neither is there while the choice is off |

```json
{"cmd": "insert_component", "library": {"id": "mitcad-parts", "component": "iso4762", "config": "M6x20"},
 "modeled_threads": true}
{"cmd": "set_component_parameters", "component": "ISO 4762 M6x20", "modeled_threads": false}
```

### Mount Component on a flat face > Failed features of a placed part's source

- The answer of the command that brings the failure in names each once, the
  component before it: in `link_messages` of an insert (also when it places
  a component the design has again) and of `set_component_parameters`, in
  `messages` of `update_link`, `update_links` and `set_link_parts`. A change
  of options names it for each component it reaches (the component's
  variants, the parts inserted with it), and `set_occurrence_parameters` for
  the component the occurrence moves to. A parameter edit that a part's
  options follow has them in `warnings`, as any feature's new warning; a line
  there is not repeated in `warnings`.

### BUILD: profile assemblies > A part's automatic name

A placed BUILD part is named after its designation (`Profile 30x30 B8
L=1000`, the library's pattern with the part's values; a second part of
the same designation `… L=1000 (1)`, as a free component name). The name
follows the designation while it is automatic:

- A library part (not BUILD) keeps its own rule (its options, row or
  version changed, `set_component_parameters`, `update_links`), with the
  same comparison: its old designation, or that with ` (k)`.

## Text options of a placed part

- **Materials and appearances.** When the library's design binds a
  body's material or appearance, or a face's appearance, to its
  parameters (`material_expr`, `appearance_expr`), each body of the part
  has what its source's body has in the part's options. Else the part's
  material is its bodies' in the library's design, or that of the `build`
  block for the row the options choose. They follow every change of the
  row and options, in its undo step: `build_edit`,
  `set_component_parameters`, another version of the source, and an edit
  of the design's parameter that an option is bound to. A material or an
  appearance set on a body by hand, or bound in this design, stays.

## Display States

- A state that hides a component's origins (`folders`) also hides those of
  the component that takes its place by `replace_component`,
  `set_component_parameters` or `set_occurrence_parameters`, in the same
  undo step. A component inside the replacement takes the
  setting of the one it is paired with ([Components inside a replaced board
  or design](assemblies.md#components-inside-a-replaced-board-or-design)).
  When only some occurrences change, the old component's setting stays for
  the others. A replacement that was in the design when the state was saved
  keeps the setting the state has for it. Code:
  `DocState::keep_hidden_origins` (`document/display_states.rs`).
