{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_occurrence_parameters",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_occurrence_parameters.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_occurrence_parameters.json)

Options of inserted components

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_occurrence_parameters.json)

## Native command JSON Schema

Sets the values an occurrence of an inserted component keeps of its own: its source's user parameters marked per\_occurrence (a label's text). The occurrence moves to the variant of its component in those values (one the design has, else a new one named after them); a component left without occurrences goes. Result: as set\_component\_parameters' with occurrence. Its reference: model\_reference \{"command": "set\_occurrence\_parameters"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_occurrence_parameters" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4) |  |
| ` parameters ` | ` object ` | Yes | \{per-occurrence option: an expression of this design's parameters or a number (a text as 'Shelf A'); true or false for a boolean\}; null gives it the component's row's value |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_occurrence_parameters",
    "occurrence": "Cable box:2",
    "parameters": {
      "Label": "'Shelf A'"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the values an occurrence of an inserted component keeps of its own: its source's user parameters marked per_occurrence (a label's text). The occurrence moves to the variant of its component in those values (one the design has, else a new one named after them); a component left without occurrences goes. Result: as set_component_parameters' with occurrence. Its reference: model_reference {\"command\": \"set_occurrence_parameters\"}.",
  "examples": [
    {
      "cmd": "set_occurrence_parameters",
      "occurrence": "Cable box:2",
      "parameters": {
        "Label": "'Shelf A'"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_occurrence_parameters"
    },
    "occurrence": {
      "description": "The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4)",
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
      "description": "{per-occurrence option: an expression of this design's parameters or a number (a text as 'Shelf A'); true or false for a boolean}; null gives it the component's row's value",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "occurrence",
    "parameters"
  ],
  "title": "set_occurrence_parameters",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Options of inserted components

| Command | Fields | Result |
|---|---|---|
| `set_occurrence_parameters` | `occurrence`, `parameters` (only the source's `per_occurrence` user parameters; null: the row's value) | as `set_component_parameters` with `occurrence`: the occurrence moves to the variant of those values |

## Options of inserted components

- **Options belong to the component.** All of its occurrences share them;
  a second configuration is a second component (both use one source).
  `set_component_parameters` with `occurrence` moves that occurrence to
  the component of the new values (one the design has, else a new one),
  and a component left without occurrences goes; without it, the
  component's variants change too. A component made this way for one
  occurrence of a linked design, and those inside it, have their origins
  hidden or shown (`set_folder_visible` with `origins`) as those they came
  from; one the design has keeps its own setting. The stored properties of
  the component it came from are given to a component made this way, not to
  one the design has. A source that keeps values per
  occurrence (`per_occurrence` user parameters) takes them with
  `set_occurrence_parameters`.

### A design linked with its components > Options of a linked tree

- **Cut to length.** A library design whose components are joined by
  joints (a piano hinge, a rail with its carriage) and that the manifest
  cuts to length (`build.length`) has its length as an option even when
  the design at its version has none, with the manifest's `min` and `max`
  as its limits, as a single part has ([Parts cut to
  length](#parts-cut-to-length)): for `insert_component` with `library`
  and `parameters`, `set_component_parameters` (Edit Options),
  `update_library_parts` (another version or row), an edit of a parameter
  the options are bound to, `set_occurrence_parameters`, the component's
  options (`component_options`) and the `configure` query, and Show as
  Envelope in its options. So a hinge inserted with `L` = 360 mm is named
  and designated by its length (`Piano hinge L=360`), its options offer `L`
  from the shortest to the longest, and another option changed keeps the
  length. A design with the option, a design not cut to length and a
  design file linked with options (which has no manifest) are read as they
  are. The parts library has no design with components up to 2.13.0, and
  the butt hinge after it is not cut to length; a library of one's own may
  have one that is. Code:
  `core/model/src/document/link_tree_options.rs`,
  `core/model/src/document/component_options.rs` (`insert_library_read`),
  `core/model/src/document/component_reuse.rs`. Test:
  `core/model-tests/links/src/cut_length_trees_5168_tests.rs`.

### Mount frames > Origins of inserted components

A library part that `replace_component` inserts takes the setting of the
library part it replaces, hidden or shown, in the same undo step; in place
of a component that is from no library it is hidden. So does the
component that `set_component_parameters` or `set_occurrence_parameters`
makes of a library part: in place of a part in its row at its first change
of options, or for one `occurrence` alone, whose old component keeps its
setting for the others. A replacement the design already has (`with`, or a
component `reused` in the new values) keeps its own. Code: `Document::replacement`
(`core/model/src/document/replace_component.rs`). Tests:
`a_change_of_options_leaves_show_origins_as_it_was_7602`
(`core/model-tests/links/src/component_options_tests.rs`),
`an_occurrence_gives_its_origins_setting_only_to_a_component_made_for_it`
(`component_reuse_tests.rs` beside it) and
`a_library_components_origins_are_hidden_for_it_alone_unless_asked`
(`core/model-tests/joints/src/mount_system_3997_tests.rs`: a board on its
mount frame goes with the new size).

## Modeled Threads of a library component

| Where | Field |
|---|---|
| `insert_component`, `replace_component` with `library` | `modeled_threads` (default false) |
| `set_component_parameters` | `modeled_threads` (true or false; left out: as it is), alone or with `parameters` and `config`, for every occurrence or for `occurrence` alone. One undo step |
| The answers of `set_component_parameters`, `library_parts`, the `configure` and `form` queries of a component or a library's component, `library_show`, `library_search`, `library_configure` | `threads`: whether the component has a thread, modeled or not (null: not known, a library whose index was written before it kept the threads). `modeled_threads`: the choice, false or true, or null where there is nothing to choose: no cosmetic thread in the row, or no library component |
| `mount_preview` and its `analysis_shape` with `library` | `modeled_threads` (default false): the bodies with their threads modeled, as the insert makes them |
| The answers of `insert_component`, `replace_component` and `mount_preview` with `modeled_threads`, and of `set_component_parameters`, `set_occurrence_parameters` and the `configure` and `form` queries of a component whose choice is on (the two queries without values to try) | `cosmetic_threads`: how many of its threads stay cosmetic all the same (0: all are modeled); with any, `cosmetic_threads_message`: that in words. Neither is there while the choice is off |

### Mount Component on a flat face > Failed features of a placed part's source

- The answer of the command that brings the failure in names each once, the
  component before it: in `link_messages` of an insert (also when it places
  a component the design has again) and of `set_component_parameters`, in
  `messages` of `update_link`, `update_links` and `set_link_parts`. A change
  of options names it for each component it reaches (the component's
  variants, the parts inserted with it), and `set_occurrence_parameters` for
  the component the occurrence moves to. A parameter edit that a part's
  options follow has them in `warnings`, as any feature's new warning; a line
  there is not repeated in `warnings`.

## Display States

- A state that hides a component's origins (`folders`) also hides those of
  the component that takes its place by `replace_component`,
  `set_component_parameters` or `set_occurrence_parameters`, in the same
  undo step. A component inside the replacement takes the
  setting of the one it is paired with ([Components inside a replaced board
  or design](assemblies.md#components-inside-a-replaced-board-or-design)).
  When only some occurrences change, the old component's setting stays for
  the others. A replacement that was in the design when the state was saved
  keeps the setting the state has for it. Code:
  `DocState::keep_hidden_origins` (`document/display_states.rs`).
