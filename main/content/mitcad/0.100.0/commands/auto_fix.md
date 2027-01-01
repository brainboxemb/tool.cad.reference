{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "auto_fix",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/auto_fix.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/auto_fix.json)

Auto Fix

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/auto_fix.json)

## Native command JSON Schema

Picks again the references the features' warnings found again, and fits threads' faces. Result: warnings, fixed, changed, followed, left, fitted, choices, label, message. Its reference: model\_reference \{"command": "auto\_fix"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "auto_fix" ` | Yes |  |  |
| ` features ` | ` array ` of (` string `) | No | The features; every feature when left out or empty |  |
| ` shared ` | ` string ` | No | What a thread's fit does with a named parameter other places use too: change it (parameter) or give the dimension its own value (own); left out, such a fit is left and choices names it | enum: ` ["parameter", "own"] ` |


### Structure: ` features `

- ` Array item ` — ` string `: A feature; pattern: ` "^F(0\|[1-9][0-9]*)$" `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "auto_fix"
  },
  {
    "cmd": "auto_fix",
    "features": [
      "F3"
    ],
    "shared": "own"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Picks again the references the features' warnings found again, and fits threads' faces. Result: warnings, fixed, changed, followed, left, fitted, choices, label, message. Its reference: model_reference {\"command\": \"auto_fix\"}.",
  "examples": [
    {
      "cmd": "auto_fix"
    },
    {
      "cmd": "auto_fix",
      "features": [
        "F3"
      ],
      "shared": "own"
    }
  ],
  "properties": {
    "cmd": {
      "const": "auto_fix"
    },
    "features": {
      "description": "The features; every feature when left out or empty",
      "items": {
        "description": "A feature",
        "pattern": "^F(0|[1-9][0-9]*)$",
        "type": "string"
      },
      "type": "array"
    },
    "shared": {
      "description": "What a thread's fit does with a named parameter other places use too: change it (parameter) or give the dimension its own value (own); left out, such a fit is left and choices names it",
      "enum": [
        "parameter",
        "own"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "auto_fix",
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

Auto Fix

| Command | Fields | Result |
|---|---|---|
| `auto_fix` | `features`: uids (a selection, a timeline group's members); all features when left out or empty; `shared` (`parameter` or `own`): what a thread's fit does with a named parameter other places use | `warnings` (the reference problems and the thread fit warnings of those features before), `fixed` (those gone after), `changed` and `followed` (the features whose definitions changed; `followed` those not asked for), `left` (each problem left: `feature`, `name`, `message`, `advice`), `fitted` (each face fitted to its thread: `thread`, `name`, `face`, `diameter`, `needed`, `internal`, `source`, `source_name`, `parameter`, `named`, `old` and `new` expression, `others`, `message`), `choices` (the named parameters a fit left for a choice: `feature`, `parameter`, `others`), `filament_faces` (with every feature: the [filament changes at faces](printing.md#filament-changes-at-planes-and-faces) an edit renamed, written with the names found), `label` (the undo step's name, null when nothing changed) and `message`: `Auto Fix: 2 of 3 warnings fixed; Hole1: the body has no edge E{…}, pick it again` |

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

### Sketch commands > Mirror holds each point once

**Auto Fix** ([Auto Fix](core.md#auto-fix), `auto_fix` of the sketch,
`Auto Fix Sketch1`) offers and fixes it: the timeline's `auto_fix` counts
it. It rewrites each such mirror's Symmetries as `sketch.mirror` chooses
them (`mirror_holds::hold_once`): a Symmetry kept as it is keeps its id,
the others go, the new constraints come after the sketch's others. It is
taken only when the sketch solves with the document's values to the same
places and radii with the same degrees of freedom, no conflict and fewer
redundant constraints (`held_once` in
`core/model-commands/src/document/auto_fix.rs`); else the warning stays and Auto
Fix says `holding each point once would change the sketch's shape or
freedom, or leave the repeats`. It never removes a dimension, a fixed
point, projected geometry or a constraint other than such a mirror's
Symmetries, and has no command or button of its own.

#### Feature definitions > sweep > A profile that passes through itself

Along one arc alone, the faces at the two ends are `start(<region>)` and
`end(<region>)` (a pipe's `start` and `end`), as of every sweep. Designs
saved before each end had its own name call both pieces of the start,
`F3:start(<region>)#0` and `#1` (of the end where the profile lies at the
path's end). The faces carry those numbers too, as
`F3:was_start(<region>)#k` (`was_end`), and a reference by such a number
finds its face, edge or corner. It does so without a warning: MitCad gave
the face its new name, no sketch was changed. (A sketch edit that renames
another face of the edge or corner warns as it does everywhere.) Where a
sketch edit changed the profile's region and the sweep takes the new one
(`auto_fix`, or the profile picked again), the ends are named by the new
region, and the reference finds the
end that has its number by the likeness of the regions, as every renamed
face is found: with the warning of a sketch change, and `auto_fix` writes
the face's own name. Refer to the faces by `start` and `end`. Where the
start is several faces, their numbers begin after the former ones. Test:
`cli.sweep_former_end_names_after_edit`.

### Feature definitions > Fitting the face to the thread

A face whose diameter is too far from the thread's (the first warning
above) is fitted by changing what sets its diameter to the thread's crest
diameter: the minor diameter on a hole, the major diameter on a shaft.
The thread's evaluation finds what sets it
(`core/model/src/features/thread/fit.rs`) and keeps it with the result
(`thread_fits`, also in the result store); `auto_fix` and `add_feature`
with `fit_faces` change it (`core/model-commands/src/document/thread_fit.rs`).

- **A named parameter:** a dimension whose value is a parameter's name
  (`bore`) or whose expression uses one (`bore/2`, the parameter that
  carries most of it): when nothing else uses the parameter it is
  changed, its own expression keeping its form. When other places use it
  (other slots of the definitions, other parameters' expressions), the
  fit is not silent: `shared` `parameter` changes the parameter (the
  result says in how many other places it is used), `shared` `own` gives
  the dimension a value of its own in its place (a new dimension
  parameter where the slot named the parameter); without `shared` the
  fit is left, and `auto_fix`'s `choices` names the parameter.

- `add_feature` of a thread with `"fit_faces": true` (and `shared`) adds
  the thread and fits its faces in one undo step (`Add Thread1`); its
  result has `fitted` (as `auto_fix`'s) and `fit_left` (`face` and its
  `reason` or `choice`). The same in a preview (`fit_faces`, `shared`): it
  shows what moves with the face. A preview of a thread whose faces do
  not fit has `thread_fits`: each `face` (its name, for agents), `body`,
  `diameter`, `needed` (mm), `internal`, `fixable`, and `reason` (why
  not), `source` (the feature that sets it) or `choice` (`parameter`,
  `others`).

### Filament changes at print heights > Filament changes at planes and faces

- **Auto Fix**: a face an edit renamed is found again under its new name
  (as a feature's reference is), and the query's row says so
  (`found_as`); [`auto_fix`](core.md#auto-fix) of every feature (no `features`)
  writes the names found into the schedules, in its one undo step
  (`Auto Fix Filament Changes` when no feature changes), counted in its
  result's `filament_faces` and message (`the face of a filament change
  found again`).

## Design review

| Rule id | Level | What it checks |
|---|---|---|
| `failed-feature` | error | A feature's current failure. |
| `auto-fixable` | warning | References which the model found under another name and Auto Fix can write back. |
| `sketch-underconstrained` | warning | A solved sketch with degrees of freedom greater than zero. |
| `sketch-fixed-heavy` | warning | Ordinary sketch entities held by fixed flags; projected geometry and the sketch axes are excluded. |
| `fixed-placement` | warning | A primitive on a fixed plane, including its picked-geometry placement, or a sketch on a fixed construction plane. |
| `volatile-parent` | warning | A selected face, edge or vertex whose topological name refers to a fillet, chamfer, pattern or mirror. Merely modifying a body after a fillet is not enough. |
| `repeated-literal` | info | The same literal length in at least three independent feature-owned parameter slots within the scope. Angles, counts, raw coordinates, shared named parameters and computed expressions are excluded. |
| `unused-parameter` | info | A user parameter not referenced by feature slots, parameter expressions or limits, bindings or configurations. |
| `default-names` | info | A feature name still formed from its type's default base followed by digits. |
| `ungrouped-timeline` | info | A feature outside every timeline group. |
| `overhang` | warning | Unsupported area from the existing print-overhang query, using the assigned bed face or design -Z, at 45 degrees. |
| `thin-wall` | warning | Thin regions from the existing print-thickness query, with a minimum of two nozzle diameters. |
| `outside-build-volume` | warning | The existing build-volume query lists the body's current shown placement outside the printer bed, height or permitted area. |
| `min-gap` | warning | Two checked bodies on the same plate (or, without plates, in the design) are apart but closer than the design's `print_in_place_gap`, else 0.3 mm, as `print_min_gap` finds them; the target is the pair's first body. |
| `stray-bodies` | warning | A piece that a feature in the scope split off a body (a cut that leaves a body in several pieces gives the extra pieces new bodies) still has a default name while another piece of the same split was named. The target is the unnamed piece. Splits where no piece is named are left to the user's naming. |
| `no-bed-face` | warning | A checked body on a print plate whose piece has no usable print bed face, so the 3D print export orients it automatically. A body on its own plate item, or on none, is a piece of its own; bodies on a plate through an occurrence item print as assembled, are one piece that turns onto a bed face of any of its bodies, and are reported once, at their first checked body. |
| `no-print-profile` | warning | A plate whose checked bodies include one without an effective printer profile: its 3MF names a placeholder printer the slicer cannot slice with. The target is the plate's id. |
| `split-profile` | warning | A feature whose profile region references a sketch change found as several regions (the region was split) or as fewer regions than the feature selected (selected regions merged). The feature builds with the regions found and otherwise keeps only its region warning; `auto_fix` writes them into the definition. |
