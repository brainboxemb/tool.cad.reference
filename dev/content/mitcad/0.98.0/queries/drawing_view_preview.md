{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "drawing_view_preview",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/drawing_view_preview.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/drawing_view_preview.json)

Previews of views being placed

## Native reference text

## Previews of views being placed

The `drawing_view_preview` query answers the view an
`add_drawing_view` command would add, worked out and placed exactly as the
command does it (the same code: its subject, direction or camera, frame,
explode, style, scale with `"fit"`, a projected view's side from `at`, a
section's plane, a detail's circle, an auxiliary view's edge, `on_grid`
and the alignment with its parent), without keeping anything: no view, no
undo step. The application draws it under the pointer while a view tool
places a view.

```json
{"query": "drawing_view_preview",
 "command": {"cmd": "add_drawing_view", "drawing": "D1", "type": "projected", "parent": 1,
             "at": [200, 120], "on_grid": true},
 "pixel": 0.25, "limit": 20000, "cached": false}
```

- `command`: the `add_drawing_view` command, with `at`; refused for any
  other command (`drawing_view_preview previews an add_drawing_view`) and
  as the command itself is refused (a cut sheet, a linked view's parent,
  nothing of the design shown, …).
- `pixel` (sheet mm, 0.2 when left out, above zero): the lines' points
  lie that close to their curves, points closer than it to the one kept
  before are merged, and a line inside one pixel is left out. `limit` (20
  000 when left out): past that many points the shortest lines are left
  out (`thinned`).
- `cached`: only from the projection cache; `{"uncached": true}` when the
  view (or a view it comes from) would need the kernel, which is not
  asked. The application asks so first, then without it in a job.

The answer: `drawing`, `sheet`, `view` (the id it would get), `type`,
`place` (its place, as the command would keep it), `scale` (sheet mm per
model mm), `box` (its box on the sheet, two corners), `lines` (its visible
edges and its cut faces' outlines, each a polyline of sheet points
relative to `place`; no hidden edges, no shading), `points`, `thinned`,
`offset` (its place before the grid and its line, less `at`), `motion`
(`free`; `along`, with `along` a unit direction on the sheet: kept in line
with its parent, it moves along the line through `place` only; `fixed`: a
revolved cross-section on its line), `grid` (the step its place was
snapped to, when it was), a projected view's `side`, and `projections` as
a drawing command's.

**Moved without asking again.** For another `at` with the same key (the
command's other fields; for a projected view the same `side`, for an
auxiliary view the same side of its edge) the view lands at
`at + offset`, on the grid of step `grid` through the sheet's origin when
the answer has one, then on the line through `place` along `along`
(`motion: along`) or at `place` (`fixed`): where `add_drawing_view` puts
it, with the same `lines` about its place. The projection's cache key has
no place in it, so asking again at another point, and the command after
the preview, project nothing again (the projections say `cached`).
Nothing of the sheet is shaded for a preview: shading is no part of a
projection's key.

Code: `core/model-api/src/drawing_view_preview.rs` (`view_preview_json`,
`preview_lines`), `core/model-api/src/drawings.rs` (`define_added_view`,
which `add_drawing_view` uses too; `preview_added_view`, `AddedMotion`).
Tests: `model-tests/drawing-views` `view_preview_5931_tests.rs` (a base
view at 1:2 along another direction and one fitted, a projected view
above its parent, a section at 2:1, a detail at 3:1, an auxiliary view:
each where and as large as the command then places it; moved from one
answer to another point on the grid, where the command places it, with
nothing projected again; the cache-only answer, the limit, the
refusals).


## Snap to Grid for a new view's place and a viewing arrow

[`drawing_snap`](#drawing_snap) answers two more commands, so that the
application shows where a click or a drag lands before it runs the
command:

- **A new view's placing click**: an `add_drawing_view` with its `at`
  (Base View, Flat Pattern View, a projected, an auxiliary, a section or
  a detail view). The view is worked out exactly as the command works it
  out (the same function, `define_added_view`, which the
  `drawing_view_preview` query shares), with `on_grid` unless `free`,
  and nothing is stored. Answer: `place` (the view's place: on the
  sheet's grid while the drawing's Snap to Grid is on, an aligned view's
  along its parent only, in line with it), `box` (`[[x0, y0], [x1, y1]]`,
  its box on the sheet as the drawing's `box` then has it), `at` (the
  box's middle), `snapped` (whether the grid took part; false while Snap
  to Grid is off, with `free` and for a revolved cross-section, which
  stays on its line) and, when snapped, `grid` (the step, mm). The
  command with the same fields and `"on_grid": true` stores the view at
  that `place` with that `box`. The view is projected as the command
  projects it; the projection is kept in the drawing's projection cache,
  so the click's command reuses it. A command without `at` is refused
  (*drawing_snap snaps a placing click: the command has no `at`*), and so
  is anything the command itself refuses.
