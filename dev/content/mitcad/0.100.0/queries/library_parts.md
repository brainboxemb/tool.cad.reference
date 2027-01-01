{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "library_parts",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/library_parts.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/library_parts.json)

Component libraries \> Library parts

## Upstream example (not replay-verified)

```json
{
  "query": "library_parts"
}
```

## Native reference text

Component libraries > Library parts

| Query | Fields | Result |
|---|---|---|
| `library_parts` | none | `parts`: per library component of the design, `component`, `name`, `linked`, `occurrences`, `library` (as recorded), `version` (`v1.0.0 (3f9a2c1)`); a component with options adds `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's). Each BUILD source is an entry too ([Sources](build.md#sources)): `source`, `component` (null), `name`, `library` (the record: `library`, `url`, `rev`, `component`, `label`, ...), `url`, `rev`, `label`, `designation` (the pattern), `build`, `supplier`, `part_number`, `supplier_url`, `config` (null), `version` and `uses` (the derived parts) |

## Options of inserted components

| Command | Fields | Result |
|---|---|---|
| `set_component_parameters` | `component` (an inserted component with options), or `occurrence` (uid, name or path; `component` may then be left out, and an occurrence of another component than the one given is refused, with nothing changed); `parameters` ({option: expression or number, or `true`/`false` for 1/0; null removes the component's own value, so that the row's holds, and is no error when there is none}); `config` (another row to start from; not for a BUILD part, whose row is `build_edit`'s); `modeled_threads` (a library component's threads modeled or not, [Modeled Threads](linked-designs.md#modeled-threads-of-a-library-component); left out: as they are) | `component`, `name`, `part`, `moves`, `refused` and the component's options as `library_parts` gives them; with its threads modeled `cosmetic_threads` and `cosmetic_threads_message`; with `occurrence` also `occurrence`, `reused`, `removed`. Undo step `Change Options of Shelf board` |
| `set_occurrence_parameters` | `occurrence`, `parameters` (only the source's `per_occurrence` user parameters; null: the row's value) | as `set_component_parameters` with `occurrence`: the occurrence moves to the variant of those values |

- **A changed dimension of the row.** A parameter beside the options that the
  row sets (a screw's head height `k`), given another value than the row's,
  makes the component a changed part (compared as values: `3.5 mm` and
  `0.35 cm` are the same). `parts_list`, a drawing's parts list and the order
  data then name it `modified from ISO 4017 M5x20` and give no `part_number`,
  `supplier_url` or `supplier_parts` of the row; a `Part number` of the
  component's own stays. The row has `modified`: `from` (the row's part's
  designation) and `values` ({parameter: its value now, in mm or rad, or a
  text; null when a copy's parameter is gone}); it is left out of other rows.
  Only components changed alike are equal, in the lists, with
  `group_identical` and in `equal_parts`. The options, open ones too, the cut
  length, Modeled Threads and a parameter that the row leaves free change
  nothing here. A bound value counts while it differs, and the part is the
  row's again once all its values are. The component's name and its
  `library` record (`library_parts`) stay the row's. A copy has its own
  parameters: it keeps which of them its row set, with their values (the
  file's `library_row_dimensions`), so it is compared without the library;
  one saved without them is not compared. BUILD's parts are not marked.
  Code: `core/model/src/document/modified_parts.rs`; tests:
  `core/model-tests/links/src/modified_library_parts_8163_tests.rs`.

**What options add to other commands and queries.** These are described
in their own entries; with options they take or give (`insert_component`'s `parameters`, `config`, `moves`, `refused` and `reused`: [Component commands and queries](assemblies.md#component-commands-and-queries)):

| Elsewhere | With options |
|---|---|
| `update_library_parts` | a part with options: its `rev` and `config` as for other parts, which can be in the same command; `changes` |
| `build_place` | `part.parameters` ({option: expression}) beside `part.config`; the command's own `parameters` win for a name in both, and the cut length is `length`'s ([BUILD's commands](build.md#commands)) |
| `form` | with `component` (or `occurrence`): the source's form in the component's values, a bound field `driven` with `bound` and `parameter`; `parameters`, `config`, `row`, `designation`, `error`, `variants`. With `library` and `values` (as `insert_component`'s `parameters`): the form before it is inserted, with `moves`, `refused`, `library`, `rev`, `component`; nothing changes |
| `components` | `has_options` ([Which components have options](#which-components-have-options)); a component whose source keeps values per occurrence: `per_occurrence` ({parameter: text}); one with variants: `variants` (`name`, the Browser entry's; `components`, the family in the design's order) |
| `library_parts`, `parts_list` | a component with options has `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's). `parts_list` counts components with options in one row by source, values (per-occurrence ones left out) and designation |

**The `configure` query of a component.** With `component` (an inserted
component, a BUILD part or a design linked with its components and
options) and optional `parameters` (values to try, by option, as
`set_component_parameters` takes them) and `config` (a row to try instead
of its own; an unknown row is refused with the rows), the `configure`
query answers as for the design ([Commands and
queries](#commands-and-queries): `options`, `row`, `rows_by_options`,
`designation_values`, `moves`, `refused`, `problems`, `warnings`) for that
component's source with its values, and `designation`, `parameters` (its
values as written) and `error` (as `library_parts` gives them); its bound
options are `driven` and have `bound` true and `parameter` (the
expression). The tried constants may move; nothing changes. For the edit
panel it also gives the rows a derived part may take: `rows` (the
source's configuration rows' names, in the table's order; empty for a
source without rows), `config` (the part's own row, null when it takes
the source's default), `default_row` (that default, null without rows),
`closed` (whether the source's table is closed, so that the panel offers
an open table's options beside its rows, a part cut to length's L beside
its stock rows, and a closed table's by its rows only) and `open` (a
closed table's open options, which the panel offers beside the rows).
With `rows_by_options` true Edit Options offers no row chooser beside the
options. A BUILD part changes its row with `build_edit`'s `config`,
another component with `set_component_parameters`' `config`.

### A design linked with its components > Options of a linked tree

- **Queries.** The `components` query gives the linked component of a
  tree `link_options`: `config`, `parameters`, `row` (the row its values
  match, null when none), `closed` (whether the source's rows are its only
  combinations; an open table's rows are presets) and `error`; null for a
  tree without options. A design file without components linked with
  options gives the same `link_options` when it was linked in a row or its
  source has rows ([Rows of a design without
  components](assemblies.md#rows-of-a-design-without-components)).
  `configure` with `component` (and an optional `config` to try),
  `library_parts`' and `parts_list`'s `options` give its options as a
  derived part's (`part` its base feature). `link_parts` gives a file's
  `rows` and `default_row`. `links` gives it `options` true.

### Component libraries > The parts list

| Query | Fields | Result |
|---|---|---|
| `parts_list` | `properties` (a list of keys `Key` or `Set/Key`, [Properties](parameters.md#properties)); `view` (`list`, the default: every component; `structured`: as the assembly nests them; `parts`: the parts the design is made of; another is refused: `there is no view tree; ...`); `kind` (kinds, any case, `Sheet metal` read as `Sheet part`: only rows of these; every kind when empty or left out; a kind that is none is refused: `there is no kind Gadget; the kinds are Sheet part, ...`); `bom_structure` (structures, any case: only rows of these; every one when empty or left out; one that is none is refused: `there is no BOM Structure Ghost; the structures are Normal, ...`); `group_identical` (default false; true: equal measured parts combined); `welds` (true: the `welds` query's rows beside); `order` (true: each row's `order_parts`, [Order lists](#order-lists)); `equal_parts` (true: each row's `equal_parts`, below) | `rows`, one per component other than the root in the order they were made, each with `component`, `name`, `designation` (a library part's, else the name), `quantity` (how many times the design places it, through every occurrence of the components it is in), `linked`, `library`, `version`, `config`, `license`, `license_name` (the licence as the lists name it; both null for a component under the MitCad Part Library Licence, which asks nothing of the design), `authors`, `url`, `supplier`, `part_number`, `supplier_url`, `supplier_parts` and `supplier_parts_text`, `kind`, `bom_structure`, `owner` with `edit` (or `owners`), a component with options its `options` (as `library_parts`' gives them), a gear drive's parts `gear_drive`, and with `properties` each row's `properties` (the text of each key's value or null) and, while the digit group separator is on, `properties_plain`; then the purchased rows; `group_identical` as read; with `view` `structured` or `parts` the view's rows and `view`, `totals`; a filtered answer `kinds` and `bom_structures`; with `welds`, `welds` |

## Modeled Threads of a library component

| Where | Field |
|---|---|
| `insert_component`, `replace_component` with `library` | `modeled_threads` (default false) |
| `set_component_parameters` | `modeled_threads` (true or false; left out: as it is), alone or with `parameters` and `config`, for every occurrence or for `occurrence` alone. One undo step |
| The answers of `set_component_parameters`, `library_parts`, the `configure` and `form` queries of a component or a library's component, `library_show`, `library_search`, `library_configure` | `threads`: whether the component has a thread, modeled or not (null: not known, a library whose index was written before it kept the threads). `modeled_threads`: the choice, false or true, or null where there is nothing to choose: no cosmetic thread in the row, or no library component |
| `mount_preview` and its `analysis_shape` with `library` | `modeled_threads` (default false): the bodies with their threads modeled, as the insert makes them |
| The answers of `insert_component`, `replace_component` and `mount_preview` with `modeled_threads`, and of `set_component_parameters`, `set_occurrence_parameters` and the `configure` and `form` queries of a component whose choice is on (the two queries without values to try) | `cosmetic_threads`: how many of its threads stay cosmetic all the same (0: all are modeled); with any, `cosmetic_threads_message`: that in words. Neither is there while the choice is off |

## Print service check

- **The design keeps it.** A part inserted from such a library (linked or
  a copy) records `"non_printable": true` in its `library` record
  ([Library parts](linked-designs.md#library-parts)), and so does a BUILD source's record
  in `library_sources`; a printable part's record leaves it out. It is
  copied when the part is inserted or updated (`update_library_parts`,
  another version or row takes the flag of that version), so that it
  holds when the design opens without the library, and it goes with the
  part when the part's design is copied out (an unlinked copy, Save
  Component as Design of a component that holds it), as the licence does.
  The `library_parts` query's `library` and `library_show`'s components
  (`non_printable`, the component's else the library's) give it.

### BUILD: profile assemblies > Sources

`update_library_parts` takes `{"source": "S1", "rev": "..."}` in its
`changes`. The source takes the other version's design and `build`, and
every derived part made from it recomputes, in one undo step (`Update
Profile 30x30 B8 to v1.1.0`). A change names a source or a component, not
both; one command changes sources or components, not both; a source's
rows are its parts' own (`build_edit`'s `config`). The `library_parts`
query lists each source as an entry of its own ([Library
parts](linked-designs.md#library-parts)).

## A sketch's region as a profile's section

- **Its source.** The first placement adds a source of the design for
  the region (`library_sources`, kept in the design file with
  `section`), named after the sketch (`Sketch1 profile`, then `Sketch1
  profile (2)` for another region); each later one of the same region
  uses it again, so the members of one region share it and two regions
  never do, even at equal lengths. Its design is made by MitCad: the
  sketch's curves and points where the sketch solved them, fixed, the
  region extruded along +Z by its length parameter `L` (1000 mm by
  default), the frames `end_a` and `end_b` of a library profile. Its
  `build` says `role: profile`, the length parameter and the section's
  box (`section.width`, `section.height`); no system, no slots, no
  supplier, no material, so the cut list gives no mass. Its designation
  is `<name> L=<length>`. It is not a library's part: `library_parts`
  leaves it out, `update_library_parts` refuses it, and `build_parts`
  names it in each member's row (`section`: `{sketch, region}`, null
  for a library's part).
