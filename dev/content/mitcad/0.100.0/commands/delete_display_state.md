{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_display_state",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_display_state.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_display_state.json)

Display States

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_display_state.json)

## Native command JSON Schema

Deletes a Display State; the named views that brought it keep their cameras alone. Its reference: model\_reference \{"command": "delete\_display\_state"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_display_state" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The Display State by its name | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_display_state",
    "name": "Review"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a Display State; the named views that brought it keep their cameras alone. Its reference: model_reference {\"command\": \"delete_display_state\"}.",
  "examples": [
    {
      "cmd": "delete_display_state",
      "name": "Review"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_display_state"
    },
    "name": {
      "description": "The Display State by its name",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "delete_display_state",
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
| `delete_display_state` | `name` | undo step `Delete Display State Review`; the named views that brought it keep their cameras alone; with `shots` and `drawing_views` (`{"drawing", "view"}`) and a warning when render shots or drawing views show by it: they keep its name and show the design's display ([Display States in renders and exports](#display-states-in-renders-and-exports)) |

### Display States > Display States in renders and exports

A Display State can be chosen where a picture or a drawing is made,
without applying it: the model works out the bodies the
state shows on copies of the display and the light bulbs
(`Document::display_state_instances`, `document/display_states.rs`), the
state put in as `apply_display_state` would put it: View › Show's kinds of
the design and of each occurrence, the folders' eyes, Isolate and the
light bulbs of the bodies and occurrences. The design's own display stays
as it is and no undo step is made. One function serves all of these:

- **Deleting** a state is not refused: the named views drop it (they
  keep their cameras), while the render shots and drawing views keep its
  name and show the design's display. The `delete_display_state` answer
  lists them (`shots`, `drawing_views`) with a warning, each drawing view
  says in its `warnings` that its display state is gone, and
  `mitcad-cli render --shot` warns on stderr. Saving a state of that name
  again, or choosing another state or none (`edit_render_shot` with
  `display_state` null, `edit_drawing_view` with another `subject`), ends
  it. A shot whose state is gone still takes other edits (its camera).
