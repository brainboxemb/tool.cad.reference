{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "mount_preview",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/mount_preview.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/mount_preview.json)

Mount frames

## Native reference text

Mount frames

| Query | Fields | Result |
|---|---|---|
| `mount_preview` | `insert_component`'s fields (`link`, `name`, `transform` taken, not used; `parameters` and `config` configure the part as the insert does, so that its frames, their cells and its shape follow the options) | the part's `name` and `frames` (each `frame` in the part's coordinates, in those options); with `mount` what the placement would do: `frame`, `kind`, `joint`, `target` (`occurrence`, `path`, `geometry`, `frame_override` and `name`: side `b`), `at` (where the frame goes, in the design), `placement` (rows, in the active component), `world` (4x4, in the design), `grid` (a foot's: `feature`, `occurrence`, `path`, `pitch`, `cells`, `cell`, `footprint`, `turns`, `covers`: its cells, `height`: the grid's free height (the number its value gives now) or null, `part_height`: how high the part reaches above its foot, its foot's `height` or measured, or null), or `problems` with the refusal (a part too tall for the grid's `height` too); nothing changes |

### Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `create_component` | `name` (optional), `transform` (optional), `activate` (default true), `policy` (optional: a preset name or settings, [Design policy](commands-2.md#design-policy)) | `component`, `occurrence`, `name`; `placed_in`, `instead_of`, `placement_warning` when it went beside an active component that takes no components ([Design policy](commands-2.md#design-policy)) |
| `components_from_bodies` | `bodies` | `components`: `feature`, `component`, `name` |
| `activate_component` | `component` (uid or name; `C0` the root), `opening` (default false: one undo step; true: as the document opens, mitcad#426, with no undo step and no new revision, so the document stays as modified as it was and nothing is recomputed; the application activates again the component a design read from a file stores as active, mitcad#1678, which checks it can still be active, and the root of an import) | `component`; with `opening` also `previous`, the component that was active |
| `rename_component` | `component`, `name` (unique); or `formula` instead of `name`: a text formula the name follows ([Names by formulas](#names-by-formulas-mitcad3861)) | `renamed_body`: `uid`, `name` of the body renamed with it, or null (always null with `formula`); with `formula` also `name` |
| `ground_occurrence` | `occurrence`, `grounded` (default true) | |
| `set_occurrence_flexible` | `occurrence`, `flexible` (default true) | `flexible`; its component's joints move in its parent for it alone, and its free parts are placed there by the parent's joints alone ([Flexible subassemblies](#flexible-subassemblies-mitcad1793)) |
| `set_occurrence_visible` | `occurrence`, `visible`, or `expression` (a condition; [Bindings](commands-2.md#bindings-values-from-expressions)) | |
| `set_occurrence_transform` | `occurrence`, `transform`, `capture` (default false) | `feature`: the capture, or null |
| `copy_occurrence` | `occurrence`, `transform` (optional) | `occurrence`, `name` |
| `paste_new` | `occurrence`, `transform` (optional) | `component`, `occurrence`, `name` |
| `delete_occurrence` | `occurrence` | `deleted`: features; `notices` for the cut-scope exclusions it dropped. What a joint that goes with it placed stays where it is (mitcad#1811), a move of it on the timeline taken into account |
| `insert_component` | `path` or `library` ([Component libraries](commands-2.md#library-parts)), `link` (default true), `transform`, `name`, `base` (directory of relative paths), `mount` (placed by a mount frame instead of `transform`, [Mount frames](commands-2.md#mount-frames)), `parameters` (linked with options, [Options of inserted components](commands-2.md#options-of-inserted-components)), `config` (with `path`, linked: a row of the design's configuration table, alone or with `parameters`; an unknown row is refused with the rows; not with `library`, whose row is `library.config`), `copy_into_project` (default false: a linked file outside the project copied into it first, [Linked designs from outside the project](commands-2.md#linked-designs-from-outside-the-project-mitcad1719)) | `component`, `occurrence`, `name`, `bodies` (the new component's), `frames` (its mount frames: `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `feature` (the joint origin), `occurrence`), `joint` and `joint_name` (a mount placement's, else null), `mount` (what the placement did, as `mount_preview` answers); with `parameters` also `moves` and `refused`; with `copy_into_project` also `copied` |
| `update_links` | `base` (optional) | `messages` |
| `reparent_occurrence` | `occurrence` (path from the root), `parent` (path; empty: the root), `with` (more paths of the same parent that go along, mitcad#1847) | see [Moving an occurrence to another parent](commands-2.md#moving-an-occurrence-to-another-parent) |

## Systems on mount frames and grid boards edge to edge

[Mount frames](commands-2.md#mount-frames) gain systems, and a placement
by `insert_component`'s `mount` (and `mount_preview`) can put a
component with a grid beside another by their edge frames
([docs/libraries.md](../../../docs/libraries.md#systems-of-mount-frames)).

- Placing a foot on a grid (`insert_component`, `mount_preview`) is
  refused only when the grid names a system, the foot names systems and
  none of them is the grid's: `This component is made for another grid
  system than the grid it is placed on.` A grid or a foot without a system
  keeps the pitch and footprint rule.

- The answers' frames (`mount_frames`, `insert_component`'s `frames`,
  `mount_preview`'s `frames`) give a grid's `system` and a foot's
  `systems` as the names they are now.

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

**A foot's cells and the grid's zones.** A foot placed on a grid takes the
cells the pick looks at: with `at.toward` (the way towards the viewer)
the click is moved along it onto the grid's plane before its cell is
worked out (and before the grid it is over is chosen), so that a click
through a hole, on a side face or on a part already standing there takes
the cell seen; without `toward`, or with it along the plane, the click as
before. `mount_preview` of a foot aimed at a grid gives `zones`, also
when the placement is refused: `{"origin", "x_axis", "y_axis", "z_axis"
(the grid's frame in the design), "pitch", "cells", "cell" (the first
cell the footprint would cover, from 0), "footprint" (as Rotate turns
it), "taken" (the cells parts stand on), "problem" (why it does not fit
there: another pitch, another system, too large, too tall, cells taken;
`null` when it fits), "fits_system"}`; no `zones` for any other
placement.

## Mount frames

  A number stays a number (in the file too, `[3, 2]`, as before); an
  expression becomes a parameter of the joint origin (`cells_x`,
  `cells_y`, `pitch_x`, `height`, ...; unitless for the counts, mm for
  the pitch and the height) as its `offset` does, and the feature query
  and the file give its name. The values are read with the parameters at
  each recompute: cells and a footprint are whole numbers of 1 to 10000,
  a pitch and a height lengths above 0. A value that is not refuses the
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
origin (mitcad#2868: Place Component's preview before a pick). `mount_frames` is class `model`, `mount_preview`
`file IO` (it reads the part as `insert_component` does); with `library` both are `model`, as `insert_component`'s (mitcad#2691).
