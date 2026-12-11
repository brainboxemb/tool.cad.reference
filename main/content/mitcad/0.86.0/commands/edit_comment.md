{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "edit_comment",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/edit_comment.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/edit_comment.json)

Comments

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/edit_comment.json)

## Native command JSON Schema

Edits a comment or, with reply, one of its replies: its text, images removed and images attached after the ones it keeps, all checked first and one undo step; give at least one of text, attachments and remove\_attachments. The author, the time, the target, the status and the resolution stay; kept images keep their ids. Result: changed (false when nothing changes), and attachments (the new images' ids) when it attached any. Its reference: model\_reference \{"command": "edit\_comment"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_comment" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The comment (C3) | minLength: ` 1 ` |
| ` attachments ` | ` array ` of (` object `) | No | Images to attach: a picture of the place or of the result; comment\_attachment gives one back |  |
| ` remove_attachments ` | ` array ` of (` string `) | No | Images of this comment or reply to remove (A2), as the comments query lists them; replace an image by removing it and attaching another |  |
| ` reply ` | ` integer ` | No | The reply to edit, from 1 as the comments query lists them; left out: the comment itself | minimum: ` 1 ` |
| ` text ` | ` string ` | No | Its new text; left out: the text stays |  |


### Structure: ` attachments `

- ` Array item ` — ` object `
    - ` data ` — ` string ` (required in this object): The PNG or JPEG file's bytes in base64, at most 4 MB of file; minLength: ` 1 `
    - ` name ` — ` string `: The file's name, shown with the image (capture.png)

### Structure: ` remove_attachments `

- ` Array item ` — ` string `: minLength: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_comment",
    "id": "C1",
    "text": "Make this wall 4 mm"
  },
  {
    "cmd": "edit_comment",
    "id": "C1",
    "remove_attachments": [
      "A3"
    ],
    "reply": 2
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Edits a comment or, with reply, one of its replies: its text, images removed and images attached after the ones it keeps, all checked first and one undo step; give at least one of text, attachments and remove_attachments. The author, the time, the target, the status and the resolution stay; kept images keep their ids. Result: changed (false when nothing changes), and attachments (the new images' ids) when it attached any. Its reference: model_reference {\"command\": \"edit_comment\"}.",
  "examples": [
    {
      "cmd": "edit_comment",
      "id": "C1",
      "text": "Make this wall 4 mm"
    },
    {
      "cmd": "edit_comment",
      "id": "C1",
      "remove_attachments": [
        "A3"
      ],
      "reply": 2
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
    "cmd": {
      "const": "edit_comment"
    },
    "id": {
      "description": "The comment (C3)",
      "minLength": 1,
      "type": "string"
    },
    "remove_attachments": {
      "description": "Images of this comment or reply to remove (A2), as the comments query lists them; replace an image by removing it and attaching another",
      "items": {
        "minLength": 1,
        "type": "string"
      },
      "type": "array"
    },
    "reply": {
      "description": "The reply to edit, from 1 as the comments query lists them; left out: the comment itself",
      "minimum": 1,
      "type": "integer"
    },
    "text": {
      "description": "Its new text; left out: the text stays",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id"
  ],
  "title": "edit_comment",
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
| `edit_comment` | `id`, and at least one of `text`, `attachments` (images to add) and `remove_attachments` (`["A2"]`); optional `reply` (from 1) for one of its replies (mitcad#3549) | `changed`, and `attachments` (the new images' ids) when it added any; undo step `Edit Comment C1` or `Edit Reply to C1`, none when nothing changes |

## Editing comments and replies

A comment or one of its replies is edited after it was written, whoever
wrote it (the user or an agent): its text changed, single images removed
and new ones attached, in one command and one undo step.
`edit_comment` (the comments' table in `commands-2.md`, "Comments") takes:

| Field | Meaning |
|---|---|
| `id` | The comment (`C1`). |
| `reply` | Optional: the reply to edit, from 1 as the `comments` query lists them; left out: the comment itself. `C1 has no reply 3 (replies are numbered from 1)`. |
| `text` | Optional: the new text, trimmed, not empty (`a comment needs a text`, `a reply needs a text`); left out, the text stays. |
| `remove_attachments` | Optional: images of that comment or reply to remove (`["A2"]`), each one it has, once (`C1 has no image A2`, `reply 1 of C1 has no image A1`, `image A2 is removed more than once`). |
| `attachments` | Optional: images to attach after the ones it keeps, as `add_comment` takes them (a PNG or JPEG file of at most 4 MB each). |

```json
{"cmd": "edit_comment", "id": "C1", "reply": 1, "text": "Like this one",
 "remove_attachments": ["A2"],
 "attachments": [{"data": "<base64>", "name": "better.png"}]}
→ {"changed": true, "attachments": ["A6"]}
```

Code: `core/model/src/document/comments.rs` (`Document::edit_comment_entry`,
`CommentEdit`), `core/model-api/src/comments.rs` (the command),
`core/mcp/src/schemas/data.rs` (its schema). Tests:
`core/model-tests/api/src/comment_edit_3549_tests.rs` (text-only,
image-only and combined edits of a comment and of a user's and an agent's
reply, undo and redo, refusals leaving the entry intact, ids after saving
and reading back, the revision and a live MCP subscriber).
