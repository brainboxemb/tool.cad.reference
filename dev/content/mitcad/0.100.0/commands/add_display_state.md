{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_display_state",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_display_state.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_display_state.json)

Display States

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_display_state.json)

## Native command JSON Schema

Saves the display as it is now as a Display State in the design: View \> Show's kinds (the whole design's and each occurrence's), the folders' eyes, Isolate, the Origin folder and the light bulbs of features, bodies and occurrences. One undo step unless nothing changes. Result: name. Its reference: model\_reference \{"command": "add\_display\_state"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_display_state" ` | Yes |  |  |
| ` name ` | ` string ` | No | Its name; the next free DisplayState\<n\> when left out |  |
| ` replace ` | ` boolean ` | No | Replace a state of the same name instead of refusing | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_display_state",
    "name": "Review"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Saves the display as it is now as a Display State in the design: View > Show's kinds (the whole design's and each occurrence's), the folders' eyes, Isolate, the Origin folder and the light bulbs of features, bodies and occurrences. One undo step unless nothing changes. Result: name. Its reference: model_reference {\"command\": \"add_display_state\"}.",
  "examples": [
    {
      "cmd": "add_display_state",
      "name": "Review"
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_display_state"
    },
    "name": {
      "description": "Its name; the next free DisplayState<n> when left out",
      "type": "string"
    },
    "replace": {
      "default": false,
      "description": "Replace a state of the same name instead of refusing",
      "type": "boolean"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "add_display_state",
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

Display States

| Command | Fields | Result |
|---|---|---|
| `add_display_state` | `name` (the next free `DisplayState<n>` when left out), `replace` (default false: a name in use is refused) | `name`; undo step `Add Display State Review` (`Change Display State Review` when replaced) unless nothing changes |

### Display States > Display States in renders and exports

A Display State can be chosen where a picture or a drawing is made,
without applying it: the model works out the bodies the
state shows on copies of the display and the light bulbs
(`Document::display_state_instances`, `document/display_states.rs`), the
state put in as `apply_display_state` would put it: View › Show's kinds of
the design and of each occurrence, the folders' eyes, Isolate and the
light bulbs of the bodies and occurrences. The design's own display stays
as it is and no undo step is made. One function serves all of these:

- **Saving a state again** (`add_display_state` with `replace`) changes
  what the shots and views that name it show; nothing of theirs changes.
