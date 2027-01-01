{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_preview",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_preview.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_preview.json)

2D drafting: live previews of the running command \> \`drafting\_preview\`

## Native reference text

### `drafting_preview`

```json
{"query": "drafting_preview", "drawing": "D1", "at": [120, 40],
 "window": [[0, 0], [400, 300]], "pixel": 0.5}
```

- `drawing`, `sheet` (its paper space), `view` (a model space viewport
  of the sheet: the model space) as `drafting_view`; the preview is made
  only when the command line runs a command on that space and nothing
  else changed the design since its last input.
- `at`: the pointer, snapped (`drafting_snap`'s `point`), in the space's
  unit. At a `point` step it is the point; at a `distance` or `angle`
  step with a base point its distance or direction from the base; at an
  `entity` step (Trim, Extend, Fillet, Chamfer, Break, Lengthen, a
  dimension's object, …) the entity under it.
- `handle` (optional): the entity under the pointer for an `entity` step,
  as `drafting_pick` found it with the prompt's `types`; left out, the
  nearest entity of those types within the typed pick's reach of `at`.
- `window`, `pixel`, `view_height` (optional) as `drafting_view`: what
  the preview draws is drawn as the view draws it, in the space's
  coordinates; entities outside the window are counted, not drawn.
- Answer: `drawing`; `command` (the running command's id, or null);
  `ask` (what its step asks, as the prompt's `ask`, or null); `base` (the
  step's base point, or null: the view draws the rubber band from it to
  the pointer); `previewed` (whether the step was given the pointer:
  false where no command runs on the space, the command makes no preview,
  the step takes no pointer — a text, a number, an option, a selection —
  or a point modifier takes its points); `added`, `changed`, `removed`
  (handles); `draw` (the added and changed entities in their new form:
  `lines`, `fills`, `dots`, `texts` in one group as `drafting_selection`'s
  `highlight`; the view paints it in its preview color); `hide` (the
  changed and removed entities in their current form, in one group: the
  view paints over them as gone); `drawn` (how many entities the two
  groups drew, at most 10 000) and `more` (some were left out); `message`
  where the step refuses the pointer (nothing previewed: the refusal in
  words, as the command line would say it).
- **Commands without a preview**: those that act outside the drawing or
  ask the app to (Plot, Recover, Write Block, the clipboard's copies, the
  external references' Attach, Open, Edit and Close, the image and PDF
  attachments, U, Undo and Redo, the view commands); their steps answer
  `previewed` false (`CommandDef::previews`). A command whose step is
  slow to give again may give its own preview (`Command::preview`):
  Hatch finds only the pointer's area (not every area picked before
  again), and Leader, which draws its leader only at Enter, draws it
  through its points and the pointer.
- **A step that draws nothing yet** (Insert's point before its scale and
  rotation, a text's point before its height, rotation and text, a
  multiline text's box before its text) is followed by the next steps as
  Enter answers them, a text step without a default by the placeholder
  `Text`, until something is drawn: the block reference or the text is
  previewed where it would go. Steps that ask for a point, an entity or a
  selection are not followed.
- **What is no change**: an entity whose drawn form stays (only its
  reactors or the constraints that hold it changed, as a line a new
  dimension is tied to) is not in `changed`.
- The step's work is given again on the command's own copy of the drawing
  as it started (a copy shares the stores' chunks until they are edited),
  and only the chunks the step edited are compared with the design's: a
  large drawing costs the step's own work, never a walk of every entity.

Code: `core/drafting/src/command/line/preview.rs` (`CommandLine::preview_at`,
`Preview`), `core/drafting/src/command/registry.rs`
(`CommandDef::previews`), `render_entities` in
`core/drafting/src/render.rs`, the own previews in
`core/drafting/src/command/hatch_cmd.rs` and
`core/drafting/src/command/annotate.rs`,
`core/model-api/src/drafting_preview.rs`.
Tests: `core/drafting/src/command/preview_tests.rs`,
`core/model-tests/api/src/drafting_preview_5542_tests.rs`.


## 2D drafting: a dimension by clicking the line

- **`drafting_preview`**: `handle` at such a step is the object
  `drafting_snap` named (the step is given it as the click gives it). At
  any step that takes entities of some types (that step, and the
  dimensions' entity steps: `Object to dimension`, Angular's lines,
  Radius's and Arc Length's arcs, a base dimension) with an entity
  given, the answer has **`picked`** (the entity a click takes, after
  the types' choice of the nearest one under a dimension) and
  **`picked_draw`** (it drawn as `draw` is, a polyline's picked side
  alone): the view draws it in the hover color.
