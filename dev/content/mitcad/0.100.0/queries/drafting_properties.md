{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_properties",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_properties.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_properties.json)

2D drafting \> Layers, line types and the Properties palette \> \`drafting\_properties\`

## Native reference text

#### `drafting_properties`

```json
{"query": "drafting_properties", "drawing": "D1", "sheet": 0, "handles": ["2A"]}
```

- `count` (the entities found), `handles` (theirs, the handles not
  found in the space left out), `type` (their DXF type when they share
  one), and the properties they share, null where they differ: `layer`
  (its name), `color` with `color_name`, `linetype` (`ByLayer`,
  `ByBlock` or its name), `lineweight` with `lineweight_name`,
  `linetype_scale`, `transparency`; `locked` (one is on a locked
  layer).
- For one entity also `handle`, `drawn` (`rgb`, `linetype`,
  `lineweight_name` as drawn, by layer resolved) and `geometry`: rows
  of `key`, `label`, `kind` (`length`, `angle`, `sweep`, `area`,
  `number`, `point`, `text`), `value`, `shown` (in the drawing's
  formats, as it can be typed again) and `editable`. A line has `start`,
  `end`, `length` (editable along its direction), `angle`, `delta_x`,
  `delta_y`; a circle `center`, `radius`, `diameter`, `circumference`,
  `area`; an arc `center`, `radius`, `start_angle`, `end_angle`,
  `total_angle`, `arc_length`; an ellipse `center` and its radii; a
  point `at`; a polyline `vertices`, `width`, `length` and, closed,
  `area`; a construction line or ray `base`, `angle`; a text `text`,
  `at`, `height`, `rotation` (a multiline text also `width`); a block
  reference `at`, `rotation`, `scale_x`, `scale_y`.
- `selected`, `types`, `rows` (every type's own rows),
  `transparency_name` and plot styles: "The Properties palette by
  entity kind" below.

Code: `core/drafting/src/layers.rs`, `core/drafting/src/properties.rs`,
`core/model-api/src/drafting_layers.rs`, `app/drawings/DraftLayerList.cpp`,
`app/drawings/DrawingWorkspaceLayers.cpp`. Tests:
`core/drafting/src/layers/tests.rs` (by layer and by block resolution),
`core/drafting/src/properties/tests.rs`,
`core/model-tests/api/src/drafting_layers_4743_tests.rs`,
the UI test `tools/ui-scripts/drafting-layers.mitcad-ui`.


#### 2D drafting > Layers, line types and the Properties palette > `drafting_set_properties`

- `geometry` (entities of one type): their own values by key, each
  typed as the command line reads it (lengths in the drawing's unit,
  angles in its format, points `x,y`); the keys are those
  `drafting_properties` marks `editable` (every type's rows, the
  selection instead of `handles` and `plot_style`: "The Properties palette
  by entity kind" below).

## 2D drafting: defaults of new entities

The panel's Properties header serves the selection with two more parts:
`drafting_properties`' **`types`** each have a **`name`** too, the type
as Quick Select names it (`{"type": "LINE", "name": "Line", "count":
3}`), which its type filter shows; and the command line's **Select**
(`select`, the panel's Select Objects) asks *Select entities* (clicks,
windows, `ALL`, `P`, `W`, `C`) and makes them the selection on Enter
(`1 entity selected.`, `5 entities selected.`; Enter with nothing
picked is refused and the step stays). With a selection there it takes
that one at once (noun-verb), so the panel clears the selection
(`drafting_select` `clear`) before it starts Select. It makes no undo
step.
