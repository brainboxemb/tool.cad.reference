{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "drafting_selection",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/drafting_selection.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/drafting_selection.json)

2D drafting \> \`drafting\_selection\`

## Native reference text

### `drafting_selection`

```json
{"query": "drafting_selection", "drawing": "D1",
 "window": [[0, 0], [400, 300]], "pixel": 0.5}
```

- `drawing`, `sheet` as above. What is gone or can no longer be selected
  leaves the selection once after each change of the design (the
  selection is walked, not the space).
- Answer: `drawing`, `count`, `handles`, `previous`, `selecting`;
  `grips` (`handle`, `at`, `kind`: `end`, `mid`, `center`, `quadrant`,
  `vertex`, `control`, `insertion`, and a dimension's `definition` and
  `text`) when at most 100 entities are
  selected; with `window` and `pixel`, the `highlight` of the selected
  entities the window shows as `drafting_view` draws them (`lines`,
  `fills`, `bands`, `dots`, `texts`, in one group: the view paints it in
  its selection color; a wide polyline with the line along its middle
  too), how many it `drawn` (at most 10 000) and `more` when
  some were left out.

Code: `core/drafting/src/select.rs`, `core/drafting/src/grips.rs`,
`core/drafting/src/command/grip.rs`, `core/drafting/src/command/line/selecting.rs`,
`render_selected` in `core/drafting/src/render.rs`,
`core/model-api/src/drafting_select.rs`; the view:
`app/drawings/DrawingWorkspaceSelect.cpp`, the preference
`app/drawings/DraftSelectionRule.cpp`.
Tests: `core/drafting/src/select/tests.rs` (windows and crossings against
a scan of every entity, the click rules, cycling, previous, locked
layers, the highlight), `core/drafting/src/grips/tests.rs`,
`core/drafting/src/command/grip/tests.rs`,
`core/model-tests/api/src/drafting_select_4739_tests.rs`, the unit test
`draft_selection`, and the UI tests of
`tools/ui-scripts/drafting-selection.mitcad-ui`
(`tools/ui-drafting-selection-test.sh`, `app.ui-windows-drafting-selection`,
`app.ui-macos-drafting-selection`).


### 2D drafting > `drafting_pick`

- `window` (two opposite corners) and `pixel` (a length above 0), as in
  `drafting_selection`: the answer's `highlight` then draws the entity
  found.

### 2D drafting: live previews of the running command > `drafting_preview`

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
