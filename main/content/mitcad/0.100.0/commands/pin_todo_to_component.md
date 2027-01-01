{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "pin_todo_to_component",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/pin_todo_to_component.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/pin_todo_to_component.json)

Notebook

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/pin_todo_to_component.json)

## Native command JSON Schema

Makes a to-do about a whole component; retarget\_comment makes it about anything else. Its reference: model\_reference \{"command": "pin\_todo\_to\_component"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "pin_todo_to_component" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The component (C2) |  |
| ` id ` | ` string ` | Yes | The to-do (C3) | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "pin_todo_to_component",
    "component": "C2",
    "id": "C3"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a to-do about a whole component; retarget_comment makes it about anything else. Its reference: model_reference {\"command\": \"pin_todo_to_component\"}.",
  "examples": [
    {
      "cmd": "pin_todo_to_component",
      "component": "C2",
      "id": "C3"
    }
  ],
  "properties": {
    "cmd": {
      "const": "pin_todo_to_component"
    },
    "component": {
      "description": "The component (C2)",
      "type": "string"
    },
    "id": {
      "description": "The to-do (C3)",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id",
    "component"
  ],
  "title": "pin_todo_to_component",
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

Notebook

| Command | Fields | Result |
|---|---|---|
| `pin_todo_to_component` | `id`, `component` | |

## Comments

| Field | Meaning |
|---|---|
| `id` | `C1`, `C2`, …: the next one is one past the largest ever used, so an id is not given again within the design (a design whose comments were all deleted starts again at `C1` when it is opened again). |
| `text` | what is asked, trimmed; not empty. |
| `target` | what it is pinned to (below), stored as given: names trimmed, the root's `component` and an empty `occurrence` left out. |
| `status` | `open`, `addressed` (the work is done, with a `resolution`) or `resolved` (the user accepted it). |
| `component` | only where it is about a whole component (`add_component_todo`, `pin_todo_to_component`): that component. `target` is then `{"design": true}`; `label` is the component's name, and `place` the middle of its bodies, its origin without one. |
| `orphaned` | the target is not found at the timeline marker (a feature removed the face, the feature was deleted or rolled back): the comment stays, at its last known `place`, until the target is found again or it is retargeted. A flag, not a status. |
| `author` | `user`, or an MCP client's name (`claude-code`): the MCP layer writes its client's name on every comment command, so a client cannot pose as the user. Left out in a command: `user`. |
| `resolution`, `addressed_by` | what was done and who wrote it, set by `address_comment`; kept when the comment is reopened, until the next address replaces them. |
| `replies` | `{"author", "text", "created"}` each, in order, with `attachments` where it has images. |
| `created` | when it was written, UTC `YYYY-MM-DDTHH:MM:SSZ`. |
| `attachments` | the comment's images, listed where it has any; see *Images* below. |
