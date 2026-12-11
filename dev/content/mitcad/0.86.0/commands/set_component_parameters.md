{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "set_component_parameters",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/set_component_parameters.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/set_component_parameters.json)

Options of inserted components

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/set_component_parameters.json)

## Native command JSON Schema

Sets an inserted (library or linked) component's options, in all its occurrences (and its variants, which differ only in values kept per occurrence), or with occurrence in that one only: it moves to the component of those values, one the design has or a new one, and a component left without occurrences goes. Result: component, name, part, moves, refused and its options as the library\_parts query gives them; with occurrence also occurrence, reused and removed. Its reference: model\_reference \{"command": "set\_component\_parameters"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_component_parameters" ` | Yes |  |  |
| ` component ` | ` string ` | No | The component: its uid (C2; C0 the root) or name |  |
| ` config ` | ` string ` | No | Another configuration row to start from (not for a BUILD part: build\_edit sets its row) |  |
| ` occurrence ` | ` string ` | No | One occurrence of the component only (uid, name or path); component may then be left out |  |
| ` parameters ` | ` object ` | No | \{option: an expression of this design's parameters or a number; true or false for a boolean option\}; null removes the component's own value, so the configuration row's holds | default: ` {} ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_component_parameters",
    "component": "Shelf board",
    "parameters": {
      "holes": null,
      "length": "600 mm"
    }
  },
  {
    "cmd": "set_component_parameters",
    "occurrence": "Shelf board:2",
    "parameters": {
      "length": "800 mm"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets an inserted (library or linked) component's options, in all its occurrences (and its variants, which differ only in values kept per occurrence), or with occurrence in that one only: it moves to the component of those values, one the design has or a new one, and a component left without occurrences goes. Result: component, name, part, moves, refused and its options as the library_parts query gives them; with occurrence also occurrence, reused and removed. Its reference: model_reference {\"command\": \"set_component_parameters\"}.",
  "examples": [
    {
      "cmd": "set_component_parameters",
      "component": "Shelf board",
      "parameters": {
        "holes": null,
        "length": "600 mm"
      }
    },
    {
      "cmd": "set_component_parameters",
      "occurrence": "Shelf board:2",
      "parameters": {
        "length": "800 mm"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_component_parameters"
    },
    "component": {
      "description": "The component: its uid (C2; C0 the root) or name",
      "type": "string"
    },
    "config": {
      "description": "Another configuration row to start from (not for a BUILD part: build_edit sets its row)",
      "type": "string"
    },
    "occurrence": {
      "description": "One occurrence of the component only (uid, name or path); component may then be left out",
      "type": "string"
    },
    "parameters": {
      "additionalProperties": {
        "type": [
          "number",
          "string",
          "boolean",
          "null"
        ]
      },
      "default": {},
      "description": "{option: an expression of this design's parameters or a number; true or false for a boolean option}; null removes the component's own value, so the configuration row's holds",
      "type": "object"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_component_parameters",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Options of inserted components

| Command | Fields | Result |
|---|---|---|
| `set_component_parameters` | `component`, `parameters` ({option: expression or number, or `true`/`false` for 1/0 as in `insert_component`, mitcad#2691; null removes the component's own value, so the row's holds}), `config` (another row to start from; not for a BUILD part, whose row is `build_edit`'s) | `component`, `name`, `part`, `moves`, `refused` and the component's options as `library_parts` gives them; undo step `Change Options of Shelf board` |
| `set_component_parameters` | (mitcad#2691) `occurrence` (uid, name or path; `component` may then be left out) | that occurrence moves to the component of the new values (one the design has, else a new one) and a component left without occurrences goes: also `occurrence`, `reused`, `removed`. Without it, variants change too |
| `set_component_parameters`, `set_occurrence_parameters` | (mitcad#2691) | a name the model gave follows the values (`Cable box 60 (A)` with Width 80: `Cable box 80 (A)`); a name typed stays. In a design not saved yet a linked file is read from the folder its insert's `base` gave |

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

## Library designs of several parts

- **Options stay shared.** Each component records its part and the insert
  it came with (the component's `library.part`: `id`, `name` and
  `together`, the first part's component). `set_component_parameters` (Edit
  Options...) on any of them changes the options and the row of every part
  inserted with it, as one undo step; `update_library_parts` takes every
  part inserted with a changed one to the same version and row, each
  taking its bodies as that version's `parts` name them (a version without
  the part is refused). Parts inserted apart keep their own options.

## Joints of library parts with options and between parts

- **Its options change in place.** `set_component_parameters` (Edit
  Options..., undo `Change Options of Hinge box`), a change of this
  design's parameters its values are bound to, and `update_library_parts`
  with another version or row read it again in place, as Update Link
  reads a linked file: its joints keep their uids, a flexible occurrence
  keeps its own values within the new limits, parts and joints the design
  no longer has go with a line. Another version becomes the source the
  design keeps, configured in the same values; a value its rules no
  longer allow is refused for that part. `update_library_parts` takes
  such parts alone: change the others apart. `component_options` and
  `configure` show its options as a linked file's.

Code: `Document::insert_library_tree_with_options`,
`Document::update_library_tree_options`, `TreeOrigin` and `tree_file` in
`core/model/src/document/link_tree_options.rs` (dispatched from
`insert_library_read`, `set_component_parameters` and
`update_library_parts`; `library_link_updates` leaves these parts to their
kept source); `part_joints` and `DocState::join_parts` in
`core/model/src/document/design_parts.rs` (called from
`insert_with_options` in `component_options.rs`); the frames in
`evaluate_source` and `joint_frame_name` in
`core/model/src/features/derived_part.rs`. Tests:
`core/model-tests/links/src/library_joint_options_tests.rs` (mock kernel,
a box whose hinge opens from 0 to its option Open, built by a script of
commands, in a library in memory: inserted with Open 60°, its components
and hinge kept, driven to 60° in a flexible occurrence and refused at
80°, Edit Options to 90° in place with the hinge's uid and own value
kept, another version, saved and opened without a read; bound to a
parameter of the design that widens; as a design of two parts, joined by
the hinge, driven to 90° and refused at 120°, undone in one step; with
options, the options' limit; a part alone without the hinge).

## One part of a library design inserted alone

- **Paste New of a part.** A linked component is copied as its bodies (a
  base feature) without its library record, so a copy of a part's
  occurrence joins no options group: Edit Options on the parts inserted
  together leaves it as it is, and it has no options of its own
  (`set_component_parameters` on it is refused). Copy and Paste
  (`copy_occurrence`) places the same component again, which stays in its
  group as every occurrence of it does.

## Punch: forms of components and vertices as points

**A form of a component.** The tool body `T` is pressed in a thickness
thick, as a dimple is: `T` is joined (less anything below the sheet's
middle), and the region under `T`'s surface moved a thickness into the
material is cut: the box under the face, from the other surface, less
the air outside `T` grown by the thickness on every side
(`Kernel::offset_solid`, its corners sharp). The cutting body is cut as it
is. Both are made once in the component's coordinates and placed at
every point by the punch's frame (`u` the component's X, `v` its Y, `w`
its Z), the faces of the joined tool at the `k`-th point (from 1) named
`<punch>:inst<2k-1>(<face>)` and those of the cut tool
`<punch>:inst<2k>(<face>)`. A punch of a component's form takes no sizes
of its own ("a form of a component takes its sizes from the component's
options, not from the punch"): a change of the component's options
(`set_component_parameters`) or of a parameter its bodies use changes its
bodies and the punch follows, since it reads them where it is in the
timeline (the component's features come before it).

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **Linked with options** (`parameters`, [Options of inserted
  components](#options-of-inserted-components), mitcad#1923): the derived
  part's bodies take what the source design, in the part's row and
  values, gives them, by the same rules: when it is inserted, when its
  source is read again (`update_library_parts` with another version or
  row, `update_links` and `update_link` for a linked file that changed)
  and when `set_component_parameters` changes its row. To know which
  bodies the source shows, its design is evaluated once more then, unless
  it gives no body a material or an appearance. What it gave each body is
  recorded on the component's link (`given`); a body whose material or
  appearance was set by hand, or by a binding, keeps it. Changed values
  of its options alone do not read the materials again. A copy has the
  design's own parameters and takes no options (`"link": false` with
  `parameters` is refused); it brings its materials as every copy does.

## Options of inserted components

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

| Query | Fields | Result |
|---|---|---|
| `configure` | `component` (an inserted component, a BUILD part or a design linked with its components and options) and optional `parameters` (values to try, by option, as `set_component_parameters` takes them) and `config` (a row to try instead of its own, mitcad#2695; an unknown row is refused with the rows) | the `configure` answer (`options`, `row`, `designation_values`, `moves`, `refused`, `problems`) for that component's source with its values, `designation`, `parameters` (its values as written) and `error` (as `library_parts` gives them); its bound options are `driven` and have `bound` true and `parameter` (the expression). The tried constants may move; nothing changes |
| `configure` | `library` (mitcad#2691: as `insert_component`'s) and `values` (to try) | `library_configure`'s answer, read from the library on this computer; nothing changes |
| `configure` | `component` or `library` | also `warnings` (mitcad#2691), as the design's own |
| `form` | (mitcad#2691) `component` (or `occurrence`) | the source's form in the component's values: a bound field is `driven` with `bound` and `parameter`; `parameters`, `config`, `row`, `designation`, `error`, `variants` |
| `form` | (mitcad#2691) `library`, `values` (as `insert_component`'s `parameters`) | the form before it is inserted, with `moves`, `refused`, `library`, `rev`, `component`; nothing changes |
| `parts_list` | (mitcad#2691) | components with options count in one row by source, values (per-occurrence ones left out) and designation |
| `components` | (mitcad#2691) | a component with options whose source keeps values per occurrence: `per_occurrence` ({parameter: text}); one with variants: `variants` (`name`, the Browser entry's; `components`, the family in the design's order) |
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
the answer lists and the panel offers beside the rows. `rows_by_options`
(mitcad#2691) tells that the options' values choose the row, as the
design's `configure` answer does: Edit Options then offers no row
chooser beside the options.

## BUILD: a part's automatic name

A placed BUILD part is named after its designation (`Profile 30x30 B8
L=1000`, the library's pattern with the part's values; a second part of
the same designation `… L=1000 (1)`, as a free component name). The name
follows the designation while it is automatic:

- A library part (not BUILD) keeps its own rule (its options, row or
  version changed, `set_component_parameters`, `update_links`), with the
  same comparison: its old designation, or that with ` (k)`.
