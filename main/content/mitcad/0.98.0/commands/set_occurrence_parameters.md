{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "set_occurrence_parameters",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/set_occurrence_parameters.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/set_occurrence_parameters.json)

Options of inserted components

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/set_occurrence_parameters.json)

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
| `set_occurrence_parameters` | `occurrence`, `parameters` (only the source's `per_occurrence` user parameters; null: the row's value) | as `set_component_parameters` with `occurrence`: the occurrence moves to the variant of those values |

## Options of inserted components

- **Options belong to the component.** All of its occurrences share them;
  a second configuration is a second component (both use one source).
  `set_component_parameters` with `occurrence` moves that occurrence to
  the component of the new values (one the design has, else a new one),
  and a component left without occurrences goes; without it, the
  component's variants change too. A source that keeps values per
  occurrence (`per_occurrence` user parameters) takes them with
  `set_occurrence_parameters`.

### A whole design linked with its components > Options of a linked tree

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
  are. The parts library has no design with components up to 2.13.0; a
  library of one's own may have one. Code:
  `core/model/src/document/link_tree_options.rs`,
  `core/model/src/document/component_options.rs` (`insert_library_read`),
  `core/model/src/document/component_reuse.rs`. Test:
  `core/model-tests/links/src/cut_length_trees_5168_tests.rs`.
