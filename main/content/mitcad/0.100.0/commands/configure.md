{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "configure",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/configure.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/configure.json)

Configurations: options, rows and rules \> Commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/configure.json)

## Native command JSON Schema

Chooses option values, with the rules' cascade. Result: changed, moves, row (or null), refused (null, or the rule that refused the change: nothing changed). Its reference: model\_reference \{"command": "configure"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "configure" ` | Yes |  |  |
| ` values ` | ` object ` | Yes | Values by option: a number (mm or radians), an expression, or a text parameter's text |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "configure",
    "values": {
      "Length": "800 mm"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Chooses option values, with the rules' cascade. Result: changed, moves, row (or null), refused (null, or the rule that refused the change: nothing changed). Its reference: model_reference {\"command\": \"configure\"}.",
  "examples": [
    {
      "cmd": "configure",
      "values": {
        "Length": "800 mm"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "configure"
    },
    "values": {
      "additionalProperties": {
        "type": [
          "number",
          "string"
        ]
      },
      "description": "Values by option: a number (mm or radians), an expression, or a text parameter's text",
      "minProperties": 1,
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "values"
  ],
  "title": "configure",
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

Configurations: options, rows and rules > Commands and queries

| Command | Fields | Result |
|---|---|---|
| `configure` | `values` ({option: value}, any of the options and published parameters; a value is a text option's text, a number in mm or rad, a constant expression, `true`/`false` for 1/0, or `null`: the parameter's formula back, [Typed parameters and parameter forms](#typed-parameters-and-parameter-forms)) | `changed`, `moves`, `row` (the combination's row or null), `refused` (null, or `{"rule", "message", "text"}` when the cascade cannot repair the change: then nothing changed), `warnings` (the `warn` actions that hold); undo step `Configure Color = Black` (`Configure Color = Black, Length = 800 mm` for more). Refused without values |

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

### Configurations: options, rows and rules > The table

`configurations` in the design file (left out when empty) and in
`set_configurations`:

- **The row of a combination.** The row whose option values the
  parameters have (all its values in a table without options) is the
  combination's row; it gives the designation, the part number and the
  supplier URL. Where no row sets an option (a board's rows C16 and C24
  beside its length, the option a part cut to length has or is read with),
  the row is the one chosen by its name, while the parameters have the
  values it sets, if any. Any other combination of an open
  table takes the library's designation pattern with the option values in
  braces (`ISO 4762 M{Size}x{Length}`: a text option's text, a number
  option's number in its unit without the unit, `16`), as BUILD writes `{L}`. A closed
  table refuses a combination that is no row, and a command that chooses
  its options (`configure`, `set_parameter` of an option, the cascade)
  also sets the row's other `parameters`, except those the command sets
  itself.

### Configurations: options, rows and rules > Open options of a closed table

- `library_show` gives `open`, and its `selectors` and `selector_values`
  (for the pickers that choose by rows) leave the open options out; the
  pickers offer them beside the rows (app/COMMANDS.md, "Options of
  library components"). The `configure` query with `component` gives
  `open`.

### Configurations: options, rows and rules > Rules

- **Actions**:
  - `{"option": "Length", "values": [...]}` allows only these values, and
    `{"option": "Color", "exclude": [...]}` not these (expressions in the
    option's unit; a text option's are texts);
  - `{"option": "Length", "min": "…", "max": "…", "step": "…"}` restricts
    a number option's range (any of the three; expressions in its unit;
    they may be given with `values` or `exclude` in one action);
  - `{"require": "<condition>", "message": "…"}` and `{"forbid":
    "<message>"}` reject the combination;
  - `{"warn": "<message>"}` allows it with a warning: `warnings` of
    `configure` (the command and the query) and of the `form` query
    (docs/configurations.md);
  - `{"in_table": "Made", "columns": {"Color": "Color"}}` requires
    the combination to be a row of a table: [Configurations and
    tables](#configurations-and-tables).

**Rule problems:** a rule without a name, two rules of one name, an
action of no kind or of two (`values` with `require`), an option that is
not an option of the table, a range action on a text option, a step
that is not positive, an expression that does not parse or evaluate. An
empty intersection depends on the values: it is a broken rule (the
`configure` query's `problems`, a refusal), not a problem of the table.

### Configurations: options, rows and rules > The cascade

After every change of parameters (`set_parameter`, `apply_configuration`,
`configure`, the parameters CSV import, `set_configurations`, a table
edit, and so MCP and the CLI, which send those commands), the model goes
through the options in order:

1. An option keeps its value when it is allowed.

2. Otherwise it **moves**: a number with a range to the nearest allowed
   value by the step rule of [Parameter limits](#parameter-limits); a list
   to the nearest listed value (a number), else to the default row's value
   when it is allowed, else to the first allowed value; a single allowed
   value is chosen by itself.

3. An option the change itself set, an option before the first of those
   (only the later options move; all may when the change set no option),
   and a driven option, is never moved.

When every rule then holds, the change and the moves are **one undo
step**, and the answer lists the moves: `moves`, a list of `option`,
`from` and `to` (the values as text, `1500 mm`, `Black`),
`from_expression`, `to_expression` and `rule` (the rule that moved it),
and `text` (`Length 1500 mm → 1000 mm: Black is short`). When a rule that
held before the change is broken after it (a `require`, a `forbid`, a
restriction of an option the change set or of a driven one, a closed
table's combination that is no row), the change is **refused** with the
rule's name and message (`the rule Black is short: does not allow Length
= 1500 mm`, `the rule No red XL: Red is not made in XL`, `Only these
rows: Size M6 and Length 99 is no row`), and nothing changes. A rule
already broken before the change (a file opened so, a table just edited)
does not refuse it: the `configure` query reports it.

### Configurations: options, rows and rules > Commands and queries

A **value** in `configure` and in the `configure` query is a text
option's text (`"Black"`), or for a number option a number in mm or rad
(as `set_parameter`'s `value`) or a constant expression (`"800 mm"`);
`configure` writes the constant (`'Black'`, `800 mm`). An expression with
parameter references, a driven option and a parameter that is no option
are refused. `null` is for the command only: the query refuses it.

| Query | Fields | Result |
|---|---|---|
| `configurations` | `rules` (optional: rules to check in place of the table's; the answer is the table's with them, and nothing changes) | `configurations` (the table or null), `selector_values` ({option: the rows' values as texts in natural order: `M2.5`, `M3`, `M10`}), `current` (the row the parameters have, or null), `problems`, `rule_problems` (each rule problem with its place, [Rules](#rules)) |
| `configure` | the design's own options: `values` (optional: values to try, as `configure`'s, without `null`); an inserted component's: `component` with optional `parameters` and `config`; a library's component before it is inserted: `library` with `values` ([Options of inserted components](#options-of-inserted-components)) | the design's: `options` (each option in order, after the cascade of `values`: `name`, `kind` (`number` or `text`), `unit`, `value` (mm or rad, or the text), `text`, `expression`, `driven`, `domain`, `allowed`, `restricted_by` (the rules that narrow it)), `row` (the combination's row, or null), `rows_by_options` (true when the options' values choose the row: a closed table whose rows each give its options, but for open ones, a combination of their own; the Configuration bar then shows the row instead of a chooser), `designation_values` ({option: text} as a designation pattern takes them), `moves`, `refused` (as `configure`'s), `problems`, `warnings`. Nothing changes |
| `check_rules` | `limit` (optional, default 100000) | the report below |

The `configure` query takes one of its three forms: `library` with
`component` or `parameters` is refused, `component` with `values` too
(its values to try are `parameters`), and `config` without `component`
(the design's own rows are applied with `apply_configuration`).

Tests: `core/model-tests/api/src/configurations_tests.rs` (`values` on
numbers and texts with save, load, undo, renames and the CSV; the
`configure` query on list, range and driven options; `configure`; open
and closed tables; an old table opened and written new; the design
note's rules and moves, opposite rules, an empty intersection, refusals
of `set_parameter`, driven options and the CSV, renames and deletes,
Check Rules), `expr::limits::tests` (snapping to the allowed values),
`library::tests` (the designation of a combination that is no row),
`core/model-tests/links/src/library_tests.rs` (old tables through
`set_configurations` and library parts).

### Configurations: options, rows and rules > Configurations and tables

- The domain is the column's distinct non-empty cells, in the table's
  order (`values_value`, `values_text` and the `configure` query's
  `domain` list them). A text option takes a text column; a number option
  a number column of its dimension (an `in` column gives `0.25 in`, the
  cell kept exact) or a unitless one, whose numbers are in the option's
  unit (`16` in an option in mm is `16 mm`). Another kind is a problem
  (`Screws.Size is a text column, and option Length is a number`).

## Options of inserted components

- **The rows of a closed table** (**Only these rows**; not its open
  options). An option in `parameters` chooses the row as the row's name in
  `config` does: the row sets its other parameters too (a pin's Size
  brings its diameter and length), at the insert, at a later change and
  when a bound value changes. Without `config` the values may name only
  some of the options: when one row alone has them, it gives the others
  (listed in `moves`).
  - Refused in words, with nothing changed: values that no row has
    together (`Pin: no row of its table has Size M9 (its rows have M6, M8,
    M10)`, `… has Length 40 mm with Size M6 (its rows have 20 mm there)`),
    and a value of a parameter that the row sets otherwise, given with the
    option (`D 7 mm does not go with Size M8: that row has D 8 mm`). The
    `configure` and `form` queries refuse neither: they answer the values
    moved to a row, with the `moves`.
  - A change to another row, by its option or its `config`, lets go of the
    component's own constants that go with a row: the parameters the row
    sets, and with `config` also the options. A value given in the same
    command, one bound to this design's parameters, an open option and the
    cut length stay. A `config` that an option bound to this design's
    parameters does not allow is refused (`Size follows a parameter of this
    design, so the row M6 cannot be chosen: …`).
  - A parameter that the row sets may still be given a value of its own in
    a command without an option of the rows.

**What options add to other commands and queries.** These are described
in their own entries; with options they take or give (`insert_component`'s `parameters`, `config`, `moves`, `refused` and `reused`: [Component commands and queries](assemblies.md#component-commands-and-queries)):

| Elsewhere | With options |
|---|---|
| `update_library_parts` | a part with options: its `rev` and `config` as for other parts, which can be in the same command; `changes` |
| `build_place` | `part.parameters` ({option: expression}) beside `part.config`; the command's own `parameters` win for a name in both, and the cut length is `length`'s ([BUILD's commands](build.md#commands)) |
| `form` | with `component` (or `occurrence`): the source's form in the component's values, a bound field `driven` with `bound` and `parameter`; `parameters`, `config`, `row`, `designation`, `error`, `variants`. With `library` and `values` (as `insert_component`'s `parameters`): the form before it is inserted, with `moves`, `refused`, `library`, `rev`, `component`; nothing changes |
| `components` | `has_options` ([Which components have options](#which-components-have-options)); a component whose source keeps values per occurrence: `per_occurrence` ({parameter: text}); one with variants: `variants` (`name`, the Browser entry's; `components`, the family in the design's order) |
| `library_parts`, `parts_list` | a component with options has `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's). `parts_list` counts components with options in one row by source, values (per-occurrence ones left out) and designation |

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

With `library` (as `insert_component`'s) and `values` (to try), the
`configure` query answers as `library_configure` does, read from the
library on this computer; nothing changes.

**Library commands** (`core/vcs/src/library/api.rs`, [Library
commands](linked-designs.md#library-commands)):

| Command | Fields | Result |
|---|---|---|
| `library_show`, `library_build_candidates` | | a component whose design has options also has `options` (as the `configure` query's, in its default row): a chooser per option for the pickers |
| `library_configure` | `url` or `id`, `rev` (default the newest version), `component`, `config` (default the default row), `values` ({option: a text option's text, a number in mm or rad, or a constant expression}) | the `configure` answer on the component's design with the values tried, and `designation`, `component`, `library`, `rev`: what Insert from Library and the BUILD pickers show before inserting. A value tried is not moved; one that breaks a rule is `refused`, and the later options move |

Tests: `core/model-tests/links/src/component_options_tests.rs` (library
parts bound and constant, the cascade's moves, a bound value that breaks
a rule, two components of one source, the parts list's designation, the
`configure` query, a linked design with options),
`core/model-tests/links/src/insert_row_options_6281_tests.rs` (a closed
table's row by its name and by its option: the same box, volume and
designation, inserted and changed; the refusals; a bound option),
`core/model-tests/build-frames/src/options_tests.rs` (a BUILD part's cut
length through `parameters`) and
`core/model-tests/build-frames/src/row_options_6281_tests.rs` (the same
for `build_place`, `build_edit` and a member by two points).

### Options of inserted components > Which components have options

The `components` query gives `"has_options": true` on a component with
options to change: a library part or a linked design inserted with
options (a derived part made with `parameters`, a BUILD part, or a
design linked with its components and options) whose source design has a
published parameter (a field of its `form`) or a configuration option.
Left out on any other component: one inserted without options, a linked
design whose source has neither, a component of the design's own and the
design itself. These are the components whose `form` query (with
`component`) has fields or whose `configure` query (with `component`)
lists options; the app shows the Browser's gear on their rows only
(docs/ui-conventions.md, "A configurable component's gear"). The source
is read as the design keeps it and nothing is configured: a component
whose values its source cannot be made in still has its options, and its
card says what is wrong.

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

Code: `Document::component_has_options`, `design_has_options` and
`Document::linked_library_options` in
`core/model/src/document/component_options.rs`, the record in
`Document::insert_library_reusing` and `update_library_parts`
(`library_parts.rs`). Tests: `core/model-tests/links`
(`component_options_tests.rs`,
`a_library_part_inserted_unchanged_keeps_its_options_5555`: the board
inserted without `parameters`, its `configure` answer, a change of its
length, and a copy; `library_names_7601_tests.rs`: a screw's name, record,
body and parts list after each change of its size, by `parameters`, by
`config` and by a parameter of the design).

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

### A design linked with its components > Options of a linked tree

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

- **Queries.** The `components` query gives the linked component of a
  tree `link_options`: `config`, `parameters`, `row` (the row its values
  match, null when none), `closed` (whether the source's rows are its only
  combinations; an open table's rows are presets) and `error`; null for a
  tree without options. A design file without components linked with
  options gives the same `link_options` when it was linked in a row or its
  source has rows ([Rows of a design without
  components](assemblies.md#rows-of-a-design-without-components)).
  `configure` with `component` (and an optional `config` to try),
  `library_parts`' and `parts_list`'s `options` give its options as a
  derived part's (`part` its base feature). `link_parts` gives a file's
  `rows` and `default_row`. `links` gives it `options` true.

### Component libraries > Configuration tables

A design's table of sizes and options (`configurations` in the design
file, left out when empty) is described in
[Configurations](parameters.md#configurations-options-rows-and-rules):
its options, open and closed tables, rows, rules, the cascade, the
`configure` command and query and `check_rules`. A library's design is
inserted in one of its rows (`config` below). A design file whose table
has `selectors` opens as a closed table whose options are text parameters
made from the selectors.

### Component libraries > Library parts

| Query | Fields | Result |
|---|---|---|
| `library_parts` | none | `parts`: per library component of the design, `component`, `name`, `linked`, `occurrences`, `library` (as recorded), `version` (`v1.0.0 (3f9a2c1)`); a component with options adds `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's). Each BUILD source is an entry too ([Sources](build.md#sources)): `source`, `component` (null), `name`, `library` (the record: `library`, `url`, `rev`, `component`, `label`, ...), `url`, `rev`, `label`, `designation` (the pattern), `build`, `supplier`, `part_number`, `supplier_url`, `config` (null), `version` and `uses` (the derived parts) |
| `installed_libraries` | none, or any of `search` (words: each is in the component's name, id or category or its library's name or id, in any case), `library` (id or name), `category`, `offset`, `limit` (default 50), `detail` | `libraries`: each library on this computer at its newest version, never fetched: `id`, `name`, `url`, `rev`, `label`, `license`, `access` ([Libraries for subscribers](#libraries-for-subscribers)). Without fields each has `component_count` and `categories` (`{category: number of components}`), no components. With any field, the libraries that have some of the components asked for, each with those `components` (`id`, `name`, `category`, `configurable`; with `detail` true also `options`, `published`, `rows`, `default_row`, `threads`). `total`: all the components that match; `offset`; `hint`: how to ask for more, in words |

### Component libraries > Parts cut to length

A library component cut to length (its manifest's `build.length`,
`docs/libraries.md`) has its length as an option of its design's
configuration table (the parts library writes it so from 2.12.0 on). A
version without it (2.11.0 and older: a rod or profile with no table, a
timber board or steel tube with a closed table of sizes without the
length) is read with the length an option all the same, as the later
versions write it:

- `library_show` (the component's `configurations` and `options`),
  `library_configure` (its options, the `designation` with the length:
  `Spindle TR8x1.5 L=360`), the `installed_libraries` resolver, the
  model's `library_part_configure`, and an inserted component's source
  (`LibrarySourceDef::state`: its derived part, the `configure` query of
  Edit Options, `component_has_options`, the parts list's designation)
  read it this way. A design with the option, a part not cut to length
  and the design file itself are unchanged.

## Modeled Threads of a library component

| Where | Field |
|---|---|
| `insert_component`, `replace_component` with `library` | `modeled_threads` (default false) |
| `set_component_parameters` | `modeled_threads` (true or false; left out: as it is), alone or with `parameters` and `config`, for every occurrence or for `occurrence` alone. One undo step |
| The answers of `set_component_parameters`, `library_parts`, the `configure` and `form` queries of a component or a library's component, `library_show`, `library_search`, `library_configure` | `threads`: whether the component has a thread, modeled or not (null: not known, a library whose index was written before it kept the threads). `modeled_threads`: the choice, false or true, or null where there is nothing to choose: no cosmetic thread in the row, or no library component |
| `mount_preview` and its `analysis_shape` with `library` | `modeled_threads` (default false): the bodies with their threads modeled, as the insert makes them |
| The answers of `insert_component`, `replace_component` and `mount_preview` with `modeled_threads`, and of `set_component_parameters`, `set_occurrence_parameters` and the `configure` and `form` queries of a component whose choice is on (the two queries without values to try) | `cosmetic_threads`: how many of its threads stay cosmetic all the same (0: all are modeled); with any, `cosmetic_threads_message`: that in words. Neither is there while the choice is off |
