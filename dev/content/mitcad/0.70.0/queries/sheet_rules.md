{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "sheet_rules",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/sheet_rules.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/sheet_rules.json)

Import and export \> .ipt import

## Native reference text

### .ipt import

`{"cmd": "import_ipt", "path": "part.ipt", …}` (C++ `Document::command`,
or `Document::import_ipt(path, json)` for the report alone) imports an
`.ipt` part file (mitcad#60; `core/ffi/src/ipt_import.rs`, the reader is
[core/ipt](../../ipt/README.md)):

- **With its history** (the default when the file's definitions segment
  has features or parameters; stages 2 and 3): the part's parameters with
  their expressions, its sketches, work planes and features, decoded into
  the import's dump IR (`mitcad_ipt::design`) and replayed by the same
  importer as the `.f3d` import ([.f3d import with the
  timeline](#f3d-import-with-the-timeline)): each feature is checked
  against the state of the ASM history stored in the B-rep record that its
  operation made, and comes in as the bodies of that state where it
  cannot be replayed (`fallback`); the final bodies are compared with the
  stored ones. The report adds `history` (true), `parameters` (the
  definitions segment's parameter records: `records`, `model`, `user`,
  `outside` (not the part's: annotations, reference dimensions, features'
  own tables), `internal` (`RDxVar<n>`), `unread`), `expressions`
  (`translated`, `agree`: evaluated to the stored value, `differ`,
  `not_translated`, `computed` (parameters whose value the model computes,
  not their expression: the stored value comes in), each `name: why`),
  `features` (items with a history
  state), `features_with_states` (of them, those whose state the history
  has), `counts` (items per outcome), `design` (the importer's report:
  `items`, `parameters`, `history`, `bodies`, `warnings`, as for
  `import_f3d`), `design_text` (its text), `replayed` (false when the
  hang watchdog gave up on the replay outside its items, so that the stored
  bodies came in without the timeline; mitcad#507) and `seconds` {`read`,
  `import`}; `imported` lists the document's bodies after the replay
  (`feature` is the feature that made the body, `feature_name` its name
  for a person, mitcad#1741). Sheet-metal faces,
  flanges on one edge and cuts through the sheet replay as `sheet_rules`
  (named `Sheet rules <style>`, before the first face), `sheet_face`,
  `sheet_flange` and `sheet_cut` (mitcad#211; the `.f3d` import's base and
  edge flanges likewise, its open and flat hems as `sheet_flange`s of 180
  degrees, mitcad#1364, its rolled hems as flanges past 180 degrees with no
  wall and its teardrop, rope and double hems as flanges with that `hem`
  form, mitcad#1378; `core/import/docs/f3d-sheet-metal.md`, *Sheet metal*).
- **Bodies only** (`bodies_only`, and files without definitions; stage
  1): one base feature per body (solids and sheet bodies), built from the
  file's B-rep record with OCCT.

Either way the triangles of the part's mesh features come in as mesh
bodies (`source` `PmGraphicsSegment#<record>`, `mesh` true, `closed`,
`triangles`; after the replay with the history), and a part without
bodies and meshes opens empty with a warning that says why: its file holds
none, or its result lists bodies that neither its B-rep records nor its
mesh features hold (mitcad#1913; bodies that cannot be built
are still an error).

Either way the document's length unit becomes the part's when the
document has no features yet (else a warning says so), and the bodies get
the part's material when MitCad's library has one of that name or id (case
does not matter). One undo step (`Import part.ipt`). A job does not cancel
it.

| Field | Meaning |
|---|---|
| `text` | `import_ipt` returns a readable report |
| `report_path` | also write the JSON report to this file |
| `reference` | a STEP file of the same part: each of its solids is matched with the imported solid of the closest volume and their volumes and areas compared |
| `max_relative` | the largest relative difference of a volume or area that passes (default 1e-6) |
| `deviation` | with `reference`, also the sampled surface deviation (as `compare_step`) |
| `bodies_only` | the bodies only, as base features (stage 1) |
| `no_verify`, `no_fallback`, `no_compare` | as for `import_f3d`: do not check the replay against the history; leave out features that cannot be replayed; compare the final bodies by volume only |
| `time_limit` | seconds after which the remaining features take the file's bodies |
| `hang_limit` | seconds without progress after which a geometry kernel call counts as hung (an empty document only): as for `import_f3d`, the replay runs again on its own thread with the item it hung on taking the file's bodies, a warning saying so |
| `dump_path` | also write the decoded design (the dump IR, `core/import/SCHEMA.md`) to this file |
| `design_path` | replay this dump (as `dump_path` writes it) instead of the decoded design |

The command's result: `file`, `design` (the part number), `bodies` (the
number imported) and `report`: `format` (`ipt`), `part_number`,
`material`, `mitcad_material` (the material set, or null), `release` (the
release that saved the file, as it says), `units` (the document's new
length unit, or null) and `unit_code`; `records` (each B-rep record:
`source`, `asm_version`, `bodies`, `history_states` (the states of the
ASM history the record carries), `truncated`); `imported`
(each body: `source` `<segment>#<record>/<body>`, `solid`, `valid`
(OCCT's checker), `volume`, `raw_volume` (before the solids were
oriented), `area`, `faces`, `issues`, `messages` (the builder's, with what
the checker finds wrong), `feature` (its uid), `feature_name` (its name,
the one the import report dialog shows, mitcad#1741),
`bodies` with `uid`, `name`, `kind`); `skipped` (bodies not built:
`source`, `error`); `geometry` (the import of the stored bodies only:
`bodies`, or why there are none: `none` in the file, or listed bodies
`not found`, mitcad#1913);
`warnings`; `seconds` {`read`, `build`}; and with
`reference`, `reference`: `file`, `step_solids`, `solids` (pairs:
`step_body`, `step_volume`, `step_area`, `body`, `name`, `volume`,
`area`, `volume_difference`, `area_difference`), `unmatched_step`,
`unmatched_bodies`, `max_difference`, `max_relative`, `valid`, with
`deviation` `max_deviation`, and `pass` (every STEP solid and every
imported solid matched, all within `max_relative`, every imported solid
valid).

Tests: `core/ipt` (`core.ipt`, no OCCT), the design replayed on the
mock kernel (`core.model.imports`, `core/model-tests/imports/src/ipt_design_tests.rs`), `core.exchange`
(`core/tests/test_exchange.cpp`), `cli.import_ipt*`, `cli.ipt_design_file`,
`ipt.corpus`
(`MITCAD_IPT_CORPUS`, [core/import/docs/ipt.md](../../import/docs/ipt.md#ipt-import))
and `tools/ui-import-test.sh`.


## Sheet rules and base Face

`sheet_rules` owns fabrication parameters. A `sheet_face` refers to an earlier
rules feature and closed regions of one sketch in its owning component. Rule
features may be shared across components. Rules use ordinary numeric or named
parameter inputs; `allowance.k` is dimensionless, all other rule values below
are lengths. Editing a shared rule changes all of its consumers.

### Sheet-metal command UI and Flat Pattern DXF > A Face with rules of its own

In `add_feature` and its `preview`, a `sheet_face` whose `rules` is a rules
definition (`type` `sheet_rules` may be left out) adds a `sheet_rules`
feature just before the Face and the Face using it: one undo step named after
the Face (`Add SheetFace1`), one recompute, the Face's `uid` and `name` and
the new `rules` uid in the answer. The preview evaluates both on a copy and
reports the Face. A saved Face always refers to its rules by uid; `edit_feature`
takes no inline rules (editing the rules is editing their feature, which every
Face using them follows).

## Contour Flange, Convert to Sheet Metal and Perforate

Three sheet features of mitcad#461, with `add_feature` and `edit_feature`,
ordinary parameters, preview, Undo and persistence. Contour Flange and
Convert to Sheet Metal take their rules as a Face does: a `sheet_rules`
uid, or the rules' definition inline (a `sheet_rules` feature is added just
before them in the same undo step). The geometry and its conventions are in
[docs/sheet-metal.md](../../../docs/sheet-metal.md#implementation-notes-mitcad461).
