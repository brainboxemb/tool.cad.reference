{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "remove_comment_attachment",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/remove_comment_attachment.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/remove_comment_attachment.json)

Comments

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/remove_comment_attachment.json)

## Native command JSON Schema

Removes an image from a comment or one of its replies; its id is not given again. Its reference: model\_reference \{"command": "remove\_comment\_attachment"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "remove_comment_attachment" ` | Yes |  |  |
| ` comment ` | ` string ` | Yes | The comment (C3) | minLength: ` 1 ` |
| ` id ` | ` string ` | Yes | The image (A2), as the comments query lists it | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "remove_comment_attachment",
    "comment": "C1",
    "id": "A2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes an image from a comment or one of its replies; its id is not given again. Its reference: model_reference {\"command\": \"remove_comment_attachment\"}.",
  "examples": [
    {
      "cmd": "remove_comment_attachment",
      "comment": "C1",
      "id": "A2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "remove_comment_attachment"
    },
    "comment": {
      "description": "The comment (C3)",
      "minLength": 1,
      "type": "string"
    },
    "id": {
      "description": "The image (A2), as the comments query lists it",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "comment",
    "id"
  ],
  "title": "remove_comment_attachment",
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
| `remove_comment_attachment` | `comment`, `id` (`A2`) | the image goes from the comment or the reply it is on; undo step `Remove Image`; its id is not given again |

## Editing comments and replies

What stays: the author and the time of the comment or reply, its target
and place, its other replies, the status and the resolution (an addressed
comment stays addressed after its text changes; opening it again is
`reopen_comment`'s), and the images kept, with their ids and bytes. A
command with only `id` and `text` (`{"cmd": "edit_comment", "id": "C1",
"text": "…"}`) changes the comment's text and answers `changed` alone.
MCP passes the command as given (an edit names no author), and an
effective edit grows the `comments` revision, so a subscriber of
`mitcad://comments` hears of it. `remove_comment_attachment` removes one
image alone (the image viewer's Remove Image).
