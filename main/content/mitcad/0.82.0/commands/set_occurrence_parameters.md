{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "set_occurrence_parameters",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/set_occurrence_parameters.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/set_occurrence_parameters.json)

Options of inserted components

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/set_occurrence_parameters.json)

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
| `set_occurrence_parameters` | (mitcad#2691) `occurrence`, `parameters` (only the source's `per_occurrence` user parameters; null: the row's value) | as `set_component_parameters` with `occurrence`; the occurrence moves to the variant of those values |
| `set_component_parameters`, `set_occurrence_parameters` | (mitcad#2691) | a name the model gave follows the values (`Cable box 60 (A)` with Width 80: `Cable box 80 (A)`); a name typed stays. In a design not saved yet a linked file is read from the folder its insert's `base` gave |
