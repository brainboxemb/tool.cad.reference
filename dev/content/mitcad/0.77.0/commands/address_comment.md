{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "address_comment",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/address_comment.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/address_comment.json)

Comments

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/address_comment.json)

## Native command JSON Schema

Marks an open comment addressed, saying what was done; put it in the same model\_command array as the change. Resolving is left to the user. Its reference: model\_reference \{"command": "address\_comment"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "address_comment" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The comment (C3) | minLength: ` 1 ` |
| ` resolution ` | ` string ` | Yes | What was done, briefly | minLength: ` 1 ` |
| ` author ` | ` string ` | No | Set by MCP to the client's name; a value given is replaced |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "address_comment",
    "id": "C3",
    "resolution": "Made the hole an M6 thread"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Marks an open comment addressed, saying what was done; put it in the same model_command array as the change. Resolving is left to the user. Its reference: model_reference {\"command\": \"address_comment\"}.",
  "examples": [
    {
      "cmd": "address_comment",
      "id": "C3",
      "resolution": "Made the hole an M6 thread"
    }
  ],
  "properties": {
    "author": {
      "description": "Set by MCP to the client's name; a value given is replaced",
      "type": "string"
    },
    "cmd": {
      "const": "address_comment"
    },
    "id": {
      "description": "The comment (C3)",
      "minLength": 1,
      "type": "string"
    },
    "resolution": {
      "description": "What was done, briefly",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id",
    "resolution"
  ],
  "title": "address_comment",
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

Comments

| Command | Fields | Result |
|---|---|---|
| `address_comment` | `id`, `resolution` (not empty), `author` | status `addressed` with its `resolution` and `addressed_by`; undo step `Address C1`, none when it is addressed so already. A resolved comment is refused (`C1 is resolved: reopen it first`) |

## Comments

| Field | Meaning |
|---|---|
| `id` | `C1`, `C2`, …: the next one is one past the largest ever used, so an id is not given again within the design (a design whose comments were all deleted starts again at `C1` when it is opened again). |
| `text` | what is asked, trimmed; not empty. |
| `target` | what it is pinned to (below), stored as given: names trimmed, the root's `component` and an empty `occurrence` left out. |
| `status` | `open`, `addressed` (the work is done, with a `resolution`) or `resolved` (the user accepted it). |
| `orphaned` | the target is not found at the timeline marker (a feature removed the face, the feature was deleted or rolled back): the comment stays, at its last known `place`, until the target is found again or it is retargeted. A flag, not a status. |
| `author` | `user`, or an MCP client's name (`claude-code`): the MCP layer writes its client's name on every comment command, so a client cannot pose as the user. Left out in a command: `user`. |
| `resolution`, `addressed_by` | what was done and who wrote it, set by `address_comment`; kept when the comment is reopened, until the next address replaces them. |
| `replies` | `{"author", "text", "created"}` each, in order, with `attachments` where it has images. |
| `created` | when it was written, UTC `YYYY-MM-DDTHH:MM:SSZ`. |
| `attachments` | the comment's images (mitcad#2011), listed where it has any; see *Images* below. |

Several commands in one array are each their own step, as any array's;
MCP's `model_command` merges an array's steps into one (`merge_undo`), so
an agent's model change and its `address_comment` in one array undo and
redo together.

Tests: `core/model-tests/analysis/src/comment_tests.rs` (add, reply,
address, resolve, reopen and delete with their undo steps and the
filters; every kind of target with its label and place, and the
refusals; undo, redo and `revision`; saved and read back; an orphan after
a shell removes its face, and retargeting; a model change and its
`address_comment` in one merged array undone as one step; a comment on
the whole design in an empty design through every command, model
changes, a save and a reload, mitcad#2010; images on a comment and a
reply, removed, undone and redone, saved and read back, bytes that do not
match refused on load, an image over the limit refused, and the query's
bytes equal to the stored ones, mitcad#2011),
`document::comments::tests` (the targets' forms, the ids).
