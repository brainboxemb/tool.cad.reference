{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "library_source",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/library_source.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/library_source.json)

Options of inserted components

## Native reference text

## Options of inserted components

A library part, a linked design and a BUILD part have options of their
own (mitcad#801; [docs/configurations.md](../../../docs/configurations.md),
"Inserted components", decisions 8 and 11): `parameters`, values of the
source's options (and other user parameters), each an expression of
**this** design's parameters. The model is
`core/model/src/part_options.rs` (the source's rules, the combination,
the choosers' JSON) and `core/model/src/document/component_options.rs`
(the commands).

```json
{"cmd": "insert_component",
 "library": {"id": "shelves", "url": "...", "rev": "v1.0.0", "component": "shelf-board", "config": "Standard"},
 "parameters": {"Length": "Shelf_W - 2 * Wall", "Color": "Color"}}
```

- **How it is made.** A component inserted with `parameters` (with
  `library` or with `path`, linked; a copy has the design's own
  parameters and is refused) is made by a `derived_part` feature, the
  feature BUILD's parts have: the design keeps the source's design in
  `library_sources` (a linked file's as a source with an empty `library`
  and its `path`), and the part evaluates it in the row `config` (else the
  default row) with the `parameters` at recompute. A change of a parameter
  the values use recomputes that part only; the design needs no library to
  open. The component is linked (read only, `link.feature` is the derived
  part) and has the source's mount frames as joint origins on the part's
  frames (`F7:mount(name)`), so that they follow its options;
  `insert_component` with `parameters: {}` gives a component that can take
  options later. `derived_part.parameters` is the same field: a value may
  be a number (mm or rad), a text (a text option's, `'Black'`) or any
  expression, in the source's parameter's unit.
- **Options belong to the component.** All of its occurrences share them;
  a second configuration is a second component (both use one source).
- **The source's rules hold.** A **bound** value (its expression names
  this design's parameters, or it is one) is never moved; a **constant**
  is. The cascade runs when the options are set (insert,
  `set_component_parameters`, `update_library_parts`, `update_links`):
  the constants it moves are written into the part and listed in `moves`
  (`option`, `from`, `to`, `from_expression`, `to_expression`, `rule`,
  `text`: `Length 1500 mm → 1000 mm: Black is short`). When a bound value
  breaks a rule, the part fails with the rule (`the rule Black is short:
  …`): the component has the error status of a failed feature, the answers
  give it as `refused` (`rule`, `message`, `text`), and the design's own
  change (`set_parameter` of the bound parameter) goes through. A constant
  that a later change of a bound value no longer allows is moved in the
  evaluation, with a warning on the part.
- **Parts list and designation.** A library part's record (`library`:
  `config`, `designation`, `part_number`, `supplier_url`) follows its
  combination: the row whose option values it has (the row it starts from
  first) gives its own designation, part number and page; any other
  combination takes the library's pattern with the option values in
  braces (`Board {Color} {Length}` → `Board Black 800`), else the name and
  standard followed by the option values. A component whose name was its
  designation is renamed with it. A BUILD part's designation is BUILD's,
  with its options and `{L}`.

| Command | Fields | Result |
|---|---|---|
| `insert_component` | `parameters` ({option: expression or number}) beside `path` or `library`; with `path` also `config` (a row; alone it is `parameters: {}`) | as without, plus `moves` and `refused` |
| `set_component_parameters` | `component`, `parameters` ({option: expression or number; null removes the component's own value, so the row's holds}), `config` (another row to start from; not for a BUILD part, whose row is `build_edit`'s) | `component`, `name`, `part`, `moves`, `refused` and the component's options as `library_parts` gives them; undo step `Change Options of Shelf board` |
| `update_library_parts` | a part with options: its `rev` and `config` as for other parts (parts with and without options are changed apart) | `changes` |
| `build_place` | `part.parameters` ({option: expression}) beside `part.config`; the command's own `parameters` win for a name in both, and the cut length is `length`'s | as without |

| Query | Fields | Result |
|---|---|---|
| `configure` | `component` (an inserted component, a BUILD part or a design linked with its components and options) and optional `parameters` (values to try, by option, as `set_component_parameters` takes them) and `config` (a row to try instead of its own, mitcad#2695; an unknown row is refused with the rows) | the `configure` answer (`options`, `row`, `designation_values`, `moves`, `refused`, `problems`) for that component's source with its values, `designation`, `parameters` (its values as written) and `error` (as `library_parts` gives them); its bound options are `driven` and have `bound` true and `parameter` (the expression). The tried constants may move; nothing changes |
| `library_parts`, `parts_list` | | a component with options has `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's) |

**A part's rows (mitcad#1812).** The `configure` query with `component`
also gives the rows a derived part may take, for its edit panel:
`rows` (the source's configuration rows' names, in the table's order;
empty for a source without rows), `config` (the part's own row, null
when it takes the source's default) and `default_row` (that default,
null without rows). A BUILD part changes its row with `build_edit`'s
`config`, another component with `set_component_parameters`' `config`.
It also gives `closed` (mitcad#1950): whether the source's table is
closed, so that the edit panel offers an open table's options beside its
rows (a part cut to length's L beside its stock rows) and a closed
table's by its rows only, but for its `open` options (mitcad#1950), which
the answer lists and the panel offers beside the rows.

**A library source's design (mitcad#1812).** The query `library_source`
with `source` (`S1`, a derived part's `source`) answers `source`, `name`,
`library` (its id), `version` (`v1.0.0 (3f9a2c1)`), `sha256` and `text`:
the source's design file as the design keeps it, at the version its parts
are pinned to (null while it is a reference into the project's store not
read yet); an unknown source is refused. Class `model`. The application's
Open Source Design writes the text to a file of its cache and opens that
read-only.

Library commands (`core/vcs/src/library/api.rs`, [Library
commands](#library-commands)):

| Command | Fields | Result |
|---|---|---|
| `library_show`, `library_build_candidates` | | a component whose design has options also has `options` (as the `configure` query's, in its default row): a chooser per option for the pickers |
| `library_configure` | `url` or `id`, `rev` (default the newest version), `component`, `config` (default the default row), `values` ({option: a text option's text, a number in mm or rad, or a constant expression}) | the `configure` answer on the component's design with the values tried, and `designation`, `component`, `library`, `rev`: what Insert from Library and the BUILD pickers show before inserting. A value tried is not moved; one that breaks a rule is `refused`, and the later options move |

**A design with components (mitcad#2695).** A design with components
inserted linked with `parameters` or `config` keeps its components,
joints and motion links and is read in its options; a design without
components is a derived part as above. See [A whole design linked with
its components](commands.md#a-whole-design-linked-with-its-components-mitcad2209),
"Options".

Rust: `mitcad_model::part_options::{PartValue, OptionMove, BrokenRule,
ConfiguredSource, Naming, Combination, configure, configure_state,
combination, options_json, configure_json, command_value, is_bound,
part_values}`; `Document::{set_component_parameters, component_options,
component_configure_json, component_configure_json_in}` with
`OptionsChange`, `OptionsChanged` and `ComponentOptions`;
`InsertOptions::{parameters, config}`.

Tests: `core/model-tests/links/src/component_options_tests.rs` (library
parts bound and constant, the cascade's moves, a bound value that breaks
a rule, two components of one source, the parts list's designation, the
`configure` query, a linked design with options) and
`core/model-tests/build-frames/src/options_tests.rs` (a BUILD part's cut
length through `parameters`).
