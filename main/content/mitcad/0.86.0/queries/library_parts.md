{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "library_parts",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/library_parts.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/library_parts.json)

Component libraries \> Library parts

## Native reference text

Component libraries > Library parts

| Query | Result |
|---|---|
| `library_parts` | `parts`: `component`, `name`, `linked`, `occurrences`, `library` (as recorded), `version` (`v1.0.0 (3f9a2c1)`) |

Options of inserted components

| Query | Fields | Result |
|---|---|---|
| `library_parts`, `parts_list` | | a component with options has `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's) |

## A whole design linked with its components

`insert_component` linked (the default) of a whole design that has
components (no `parts`, not a library part; with `parameters` or
`config` too, see Options below) keeps the design's structure, read only, so that its occurrence can be made
Flexible ([Flexible subassemblies](#flexible-subassemblies-mitcad1793))
and moves as a flexible copy does:

- **Options (mitcad#2695).** With `parameters` (values of the design's
  user parameters, expressions of **this** design's parameters or
  constants) or `config` (a row; alone it is `parameters: {}`) the design
  is kept as a source in `library_sources` (as a design linked with
  options without components is) and read configured: its row, the
  values, the cascade of its rules (constants move, `moves`), a closed
  table's row setting its other parameters, its bindings settled; then
  read as above. The link's `tree.options` records `source`, `config`
  (null: the default row), `parameters` (option → expression text, after
  the cascade's moves; a number given is written in the parameter's unit,
  `450 mm`), `values` (the values they had, numbers as mm or rad, texts as
  they are) and `error` (null, or why the design is not read in the
  values now). The first component of a file is named after it (`slide`);
  an insert of the same file (the same link path) in the same `config`
  and `parameters` texts places another occurrence of that component;
  other options make a new component named after the row (`slide (L450)`,
  made unique). A copy with options is refused as before. Chosen parts
  with options, and `set_link_parts` of a design linked with options, are
  read in the options since mitcad#3958
  ([Chosen parts in a preset](#chosen-parts-of-a-design-linked-in-a-preset-mitcad3958)).
  - `set_component_parameters` (`component`, `parameters` with null
    dropping a value, so that the row's holds, no error when there is
    none; `config`) configures the kept source again (a design linked
    without options yet reads its file and keeps it) and updates the tree
    in place as Update Link does: uids stay, so a flexible occurrence's
    own values stay within the new limits and joints of this design on
    its parts hold. One undo step, `Change Options of slide`; the answer
    as for a derived part, `part` being the linked component's base
    feature.
  - **Bound values.** An edit of this design's parameters that changes
    the values of a design linked with options reads it again in its
    options in that undo step. A value its rules or closed table do not
    allow (or one that cannot be evaluated) leaves the tree as it was and
    sets `error` (the rule in words, `refused`'s `text`); the edit itself
    goes through (decision 11). A later value that is allowed reads it
    again and clears the error.
  - **Read again** (Update Link, Update All Links, opening): a changed
    file becomes the kept source and is read in the options; when a
    bound value breaks its rules now the tree stays, the options take the
    new source with the `error`, and `messages` says so.
  - **Queries.** The `components` query gives the linked component of a
    tree `link_options`: `config`, `parameters`, `row` (the row its values
    match, null when none), `closed` (mitcad#2691: whether the source's
    rows are its only combinations; an open table's rows are presets) and
    `error`; null for a tree without options.
    `configure` with `component` (and an optional `config` to try),
    `library_parts`' and `parts_list`'s `options` give its options as a
    derived part's (`part` its base feature). `link_parts` gives a file's
    `rows` and `default_row`. `links` gives it `options` true.

## Print service check

- **The design keeps it.** A part inserted from such a library (linked or
  a copy) records `"non_printable": true` in its `library` record
  ([Library parts](commands-2.md#library-parts)), and so does a BUILD source's record
  in `library_sources`; a printable part's record leaves it out. It is
  copied when the part is inserted or updated (`update_library_parts`,
  another version or row takes the flag of that version), so that it
  holds when the design opens without the library, and it goes with the
  part when the part's design is copied out (an unlinked copy, Save
  Component as Design of a component that holds it), as the licence does.
  The `library_parts` query's `library` and `library_show`'s components
  (`non_printable`, the component's else the library's) give it.

## Options of inserted components

| Command | Fields | Result |
|---|---|---|
| `insert_component` | `parameters` ({option: expression or number}) beside `path` or `library`; with `path` also `config` (a row; alone it is `parameters: {}`) | as without, plus `moves` and `refused` |
| `set_component_parameters` | `component`, `parameters` ({option: expression or number, or `true`/`false` for 1/0 as in `insert_component`, mitcad#2691; null removes the component's own value, so the row's holds}), `config` (another row to start from; not for a BUILD part, whose row is `build_edit`'s) | `component`, `name`, `part`, `moves`, `refused` and the component's options as `library_parts` gives them; undo step `Change Options of Shelf board` |
| `update_library_parts` | a part with options: its `rev` and `config` as for other parts (parts with and without options are changed apart) | `changes` |
| `build_place` | `part.parameters` ({option: expression}) beside `part.config`; the command's own `parameters` win for a name in both, and the cut length is `length`'s | as without |
| `insert_component` | (mitcad#2691) with options, as above | `reused` true: another occurrence of the component of the same source, version and values (bound values compared by expression; with `name`, only one of that name) |
| `set_component_parameters` | (mitcad#2691) `occurrence` (uid, name or path; `component` may then be left out) | that occurrence moves to the component of the new values (one the design has, else a new one) and a component left without occurrences goes: also `occurrence`, `reused`, `removed`. Without it, variants change too |
| `set_occurrence_parameters` | (mitcad#2691) `occurrence`, `parameters` (only the source's `per_occurrence` user parameters; null: the row's value) | as `set_component_parameters` with `occurrence`; the occurrence moves to the variant of those values |
| `set_component_parameters`, `set_occurrence_parameters` | (mitcad#2691) | a name the model gave follows the values (`Cable box 60 (A)` with Width 80: `Cable box 80 (A)`); a name typed stays. In a design not saved yet a linked file is read from the folder its insert's `base` gave |

### BUILD: profile assemblies > Sources

`update_library_parts` takes `{"source": "S1", "rev": "..."}` in its
`changes`. The source takes the other version's design and `build`, and
every derived part made from it recomputes, in one undo step (`Update
Profile 30x30 B8 to v1.1.0`). A change names a source or a component, not
both; one command changes sources or components, not both; a source's
rows are its parts' own (`build_edit`'s `config`). The `library_parts`
query lists each source as an entry of `parts` with `source`, `component`
(null), `name`, `library` (the record: `library`, `url`, `rev`,
`component`, `label`, ...), `url`, `rev`, `label`, `designation` (the
pattern), `build`, `supplier`, `part_number`, `supplier_url`, `config`
(null), `version` and `uses` (the derived parts).
