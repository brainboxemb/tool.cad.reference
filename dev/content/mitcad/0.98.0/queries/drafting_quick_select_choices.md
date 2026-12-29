{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "drafting_quick_select_choices",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/drafting_quick_select_choices.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/drafting_quick_select_choices.json)

2D drafting: the Quick Select and Image Adjust dialogs \> \`drafting\_quick\_select\_choices\` query

## Native reference text

### `drafting_quick_select_choices` query

```json
{"query": "drafting_quick_select_choices", "drawing": "D1",
 "scope": "space", "type": "CIRCLE", "property": "layer"}
```

- `drawing`, `sheet` (its paper space; left out, the model space) as
  `drafting_select`; `scope` (`space`, the default, or `selection`),
  `type` (a DXF type; left out or `multiple`, every type) and `property`
  (left out, or one the type has not: the type's first) as Quick
  Select's `filter` has them.
- Answer: `drawing`; `selected` (how many entities are selected in the
  space: *Current Selection* is offered when there are some); `scope`;
  `types` (the object types of the space or the selection, each `type`
  and `name` as the Properties palette names it); `type` (the type
  chosen, null for every type); `properties` (`id`, `label`: the common
  ones, the type's name or style, its own values); `property` (the one
  chosen); `operators` (`id`, `label`: those that compare it); `values`
  (the texts the value can be chosen from, each as Quick Select reads it:
  the drawing's layers; `ByLayer`, `ByBlock` and the line types; the
  line weights `ByLayer`, `ByBlock`, `Default` and the standard weights
  in millimeters; the colors `ByLayer`, `ByBlock`, the standard colors by
  name and the other colors the entities of the type there have; a
  transparency's `ByLayer` and `ByBlock`; a block reference's blocks, a
  hatch's patterns, an image's files; the type's styles; empty where the
  value is typed: numbers, texts, points, more than 1 000 values).
- It changes nothing and makes no undo step.

Code: `core/drafting/src/quick_select/choices.rs` (`values`),
`core/drafting/src/quick_select.rs` (`Filter::append`),
`core/drafting/src/command/registry.rs` (`Registry::find`, the dash),
`core/model-api/src/drafting_qselect_choices.rs`,
`core/model-api/src/drafting_select.rs`, the app's dialogs
`app/drawings/DraftQuickSelectDialog.cpp`,
`app/drawings/DraftImageAdjustDialog.cpp` and
`app/drawings/DrawingWorkspaceSelectDialogs.cpp`. Tests:
`core/drafting/src/quick_select/choices_tests.rs`,
`core/model-tests/api/src/drafting_dialogs_5453_tests.rs` and the UI test
`tools/ui-drafting-dialogs-test.sh`.


## 2D drafting: the Quick Select and Image Adjust dialogs

The Drawing workspace offers Quick Select and Image Adjust as dialogs
too (app/COMMANDS.md "2D drafting: the Quick Select and Image Adjust
dialogs"); they run the same commands as the command line's `qselect`,
`imageadjust` and `pdfadjust`:

- **Quick Select** asks `drafting_quick_select_choices` (below) for what
  each choice offers and selects with `drafting_select` `how` `filter`.
  Its *Append to current selection* is the filter's **`append`**: `true`
  adds what `apply` `include` or `exclude` finds to the selection instead
  of replacing it (`apply` `append` stays `include` with it).
