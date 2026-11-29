{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "library_parts",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/library_parts.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/library_parts.json)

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

## Options of inserted components

| Command | Fields | Result |
|---|---|---|
| `insert_component` | `parameters` ({option: expression or number}) beside `path` or `library` | as without, plus `moves` and `refused` |
| `set_component_parameters` | `component`, `parameters` ({option: expression or number; null removes the component's own value, so the row's holds}), `config` (another row to start from; not for a BUILD part, whose row is `build_edit`'s) | `component`, `name`, `part`, `moves`, `refused` and the component's options as `library_parts` gives them; undo step `Change Options of Shelf board` |
| `update_library_parts` | a part with options: its `rev` and `config` as for other parts (parts with and without options are changed apart) | `changes` |
| `build_place` | `part.parameters` ({option: expression}) beside `part.config`; the command's own `parameters` win for a name in both, and the cut length is `length`'s | as without |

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

## Print service check

- **The design keeps it.** A part inserted from such a library (linked or
  a copy) records `"non_printable": true` in its `library` record
  ([Library parts](#library-parts)), and so does a BUILD source's record
  in `library_sources`; a printable part's record leaves it out. It is
  copied when the part is inserted or updated (`update_library_parts`,
  another version or row takes the flag of that version), so that it
  holds when the design opens without the library, and it goes with the
  part when the part's design is copied out (an unlinked copy, Save
  Component as Design of a component that holds it), as the licence does.
  The `library_parts` query's `library` and `library_show`'s components
  (`non_printable`, the component's else the library's) give it.
