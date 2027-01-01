{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_units",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_units.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_units.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_units.json)

## Native command JSON Schema

Sets the design's length unit and, optionally, the decimal places sketch lengths are shown with in each length unit (4 for a unit without a choice of its own), whether decimal lengths drop trailing zeros, and the places and trailing zeros of sketch angles (only the displayed texts change, never values). One undo step. Result: changed (the parameters whose values changed). Its reference: model\_reference \{"command": "set\_units"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_units" ` | Yes |  |  |
| ` length ` | ` string ` | Yes | A length unit: mm, cm, m, in, ft | minLength: ` 1 ` |
| ` sketch_angle_decimals ` | ` integer ` | No | Decimal places of sketch angles in degrees (4 by default) | minimum: ` 0 `; maximum: ` 12 ` |
| ` sketch_angle_trim ` | ` boolean ` | No | Sketch angles without trailing zeros |  |
| ` sketch_length_decimals ` | ` object ` | No | Decimal places by length unit, e.g. \{"mm": 4, "in": 5\} |  |
| ` sketch_length_trim ` | ` boolean ` | No | Decimal sketch lengths without trailing zeros (12.5 instead of 12.5000, 25 for a whole value), one choice for every length unit |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_units",
    "length": "mm"
  },
  {
    "cmd": "set_units",
    "length": "in",
    "sketch_length_decimals": {
      "in": 5
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the design's length unit and, optionally, the decimal places sketch lengths are shown with in each length unit (4 for a unit without a choice of its own), whether decimal lengths drop trailing zeros, and the places and trailing zeros of sketch angles (only the displayed texts change, never values). One undo step. Result: changed (the parameters whose values changed). Its reference: model_reference {\"command\": \"set_units\"}.",
  "examples": [
    {
      "cmd": "set_units",
      "length": "mm"
    },
    {
      "cmd": "set_units",
      "length": "in",
      "sketch_length_decimals": {
        "in": 5
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_units"
    },
    "length": {
      "description": "A length unit: mm, cm, m, in, ft",
      "minLength": 1,
      "type": "string"
    },
    "sketch_angle_decimals": {
      "description": "Decimal places of sketch angles in degrees (4 by default)",
      "maximum": 12,
      "minimum": 0,
      "type": "integer"
    },
    "sketch_angle_trim": {
      "description": "Sketch angles without trailing zeros",
      "type": "boolean"
    },
    "sketch_length_decimals": {
      "additionalProperties": {
        "maximum": 12,
        "minimum": 0,
        "type": "integer"
      },
      "description": "Decimal places by length unit, e.g. {\"mm\": 4, \"in\": 5}",
      "type": "object"
    },
    "sketch_length_trim": {
      "description": "Decimal sketch lengths without trailing zeros (12.5 instead of 12.5000, 25 for a whole value), one choice for every length unit",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "length"
  ],
  "title": "set_units",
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
| `set_units` | `length`: the document's length unit (`mm`, `cm`, `m`, `in`, `ft`, …); optional, each in the same undo step: `sketch_length_decimals` (an object of length units by their symbols and their decimal places for sketch lengths, 0 to 12 each, [Sketch length decimal places](sketch-geometry.md#sketch-length-decimal-places)), `sketch_length_trim` (bool: decimal sketch lengths drop their trailing zeros), `sketch_angle_decimals` (0 to 12: sketch angles' places in degrees), `sketch_angle_trim` (bool) ([New-design sketch display](sketch-geometry.md#sketch-length-decimal-places)) | `changed`; one undo step for all of it: `Change Units to in` when the unit changes, else `Sketch Length Decimal Places` when only lengths' places change, `Sketch Angle Decimal Places` when only the angles' settings change, `Sketch Decimal Places` otherwise; none when nothing differs. Places beyond 12 are refused (`sketch lengths are shown with 0 to 12 decimal places, not 13`, `sketch angles are shown with 0 to 12 decimal places, not 13`), and a key that is no length unit (`“deg” is not a length unit`): nothing changes then, not the unit either |

## Values

- New dimension parameters show lengths in the document's length unit
  (`set_units`) and angles in degrees. A slot whose name ends in `angle`
  (`size.angle`, `extent.angle`, `dimensions[k3].angle`) is an angle, and
  so are a groove weld's `bevel1` and `bevel2`; every other slot is a
  length unless it is one of the unitless slots below.
  A slot refuses a parameter of another kind; a unitless parameter's
  number is used as it is.

### Values > Fractional inch display and input

A design keeps how it shows lengths, apart from its length unit
(`set_units`, which typed bare numbers are read in): `decimal`, decimals
of the unit (the default, also for a design file without the field),
`fractional_inches` (`122 1/2"`) or `feet_inches` (`10' 2 1/2"`). It is
saved with the design (file field `length_display`, left out for
decimals; a name a later version wrote that this one does not know opens
as decimals with a warning). The display changes only texts: the unit,
the stored lengths, the expressions as typed and their values stay as
they are. Code: `core/model/src/document/length_display.rs`,
`core/model-api/src/length_display.rs`; the texts:
`app/framework/LengthUnits.hpp` (`fractionalLengthText`).

- An exported script sets it with `set_length_display` after
  `set_units`.

## New designs in other units

A design's length unit is its own (`set_units`, [Timeline and
parameters](#timeline-and-parameters)), and a new design starts in
millimetres. The application's Preferences › Design › Default units for
new designs makes new designs start in another unit, as
their initial state rather than a change: no undo step, and the design
is not modified, as a new design in millimetres is not. Three ways make
one:

- `Document::new_design_in(kernel, length)`: as `Document::new_design`
  (the root and an active `Component1`, [Design policy](#design-policy)),
  with `length` as the document's length unit; bare numbers in its
  expressions are read in it (`1` is 25.4 mm in inches). The bridge's
  `new_design_document_in(unit)` takes the unit's name and refuses a name
  that is not a length unit.

- A project's `new_design` with `units` ([Folders and designs](documents.md#folders-and-designs)):
  the file `mitcad_model::file::empty_design_in(length)` writes, the same
  as `Document::new_design_in(..).to_json()`; a name that is not a length
  unit, a value that is not a string, or `units` with `text` is refused
  and nothing is written; `null` is as left out.

- `mitcad_model::file::parse_length_unit(text)` reads the unit's name as
  `set_units` does (`mm`, `cm`, `m`, `in`, `ft`, …).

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

## Properties

**Values in commands.** A JSON number of a quantity is canonical (mm,
mm², mm³, kg, radians); text is read in the type's unit, else the
design's (`set_units`: a bare `1.2` in a metre design is 1.2 m), unless
it names its own (`1.2 m`, `2 m^2`, `500 g`, `30 deg`; a decimal comma
works). `yes`/`no`, `true`/`false`, `1`/`0` for yes/no; integers and
numbers as text too. A value of another dimension or kind is refused.

### Sketch-wide behaviour > Sketch length decimal places

A design keeps how many decimal places the application's sketch readouts
show lengths with, one choice for each length unit (`mm`, `cm`, `m`,
`in`, `ft`, and the other units `set_units` reads): switching the
design's unit brings back the places chosen for that unit. A unit
without a choice of its own shows 4. Beside them it keeps whether
decimal sketch lengths drop their trailing zeros (one choice for every
length unit), the decimal places of sketch angles in degrees (0 to 12,
default 4) and whether angles drop theirs (default: fixed places). With
trailing zeros dropped, a value is rounded to the places and then loses
its trailing zeros: `25` for a whole value, `12.5` and `12.25` at two
places, never `-0`. Only the application's sketch readouts follow them:
values, expressions, the solver, its tolerances, Measure and drawing
dimensions stay as they are.

They are set with `set_units` (its entry: [Timeline and
parameters](core.md#timeline-and-parameters)), in these fields beside
`length`:

| Field | Meaning |
|---|---|
| `sketch_length_decimals` | an object of length units and their places, 0 to 12 each; more than 12 is refused (`sketch lengths are shown with 0 to 12 decimal places, not 13`), a key that is no length unit too (`“deg” is not a length unit`) |
| `sketch_length_trim` | bool |
| `sketch_angle_decimals` | 0 to 12; beyond 12 refused (`sketch angles are shown with 0 to 12 decimal places, not 13`) |
| `sketch_angle_trim` | bool |

The `document` query's `units` answers `sketch_length_decimals` (the
places of the design's unit), `sketch_length_decimals_by_unit` (the
places of every length unit by its symbol, 4 for those without a
choice), `sketch_length_trim`, `sketch_angle_decimals` and
`sketch_angle_trim`. `export_script` writes the values that are not at
their defaults into the script's `set_units`.

Code: `core/model/src/document/sketch_length_decimals.rs`
(`SketchDisplay`, `SketchDisplayChange`). Tests:
`core/model-tests/api/src/sketch_length_decimals_3401_tests.rs` (the
default, each unit's places through unit changes, one undo step, the file
and a file without the field, the refusals and damaged files, the
exported script), `core/model-tests/api/src/sketch_display_3618_tests.rs`
(the defaults, each setting through `set_units` with its undo step and
label, the file and a file without the fields, damaged files, the
exported script, a new design with a display and the projects'
`new_design`), `core/vcs/src/tests/folders.rs` (`sketch_display` on
`new_design`), the app's `sketch_number_style` unit test,
`tools/ui-sketch-length-decimals-test.sh` (the Units dialog and the
sketch's readouts).

### Flat Pattern > DXF export

The layers of the table are declared even when empty. Coordinates are the pattern's frame
([Seen From and the drawing's frame](#seen-from-and-the-drawings-frame)), so
the drawing stays put when the body is edited, and are written in `units`
(the design's length unit when left out; `mm`, `cm`, `m`, `in`, `ft` and the
other units `set_units` reads; `unit` is an older name of it) with `$INSUNITS`
and `$MEASUREMENT` set
([DXF units](import-export.md#the-length-unit-of-dxf-files)).
`version` is `r2000` (default) or `r12`. The answer has `path`, `body`, `unit`
and `units` (both the unit written), `stationary`, `reference_side`,
`entities`, `layers` (`name`, `entities`), `bends` (`up`, `down`) and `bounds`
(in the unit). `mitcad-cli export-flat` runs it; MCP's `model_export` takes
`format: "dxf"` with `flat_pattern` (the body) instead of `sketch`. It is a
file IO command.

#### Import and export > DXF exports > The length unit of DXF files

Every DXF export writes its coordinates in the design's length unit
(`set_units`) unless it names another in `units`. `units` takes the units
`set_units` reads (`mm`, `cm`, `m`, `in`, `ft`, `um`, `km`, `yd`, `mi`,
`mil`); an unknown one is refused. The header names the unit: `$INSUNITS`
its code (inches 1, millimetres 4, centimetres 5, …) and `$MEASUREMENT`
0 for the imperial units, 1 for the metric ones. So an inch design's
files are in inches (`$INSUNITS` 1, `$MEASUREMENT` 0) and a millimetre
design's in millimetres. The file holds the same geometry in either unit:
its coordinates, radii and text heights are the millimetres divided by
the unit's length (25.4 for inches). A drawing's DXF is the sheet in that
unit of paper: an A3 sheet in inches is 16.54 x 11.69, and a 1:1 view
measures the model in inches; its texts scale with it, and line widths
are not written (each pen is a layer). `sketch.import_dxf` and `dxf_info`
read the unit back from `$INSUNITS`, so a MitCad DXF comes back at its
size in a design of any unit. Each command's result names the unit
written (`units`; `export_drawing`: `file_units`, as its `units` is the
unit of the values).

#### Import and export > .f3d import with the timeline > An .f3d design's length unit and up direction

The design comes in with its length unit (`millimeter`, `centimeter`,
`meter`, `inch` or `foot` in the file; `set_units`), its parameters with
their own units. A design modelled with Y up (its Front view looking
along -Z with +Y up) is turned after the replay so that it stands on Z
up as MitCad models: Front shows its front and Top looks down on it. The
turn is Reorient Design's ([Reorient
Design](solid-features.md#reorient_design): 90 degrees about X for Y up),
part of the import's undo step, so the design stays parametric, its
sketches on the turned origin planes, and its coordinates and exports are
those of the turned design. The report's `upright`: `up` (the design's
up direction, `+Y`), `matrix` (the turn's rows), `turned`, and `error`
with a warning where Reorient Design refused the turn; the design then
lies as modelled. A design modelled with Z up, or one without a Front
view along the axes, is not turned; the documents a design refers to are
never turned (its placements of them are in their own coordinates).
Where the design opened is not turned because the file does not tell its
up direction (no standard Front view, or one off the model axes) or
because the import was stopped before the turn, `upright` says so too:
`turned: false` and `error` (`the file keeps no standard Front view`,
`its Front view is not along the model axes`, `the import was stopped
before the design was turned`), `up` and `matrix` where the up direction
is known (without one, no `up` and the identity), and a warning that the
design lies as modelled and Reorient Design turns it. A design modelled
with Z up has no `upright`. How the file says it: `core/import/docs/f3d.md`,
*Units and up direction*.
