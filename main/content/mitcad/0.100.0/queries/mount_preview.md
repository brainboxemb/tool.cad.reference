{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "mount_preview",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/mount_preview.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/mount_preview.json)

Mount frames

## Upstream example (not replay-verified)

```json
{
  "base": "/project/designs",
  "path": "board.mitcad",
  "query": "mount_preview"
}
```

## Native reference text

Mount frames

| Query | Fields | Result |
|---|---|---|
| `mount_preview` | `insert_component`'s fields (`link`, `name`, `transform` taken, not used; `show_origins` taken, not used; `parameters` and `config` configure the part as the insert does, so that its frames, their cells and its shape follow the options); `looks` (true: also what its bodies show, [What a placed part shows](#what-a-placed-part-shows)); `sizes` (true: also `sizes`, the frames whose size a hole can choose, [Placing on a hole frame](#placing-on-a-hole-frame)); `modeled_threads` (a library's component: as the insert has it, [Modeled Threads](#modeled-threads-of-a-library-component)); `properties` (true: also `volume`, of its bodies together, mm³) | the part's `name` and `frames` (each `frame` in the part's coordinates, in those options; a grid's `system` and a foot's `systems`); with `mount` what the placement would do: `frame` (with `frame_choice`, why it was taken, when that was asked for: [The frame that fits](#the-frame-that-fits)), `kind`, `joint`, `target` (`occurrence`, `path`, `geometry`, `frame_override` and `name`: side `b`), `at` (where the frame goes, in the design), `placement` (rows, in the active component), `world` (4x4, in the design), `grid` (a foot's: `feature`, `occurrence`, `path`, `pitch`, `cells`, `cell`, `footprint`, `turns`, `covers`: its cells, `height`: the grid's free height (the number its value gives now) or null, `part_height`: how high the part reaches above its foot, its foot's `height` or measured, or null), `edge` (an edge placement, [Edge to edge](#edge-to-edge); null for any other), `zones` (a foot aimed at a grid, also when refused: [A foot's cells and the grid's zones](#a-foots-cells-and-the-grids-zones)), or `problems` with the refusal (a part too tall for the grid's `height` too); with `modeled_threads` `cosmetic_threads` and `cosmetic_threads_message`; nothing changes |

### Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `create_component` | `name` (optional; default the next `Component<n>`), `transform` (optional; default the identity), `activate` (default true), `policy` (optional: a preset name, built in (`hybrid`, `part`, `assembly`), stored by the project's design policy or the user's own, or an object of settings over the general defaults; the general defaults when left out; [Design policy](core.md#design-policy)) | `component`, `occurrence`, `name`; `placed_in`, `instead_of`, `placement_warning` when it went beside an active component that takes no components ([Design policy](core.md#design-policy)); `first` (true) when it is the only occurrence of the component it went into ([The first inserted occurrence grounded](#the-first-inserted-occurrence-grounded)) |
| `components_from_bodies` | `bodies` (body uids) | `components`, one per body: `feature` (its `component_from_bodies`), `component`, `name` |
| `activate_component` | `component` (uid or name; `C0` the root), `opening` (default false: one undo step; true: as the document opens, with no undo step and no new revision, see [Activating and renaming components](#activating-and-renaming-components)) | `component`; with `opening` also `previous`, the component that was active |
| `rename_component` | `component` (uid or name), `name` (unique); or `formula` instead of `name` (not both): a text formula the name follows ([Names by formulas](core.md#names-by-formulas)) | `renamed_body`: `uid`, `name` of the body renamed with it, or null (always null with `formula`); with `formula` also `name` |
| `ground_occurrence` | `occurrence`, `grounded` (default true; false frees it) | none |
| `set_occurrence_visible` | `occurrence`, and `visible` or `expression` (one of the two): `expression` is a condition the occurrence is shown while it holds (`Holes == 'Yes'`, `w > 40 mm`), `""` removes it ([Bindings](core.md#bindings-values-from-expressions)) | none; undo step `Hide Plate:1` / `Show Plate:1`, with `expression` `Show Board:1 When` |
| `set_occurrence_transform` | `occurrence`, `transform`, `capture` (default false: its own placement; true: a `capture_position` feature at the marker) | `feature`: the capture, or null |
| `fold_occurrence_move` | `feature` (a `move_occurrence` feature) | `deleted`: the Move; `occurrences`: each component it moved, `occurrence`, `name`, `transform` (its own placement now, rows); undo step `Keep as Placement: Move1` |
| `copy_occurrence` | `occurrence`, `transform` (optional; default where the copied one is in its parent) | `occurrence`, `name` |
| `paste_new` | `occurrence`, `transform` (optional; default where the copied one is in its parent) | `component`, `occurrence`, `name` |
| `delete_occurrence` | `occurrence` | `deleted`: features; `notices` for the cut-scope exclusions it dropped. What a joint that goes with it placed stays where it is, with what is joined to it, a move of it on the timeline taken into account ([What stays when a joint goes](#occurrences-and-placements-in-commands)) |
| `insert_component` | `path` (a design file) or `library` (a library's component: `id`, `url` (left out: any installed library of that id), `rev` (a tag or a commit; left out: the newest installed), `component`, `config` (the row to start from; left out: the design's default row), `standard` (the standard it is named by when its row names several); [Library parts](linked-designs.md#library-parts)), `link` (default true: linked, read only; false: a copy of its design with its history), `transform` (default at the origin), `name` (default, linked: the design's component name, else the file's name, [The names of linked components](linked-designs.md#the-names-of-linked-components); a copy: the file's name; a library's component: its designation), `base` (directory of relative paths), `mount` (placed by a mount frame instead of `transform`, [Mount frames](linked-designs.md#mount-frames)), `modeled_threads` (default false; a library's component: its threads modeled, [Modeled Threads](linked-designs.md#modeled-threads-of-a-library-component)), `parameters` (linked with options: {option: a number (mm or rad), `true`/`false` for a boolean option (1/0), a text option's text, or an expression of this design's parameters}; `{}` still makes a component whose options can be set later; [Options of inserted components](parameters.md#options-of-inserted-components)), `config` (with `path`, linked: a row of the design's configuration table, alone (as `parameters: {}`) or with `parameters`; an unknown row is refused with the rows; not with `library`, whose row is `library.config`), `parts` (chosen parts of a design file: `occurrences`, paths from the design's root, and `bodies`, uids of its root's bodies; [Linked parts of a design](linked-designs.md#linked-parts-of-a-design); with `"link": false` a copy of those parts, [Copy and Paste of bodies between designs](solid-features.md#paste_bodies)), `copy_into_project` (default false: a linked file outside the project copied into it first, [Linked designs from outside the project](linked-designs.md#linked-designs-from-outside-the-project)), `show_origins` (the new component's origin and joint origins shown; left out: hidden for a library's component, shown for a design file's), `ground_first` (default false; the application's interactive inserts: a free placement into an active component with no occurrences yet is grounded as the base, [The first inserted occurrence grounded](#the-first-inserted-occurrence-grounded)) | `component`, `occurrence`, `name`, `bodies` (the new component's), `frames` (its mount frames: `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `feature` (the joint origin), `occurrence`), `joint` and `joint_name` (a mount placement's, else null), `mount` (what the placement did, as `mount_preview` answers); for a component with options (`parameters` or `config`) also `moves`, `refused` and `reused`; a link to chosen parts also `parts` (`occurrences`, `bodies`, `names`, as [Linked parts of a design](linked-designs.md#linked-parts-of-a-design) gives them); with `copy_into_project` also `copied`; `first` (true) when it is a free placement into an active component that had no occurrences; `grounded` (`occurrence`, `name`) when `ground_first` grounded it; with `modeled_threads` `cosmetic_threads` (how many of its threads stay cosmetic) and, with any, `cosmetic_threads_message` |

## Gap: a threaded end in an ordinary body

`threads` of the `joints` query, `joint_gap`, `mount_preview` and
`insert_component` are as for two threaded ends. A body's side can have
these notes besides those of the table above:

| `note` | When |
|---|---|
| `diameter` | the hole or the round end has no thread, and its diameter no longer takes this one |
| `floor` | the end reaches the bottom of a hole that is not open at its far end |
| `out` | the gap is as large as the length of the end, so that it no longer goes in |

```json
{"kind": "rigid", "a": {"occurrence": "Nipple:1", "geometry": "F6"},
 "b": {"geometry": {"body": "F1.b0", "face": "F2:side0"},
       "frame_override": {"origin": [0, 0, 20], "z_axis": [0, 0, 1], "thread_end": true}},
 "flip": true, "gap": 2}
```

## Mount frames

  `standard` is one of the feature's; `size` (the ring's or the key's
  size) and `length` (a key's only) are optional. A part placed `at` any
  face of a groove, an edge of one or its frame `groove` is placed on that
  frame: a ring against the far wall, on the axis; a key on the keyway's
  bottom, x along the axis. Inserted with `link`, the options named are
  bound to the groove's own parameters (`"Size": "ring_size1"`), so the
  part follows the groove when the shaft changes; an option given in
  `parameters` stays as given, and a copy keeps the design's own values.
  Without `frame`, the frame made for the groove's standard is taken.
  `size` `by_diameter` ([Placing on a hole
  frame](#placing-on-a-hole-frame)) changes nothing there: the groove
  gives the size. A groove of another standard is refused in words, so is
  `flip`. A part without such a frame, and a groove without a standard
  (`custom`), are placed as on any other face. The plan (`mount_preview`,
  `insert_component`'s `mount`) gives `groove`: `feature`, `name`,
  `standard`, `size` and `length` (mm; null without that option), or null
  elsewhere; the preview shows the part in the groove's size.

  A number stays a number (in the file too, `[3, 2]`); an expression
  becomes a parameter of the joint origin (`cells_x`, `cells_y`,
  `pitch_x`, `height`, ...; unitless for the counts, mm for the pitch and
  the height) as its `offset` does, and the feature query and the file
  give its name. The values are read with the parameters at each
  recompute: cells and a footprint are whole numbers of 1 to 10000, a
  pitch and a height lengths above 0. A value that is not refuses the
  command (`mount: a grid's cells along x must be a whole number, got
  2.5: use floor(…) or round(…) for a whole number`, `mount: the height
  is a length above 0`) and, when a parameter change brings it in, fails
  the joint origin with that message. Everything that reads a frame
  takes the numbers its values give now: `mount_frames`, `mount_preview`
  and a placement on a grid (a grid that a parameter grows takes parts
  on its new cells, the parts on it keep theirs; a grid's `height` that
  a parameter lowers refuses the next part too tall for it, the parts on
  it stay), an inserted part's frames (the source's values with its row
  or options, written into its joint origins as numbers when they are
  made or read again) and the library's `mounts` and `library_check`
  (the design's parameters as saved).

`analysis_shape` with `{"shape": "mount_preview", ...}` and the same
fields gives the part's bodies where the placement puts them, in the
design's coordinates; without `mount` where `insert_component` without
`mount` and `transform` drops the part in, at the active component's
origin (Place Component's preview before a pick). `mount_frames` is class
`model`, `mount_preview` `file IO` (it reads the part as
`insert_component` does); with `library` (and no `path`, `base`,
`copy_into_project` or `parts`) both are `model`, as `insert_component`'s:
a library not installed is refused.

### Mount frames > Systems

- Placing a foot on a grid (`insert_component`, `mount_preview`) is
  refused only when the grid names a system, the foot names systems and
  none of them is the grid's: `This component is made for another grid
  system than the grid it is placed on.` A grid or a foot without a system
  keeps the pitch and footprint rule.

- The answers' frames (`mount_frames`, `insert_component`'s `frames`,
  `mount_preview`'s `frames`) give a grid's `system` and a foot's
  `systems` as the names they are now.

### Mount frames > Edge to edge

The plan (`mount_preview`, `insert_component`'s `mount`) gives `edge`:
`{"frame": "TopEdge", "feature", "occurrence", "path", "cell", "cells",
"shift", "start", "along", "across", "pitch"}` (the target's frame, its
cell along the edge from 0, the edge's cells, whole cells from the frame;
where the cells are, in the design: the first cell's centre at the
frame's height, the way along the edge, the way across the face into the
target from its front, and the pitch along the edge), `null` for any
other placement. A pick of the target's edge frame itself (its joint
origin, `{"occurrence", "geometry": "F12"}`, which lies in the side face)
places as a pick of that face, by that frame; without a `point`, on the
frame's own cell.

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

### Mount frames > A foot's cells and the grid's zones

A foot placed on a grid takes the cells the pick looks at: with
`at.toward` (the way towards the viewer) the click is moved along it onto
the grid's plane before its cell is worked out (and before the grid it is
over is chosen), so that a click through a hole, on a side face or on a
part already standing there takes the cell seen; without `toward`, or with
it along the plane, the click as it is. `mount_preview` of a foot aimed at
a grid gives `zones`, also when the placement is refused: `{"origin",
"x_axis", "y_axis", "z_axis" (the grid's frame in the design), "pitch",
"cells", "cell" (the first cell the footprint would cover, from 0),
"footprint" (as Rotate turns it), "taken" (the cells parts stand on),
"problem" (why it does not fit there: another pitch, another system, too
large, too tall, cells taken; `null` when it fits), "fits_system"}`; no
`zones` for any other placement.

## Placing on a hole frame

`at` names the hole's frame in one of these ways, for `insert_component` and
`mount_preview` alike:

| `at` | The frame |
|---|---|
| `frame`: its name, without `geometry` | the mount frame of that name of the occurrence's component or of one placed in it (the `mount_frames` query lists them); a `face`, `grid` or `foot` frame can be named so too, for a frame that goes on it |
| `geometry`: its joint origin (`"F9"`) | that frame; also the joint origin on a derived part's frame (`{"mount": "F7:mount(hole)"}`) |
| `geometry`: the hole's rim or round wall | the `hole` frame of the component at the end of the hole the pin goes in from (`toward`, the other end with `flip`), when one lies there within 0.01 mm with its z out of the hole; without one, the rim or the wall itself. A `shaft` frame only |

The answers of `insert_component` (in `mount`) and `mount_preview` have, when
known, `target.frame` (the name of the frame it goes on), `target.diameter`
(the hole's or the shaft's, mm), and `size`, or `size_problem` where
`by_hole` chose none. The preview's frames and shape are those of the size
chosen.

`mount_preview` with `"sizes": true` also answers `sizes`, so that a panel
knows whose size may follow the hole before one is picked: each frame whose
size a hole can choose, with `by` (`thread`: by the hole's thread, else by
its diameter; `diameter`: by the diameter alone) and `options`, the options
that set it (empty where only the rows do):

```json
{"query": "mount_preview", "library": {"id": "mitcad-parts", "component": "iso4762", "config": "M5x20"}, "sizes": true}
→ {"name": "Hexagon socket head cap screw", "frames": [...], "problems": [], "sizes": {"seat": {"by": "thread", "options": ["Size"]}}}
```

**Mount Component** ([a shaft into a
hole](#mount-component-a-shaft-into-a-hole)) takes a `hole` frame too: `hole`
with `geometry` its joint origin, or with `frame` its name instead of
`geometry`. The mount's record keeps the joint origin. A component held by
its `shaft` frame (no `shaft` given) whose hole's rim or wall is picked goes
on the hole's own frame when one lies at its mouth. The frame's `diameter` is
the hole's for the warnings; without one there is none, and a frame tells no
depth, so nothing is said of a blind hole.

### Placing on a hole frame > What a placed part shows

`mount_preview` with `"looks": true` also answers `looks`: what each body of
the part shows once it is inserted, for a picture of the part before it is in
the design (Place Component draws it so). One entry per body, in the order of
the bodies in the shape that `analysis_shape` `mount_preview` gives (the only
body itself, else a compound of them):

```json
{"query": "mount_preview", "library": {"id": "test-looks", "url": "...", "rev": "v1.0.0", "component": "brick"},
 "parameters": {"Finish": "'brass'"}, "looks": true}
```

```json
{"looks": [{"appearance": {"id": "finish_brass", "display_color": [0.2, 0.6, 0.2]},
            "faces": [{"appearance": {"id": "mark_paint", "display_color": [0.6, 0.2, 0.8]}, "faces": [2]}]}]}
```

- `appearance`: the body's, as the `appearances` query lists one (without
  `bodies`, `faces` and `features`), in the row and the values asked for;
  null for the default look. It is the appearance `insert_component` gives
  the body.

- `faces`: the appearances of the faces painted in the part's design, each
  with the faces' places among the body's faces, from 0.

- `grain`: the body's own grain direction in the part's design, a unit
  vector in the part's coordinates (as `frames`); left out without one. The
  placement turns it.

- An appearance of the part's own design keeps the id it has there: another
  library's may have the same id for another look, and the insert then gives
  it a free one (`finish_brass_2`). Its embedded images are in `images`, by
  the map (`base_color`, `normal`, ...) as base64, as `appearance_image`
  cannot give them yet. A library appearance is listed as this design shows
  it, without `images`.

## Threaded ends

- `mount_frames` lists a frame's `thread` evaluated: `side`, `designation`,
  `standard`, `major_diameter`, `pitch`, `length`, `shoulder` (null without
  one) or `rim`, and `gap` when it gives one; for an occurrence with the
  values of its row. `mount_preview` and `insert_component`'s `mount` give
  `threads` where two threaded ends meet, as `joint_gap` does; the
  placement is at the default gap.

## Modeled Threads of a library component

| Where | Field |
|---|---|
| `insert_component`, `replace_component` with `library` | `modeled_threads` (default false) |
| `set_component_parameters` | `modeled_threads` (true or false; left out: as it is), alone or with `parameters` and `config`, for every occurrence or for `occurrence` alone. One undo step |
| The answers of `set_component_parameters`, `library_parts`, the `configure` and `form` queries of a component or a library's component, `library_show`, `library_search`, `library_configure` | `threads`: whether the component has a thread, modeled or not (null: not known, a library whose index was written before it kept the threads). `modeled_threads`: the choice, false or true, or null where there is nothing to choose: no cosmetic thread in the row, or no library component |
| `mount_preview` and its `analysis_shape` with `library` | `modeled_threads` (default false): the bodies with their threads modeled, as the insert makes them |
| The answers of `insert_component`, `replace_component` and `mount_preview` with `modeled_threads`, and of `set_component_parameters`, `set_occurrence_parameters` and the `configure` and `form` queries of a component whose choice is on (the two queries without values to try) | `cosmetic_threads`: how many of its threads stay cosmetic all the same (0: all are modeled); with any, `cosmetic_threads_message`: that in words. Neither is there while the choice is off |

- **Before it is inserted**, `mount_preview` with `modeled_threads` says the
  same of the size asked for, and with `properties` the `volume` of its
  bodies, grooves cut:

  ```json
  {"query": "mount_preview", "library": {"id": "mitcad-parts", "component": "iso4762", "config": "M6x20"},
   "modeled_threads": true, "properties": true}
  ```

  A library whose rows change a shank and not its thread's size has one that
  stays cosmetic in every other row: `"cosmetic_threads": 1`.

## The frame that fits

A component with several mount frames, a press end and a threaded end, goes
in by the one that fits what was picked when the placement asks for it with
`frame_choice` `"fit"` instead of naming a `frame` (`insert_component` and
`mount_preview`; Place Component's Mount Frame *Automatic* asks so). Without
`frame` and `frame_choice` the first frame is used.

```json
{"query": "mount_preview", "library": {"id": "test-fittings", "component": "fitting", "config": "22 x 3/4"},
 "mount": {"frame_choice": "fit", "size": "by_hole",
           "at": {"occurrence": "Elbow:1", "geometry": {"body": "F1.b0", "edge": "E{F2:side0|F2:top}"}, "toward": [0, 0, 1]}}}
→ {"frame": "end_b", "frame_choice": {"by": "thread", "thread": "G 1", "diameter": 30.291,
   "place": {"body": "F1.b0", "edge": "E{F2:top|F3:hole0.wall}"}}, "size": {"config": "22 x 1", "…": "…"}, "…": "…"}
```

**The order.** What the target alone decides goes first, as without
`frame_choice`: a shaft groove's frame, the edge frames of [boards edge to
edge](#edge-to-edge), a foot on a grid or on a flat face. Then every frame
is compared with what the pick offers, and the first of these is taken:

## Pipe ends

- `mount_frames`, `mount_preview` and `insert_component` give a frame's
  `port` with the values of its row.

## Frames in flexible occurrences

The mount frames of what a flexible occurrence moves are where its joints
stand now, at every depth of nesting
([Flexible subassemblies](assemblies.md#flexible-subassemblies)):

- `insert_component` with `mount` and `mount_preview` place on them there.
  While a component is edited inside a flexible occurrence of it, a click's
  `point` and `toward`, and the answers' `at`, `world`, `zones` and `edge`,
  are where the design shows the picked component; `placement` stays the
  new occurrence's in the active component, whose own joints may stand
  elsewhere.

## Piping

- `build_piping_choices` with the fields of `build_piping`, or with
  `occurrence` and those of `build_piping_edit`: what can be chosen and
  what the choices come to; nothing changes and no library's design is
  read for it but the one placed on an ordinary body. `materials`;
  `joints` and `shapes` (`{"name", "possible"}`); `other_ends` (both, or
  empty when there is nothing to choose); `sizes`; `components`,
  `suppliers`, `standards` (a choice when there are several); `options`
  (`{"name", "values", "value"}`, in the order of the component's table,
  without those whose value follows from the others, such as the insertion
  depth of a reducer's small end); `connected_ends`; `choice` (the choices
  now, its `options` those given that hold) and `moved` (those that were not
  possible, `options` among them); a `component` in `by_hand` that does not
  fit the picked end stays in `choice` and is the first of `components`,
  before those that fit, with `picked` null and the reason in `problem` (one
  that is not in `by_hand` gives way to one that fits, as the panel goes on
  from end to end; one that other choices exclude is in `moved` and no
  longer in `by_hand`); `rotate` (`value`, its
  `step` and `fine` step, and `base`, where 0 is from the target's x axis
  about its z, radians); `depth` (`kind`: `gap`,
  `insertion_depth`, `root_gap`, `gasket`; `default`, `value`); `length`
  (`min`, `max`, `value`, `run`: it has a `to`, `from`: where along the
  target's z it counts from, and laid to an end that may be aside `aside`, mm
  off the axis, and `angles`, in its two joints); `allowed_angle` (`value` and
  `default`, for a pipe on a target); `modeled_threads` (on or off; null for a
  component without threads to model); `picked` (the component: `library`, `url`,
  `rev`, `component`, `name`, `access`, `config`, `shape`, `material`,
  `connected_end`, `options`: the values of all its options, `offered`: the
  version of its library that MitCad Cloud
  offers while the library is not on this computer, which
  `community_library_fetch` gets before it can be placed); `target` (`kind`: `end`, `round`, `flat`; an end as
  `build_piping_ends` gives it); `at` (the target's frame in the design);
  `insert` (the component as `mount_preview` and `insert_component` take
  it: `library`, `parameters`, `mount`; null when its library is not here);
  `problem` (why it cannot be placed, in words) and `notes`
  (`{"level", "message"}`: walls that differ as `warning`, a taper `R`
  thread in a parallel `G` one, which needs sealant, as `info`; only
  the warnings come in the `warnings` of the placing).
