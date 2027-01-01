{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "reopen_comment",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/reopen_comment.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/reopen_comment.json)

Comments

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/reopen_comment.json)

## Native command JSON Schema

Opens a comment again, with an optional reply saying why. Its reference: model\_reference \{"command": "reopen\_comment"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "reopen_comment" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The comment (C3) | minLength: ` 1 ` |
| ` author ` | ` string ` | No | Set by MCP to the client's name; a value given is replaced |  |
| ` text ` | ` string ` | No | A reply saying why |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "reopen_comment",
    "id": "C1",
    "text": "The wall is still 2 mm"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Opens a comment again, with an optional reply saying why. Its reference: model_reference {\"command\": \"reopen_comment\"}.",
  "examples": [
    {
      "cmd": "reopen_comment",
      "id": "C1",
      "text": "The wall is still 2 mm"
    }
  ],
  "properties": {
    "author": {
      "description": "Set by MCP to the client's name; a value given is replaced",
      "type": "string"
    },
    "cmd": {
      "const": "reopen_comment"
    },
    "id": {
      "description": "The comment (C3)",
      "minLength": 1,
      "type": "string"
    },
    "text": {
      "description": "A reply saying why",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id"
  ],
  "title": "reopen_comment",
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

Comments

| Command | Fields | Result |
|---|---|---|
| `reopen_comment` | `id`, optional `text` (a reply saying why) and `author` | status `open`; undo step `Reopen C1`. An open comment without a `text` changes nothing; with one it gets the reply |

## Comments

**Editing.** A comment or one of its replies is edited after it was
written, whoever wrote it (the user or an agent): its text changed,
single images removed and new ones attached, in one command and one undo
step. Everything is checked before anything changes: a refusal leaves the
comment as it was, makes no undo step and uses no image id. The
refusals: `C1 has no reply 3 (replies are numbered from 1)`, `a comment
needs a text`, `a reply needs a text`, `C1 has no image A2`, `reply 1 of
C1 has no image A1`, `image A2 is removed more than once`, and without
any change asked `an edit gives a new text, images to attach or images to
remove`. Replacing an image is removing it and attaching another in the
same edit. What stays: the author and the time of the comment or reply,
its target and place, its other replies, the status and the resolution
(an addressed comment stays addressed after its text changes; opening it
again is `reopen_comment`'s), and the images kept, with their ids and
bytes. MCP passes the command as given (an edit names no author), and an
effective edit grows the `comments` revision, so a subscriber of
`mitcad://comments` hears of it.
