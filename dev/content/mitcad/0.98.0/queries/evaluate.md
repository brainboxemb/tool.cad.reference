{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "evaluate",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/evaluate.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/evaluate.json)

Queries

## Upstream example (not replay-verified)

```json
{
  "expression": "width / 2 + 5 mm",
  "query": "evaluate"
}
```

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `evaluate` | `expression`, `kind`: `length` (default), `angle` or `unitless`; `parameter` (optional, [Parameter limits](parameters.md#parameter-limits)) | `value` (mm or rad), `text` (in the document's unit, `"40 mm"`), `references` (parameter names used), `expression` (with decimal points: `"d1 * 1,5"` gives `"d1 * 1.5"`); with `parameter` also `limited`, `limited_value`, `limited_text` |

## Values

- An expression in a length slot reads its bare numbers in the document's
  length unit, as `evaluate` reads them: in a design in
  inches `"0.875"` is 22.225 mm, for a new parameter and for the slot's own
  one alike. A slot's own length parameter made in another length unit
  (while the document had another one) takes the document's unit
  with a new expression, so `"0.25 * 2"` typed into a dimension made in
  millimetres is 12.7 mm, not 0.5 mm; a number keeps its unit, and a
  parameter a slot names by name is never changed. JSON numbers stay
  millimetres in every design: a client that takes lengths in the
  design's unit converts them, or writes them as texts (`"0.875"`,
  `"0.875 in"`); positions (`corner`, `center`, `at`) take numbers only.
  Tests: `inch_entry_tests` (core/model-tests/api).

### Values > Refused expressions in words

- **While it is typed.** `formula_help`'s `error` is in the same words
  ([Formula assistance](parameters.md#formula-assistance)). The `evaluate`
  query's refusal of an expression (a value field's check) is in the same
  form as a command's.

## Queries

- `evaluate` reads the expression as a value slot of that kind does: a
  bare number takes the document's unit of the kind (`"90"` as an angle
  is 90 degrees); a result of the wrong dimensions, a syntax error or an
  unknown name rejects the query with the reason.

# Parameters, configurations and properties

The commands that add, change, rename and delete parameters and their
groups (`add_parameter`, `set_parameter`, `add_parameter_group`, …) and
the `parameters`, `parameter_groups`, `form` and `evaluate` queries are in
[Timeline and parameters](core.md#timeline-and-parameters) and
[Values](core.md#values); this file describes what their fields mean
(limits, allowed values, text parameters, groups) and the commands and
queries of tables, configurations, component options and properties.

### Parameters > Parameter limits

**Elsewhere.** The `document` query lists the parameters a limit changed in
`limited_parameters` (`name`, `limited`, `text`, `unclamped_text`,
`message`; left out when there are none). The `sketch` query's dimensions
have `limited` and `limit_message` when their parameter's value is
limited. The `evaluate` query with `"parameter": "Width"` evaluates the
expression as that parameter's new expression, in its unit, and adds
`limited`, `limited_value` (mm or rad) and `limited_text`; for a strict
parameter a result outside its limits rejects the query with the reason,
so a client can say at once that a typed value will be clamped or
refused.

Tests: `api::parameter_limits_tests` (clamping at the minimum and the
maximum, step snapping, limits as expressions of other parameters, cycles
through limits refused, strict errors, the `evaluate` query, save, load,
undo and redo, configurations, a feature's own limits, a limited sketch
dimension), `expr::limits::tests` (the clamp and step rule);
`tools/ui-parameter-limits-test.sh` (the mark and the tooltip in Change
Parameters, the warning while typing, the strict refusal, the slider, the
"Only limited" filter).

### Parameters > Text parameters

- **The `parameters` query** gives a text parameter `"unit": "Text"`,
  `"text"` its text and `"value"` 0. The `evaluate` query takes `"kind":
  "text"` (or a text parameter's name as `parameter`) and answers `text`,
  `references` and `expression`, no `value`.

## Tables

The other queries:

- `evaluate`: `table_references`, the same for the expression, beside
  `references`.

## Ratios in percent

`evaluate` and `formula_help` read and show a value as such a slot does
with `"kind": "ratio"`: `value` is the fraction, `text` the percentage, and
`evaluate`'s `expression` a plain number in percent (`0.12` comes back as
`12 %`), a formula as it was given.

```json
{"query": "evaluate", "expression": "12,5 %", "kind": "ratio"}
→ {"value": 0.125, "text": "12.5 %", "expression": "12.5 %", "references": [], "table_references": []}
```

Code: `core/model-base/src/ratio.rs`, `core/model-api/src/evaluate.rs`,
`formula_help.rs`. Tests: their own unit tests.

## Faces that keep their tools' appearances

Code: `kept_faces` (`core/model/src/features/kept_faces.rs`),
`CombineDef::evaluate` and `scoped_cut` (`combine.rs`),
`Document::kept_face_looks` and `preview_face_looks`
(`core/model/src/document/kept_looks.rs`). Tests:
`combine_keep_appearances_5759_tests.rs` (`core/model-tests/appearance`,
the mock kernel: a cut with the tool consumed and kept hidden, off as
before, a tool face's own look, two differently finished cutters in both
orders, Join and Intersect, a split's pieces, faces of two tools that
disagree and agree, a face merged with the target, an edit of the
result's face, off, undo, redo and suppression, a save and reopen, the
preview, STEP face colours, a chain of combines, Target Bodies and a
tool placed by an occurrence). The other tools:
`kept_merged`, `named_after` and `made_from` (`kept_faces.rs`), used by
`StitchDef`, `ExtrudeDef` (`evaluate`), `SplitBodyDef`,
`ReplaceFaceDef`, `BoundaryFillDef` and `PocketInsertDef`; tests
`keep_appearances_tools_5763_tests.rs` (`core/model-tests/appearance`:
Split Body by a body and a face, a painted tool face, a plane, the
preview; Boundary Fill's new body and join; Stitch; Replace Face by a
face, a painted face, a body and a plane; an Extrude's join of two bodies
and of one; each off as before) and
`pocket_insert_keep_appearances_5763_tests.rs`
(`core/model-tests/assembly`). The joins of the other operation features:
`FeatureInfo::keeps_merged_appearances` (true for each
of them with the option on and a join), read by the recompute's
`evaluate` (`core/model/src/recompute.rs`), which records
`kept_merged` for them in `FeatureOutput::kept_faces` (a feature that
recorded its own, as an Extrude, keeps its record); tests
`keep_appearances_joins_5765_tests.rs` (`core/model-tests/appearance`:
for each feature a join of two bodies with the option on, its preview, a
join into one body, the option off, and an edit that turns it on).

#### Surface modelling > Surface extrusions, revolutions, sweeps and lofts > Curves of a curve feature

Code: `core/model/src/features/sheet_curves.rs` (`SheetCurves`,
`FeatureCurveRef`, `feature_curve_pieces`, `frame_across`),
`core/model/src/features/surface_sweeps.rs` (`check_sheet_inputs`),
`core/model/src/features/extrude.rs` (`surface_output`, `Sheet::Feature`),
`core/model/src/features/revolve.rs` (`evaluate`, `surface_output`),
`core/model/src/features/loft.rs` (`LoftSectionDef::FeatureCurve`,
`curve_loft`). Tests: `sheet_curves.rs` (the forms read and written, the
frame across a direction),
`core/model-tests/features-surface/src/curve_feature_sheets_5021_tests.rs`
(mock kernel: a Curve on Face on a cylindrical face extruded, revolved and
lofted, made again when its points change, saved and reopened, failing in
words when suppressed; an Intersection Curve and a Helix Curve likewise;
the refusals), the UI test `tools/ui-curve-feature-surfaces-test.sh`
(whose design `tools/ui-scripts/curve-feature-surfaces.json` previews the
three surfaces with the geometry kernel).

### Queries > flat_pattern

Code: `core/model/src/sheet/flat.rs` (`evaluate`, `current`,
`fingerprint`), `core/model/src/sheet/flat_tears.rs`,
`core/model/src/sheet.rs` (`refusal_noted`, `stood_in_reason`,
`FeatureWords::noted`), `core/model/src/document/flat_patterns.rs`
(`flat_pattern_json`, `flat_feature_note`). Tests: `flat_tears_tests.rs` (no
kernel), `sheet.rs` (`refusal_tests`).

### Flat Pattern > Seen From and the drawing's frame

Code: `core/model/src/sheet/flat.rs` (`FlatPatternDef::seen_side`,
`FlatPatternDef::keeps_frame`, `mirrors_chart`, the frame in `evaluate`),
`core/model/src/document/flat_patterns.rs` (`set_flat_pattern`,
`flat_settings`), `core/model/src/file/v2.rs` (`FlatPatternIn`),
`core/model-api/src/drawing_annotations/flat_flip.rs`
(`FlatFlipOps::fixed_panel_moves`), `core/model-api/src/cut_sheets.rs`,
`core/model-api/src/sheet_process.rs`. Tests:
`core/model-api/src/drawing_annotations/flat_flip_views_4967_tests.rs`
(mock kernel: a Face seen from its front below and from its back above; an
item without `seen_side` keeps its frame, Show keeps it, Edit Flat Pattern
gives the frame of the side and carries a drawn line and a detail mirrored,
undo and redo; turned to its back it keeps its picture; projected and section
views of a Flat Pattern view refused), `sheet_flat_tests`,
`flat_pattern_view_tests`, `flat_pattern_flip_4696_tests`, and
`cli.drawing_flat_pattern_fixed_panel` (OCCT: an L with a Face and a Flange,
each panel fixed, from each side: the frame on the named surface, its normal
away from the material, the Face's chart the same way round in both blanks;
the Flat Pattern view's detail, circle and line following the Flange fixed, a
half turn).

#### Import and export > Import reports > The time of each item

Code: `core/import-replay/src/report.rs` (`ItemReport::seconds`,
`ItemReport::evaluated_seconds`), `lib.rs` (`replay_item`,
`try_candidate_for`), `ahead.rs` (`evaluate`), `refs.rs`
(`compare_bodies`), `core/ffi-imports/src/sldprt_import.rs`
(`import_part_report`), `core/ffi-imports/src/sldprt_history.rs`,
`tools/cli/f3d-designs.cmake`, `tools/cli/sldprt-corpus.cmake`. Tests:
`core/import/src/tests/ahead_tests.rs` compares the items without them.

## Printed fit parameters

The panel's `evaluate` query can pass `"printed_fits":true` to evaluate
not-yet-created fit names against a temporary parameter copy. Without
that opt-in, unknown names remain errors. Definition-based `gear_values`,
`pulley_values` and `bearing_values` also understand these prospective
defaults; none of these queries changes the document.
