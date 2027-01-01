{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_component_todo",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_component_todo.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_component_todo.json)

Notebook

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_component_todo.json)

## Native command JSON Schema

Adds a to-do about a whole component, on its To-dos page; add\_comment adds one about anything else. Result: id. Its reference: model\_reference \{"command": "add\_component\_todo"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_component_todo" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The component (C2) |  |
| ` text ` | ` string ` | Yes | What has to change |  |
| ` attachments ` | ` array ` of (` object `) | No | Images to attach: a picture of the place or of the result; comment\_attachment gives one back |  |
| ` author ` | ` string ` | No | Set by MCP to the client's name; a value given is replaced |  |


### Structure: ` attachments `

- ` Array item ` — ` object `
    - ` data ` — ` string ` (required in this object): The PNG or JPEG file's bytes in base64, at most 4 MB of file; minLength: ` 1 `
    - ` name ` — ` string `: The file's name, shown with the image (capture.png)

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_component_todo",
    "component": "C2",
    "text": "Make it in one piece"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a to-do about a whole component, on its To-dos page; add_comment adds one about anything else. Result: id. Its reference: model_reference {\"command\": \"add_component_todo\"}.",
  "examples": [
    {
      "cmd": "add_component_todo",
      "component": "C2",
      "text": "Make it in one piece"
    }
  ],
  "properties": {
    "attachments": {
      "description": "Images to attach: a picture of the place or of the result; comment_attachment gives one back",
      "items": {
        "additionalProperties": false,
        "properties": {
          "data": {
            "description": "The PNG or JPEG file's bytes in base64, at most 4 MB of file",
            "minLength": 1,
            "type": "string"
          },
          "name": {
            "description": "The file's name, shown with the image (capture.png)",
            "type": "string"
          }
        },
        "required": [
          "data"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "author": {
      "description": "Set by MCP to the client's name; a value given is replaced",
      "type": "string"
    },
    "cmd": {
      "const": "add_component_todo"
    },
    "component": {
      "description": "The component (C2)",
      "type": "string"
    },
    "text": {
      "description": "What has to change",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "component",
    "text"
  ],
  "title": "add_component_todo",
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
| `add_component_todo` | `component`, `text`, `author`, `attachments` | `id` (`C3`) |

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
