{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "set_occurrence_visible",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/set_occurrence_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/set_occurrence_visible.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/set_occurrence_visible.json)

## Native command JSON Schema

Shows or hides an occurrence, or makes its visibility follow a condition. Its reference: model\_reference \{"command": "set\_occurrence\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_occurrence_visible" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4) |  |
| ` expression ` | ` string ` | No | Instead of visible: a condition it is shown while it holds (Holes = 'Yes'); "" removes it |  |
| ` visible ` | ` boolean ` | No | Shown or hidden |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_occurrence_visible",
    "occurrence": "O1",
    "visible": false
  },
  {
    "cmd": "set_occurrence_visible",
    "expression": "w > 40 mm",
    "occurrence": "O1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Shows or hides an occurrence, or makes its visibility follow a condition. Its reference: model_reference {\"command\": \"set_occurrence_visible\"}.",
  "examples": [
    {
      "cmd": "set_occurrence_visible",
      "occurrence": "O1",
      "visible": false
    },
    {
      "cmd": "set_occurrence_visible",
      "expression": "w > 40 mm",
      "occurrence": "O1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_occurrence_visible"
    },
    "expression": {
      "description": "Instead of visible: a condition it is shown while it holds (Holes = 'Yes'); \"\" removes it",
      "type": "string"
    },
    "occurrence": {
      "description": "The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4)",
      "type": "string"
    },
    "visible": {
      "description": "Shown or hidden",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "occurrence"
  ],
  "title": "set_occurrence_visible",
  "type": "object",
  "x-mitcad-restrictions": [
    "One of visible and expression, not both.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `set_occurrence_visible` | `occurrence`, `visible`, or `expression` (a condition; [Bindings](commands-2.md#bindings-values-from-expressions)) | |

Bindings: values from expressions

| Command | `expression` | Undo step |
|---|---|---|
| `set_occurrence_visible` | a condition: shown while it holds | `Show Board:1 When` |

### Commands > Visibility and display

- Occurrences have `set_occurrence_visible` ([Components and
  occurrences](#components-and-occurrences)).

#### Commands > Visibility and display > Transparent bodies and occurrences

| Command | Fields | Result |
|---|---|---|
| `set_body_transparent` | `uid`, `transparent` | undo step `Make Body1 Transparent` / `Make Body1 Opaque` unless nothing changes; nothing recomputed; the body must exist at the marker |
| `set_occurrence_transparent` | `occurrence` (uid, name or path, as for `set_occurrence_visible`), `transparent` | undo step `Make Bracket:1 Transparent` / `Make Bracket:1 Opaque` unless nothing changes; nothing recomputed |
