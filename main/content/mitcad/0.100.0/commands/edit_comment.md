{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_comment",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_comment.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_comment.json)

Comments

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_comment.json)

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
| `edit_comment` | `id`; `reply` (optional: the reply to edit, from 1 as the `comments` query lists them; left out: the comment itself); at least one of `text` (the new text, trimmed, not empty; left out, the text stays), `attachments` (images to attach after the ones it keeps, as `add_comment` takes them) and `remove_attachments` (images of that comment or reply to remove, `["A2"]`, each one it has, once) | `changed` (false when nothing changes: the same text, nothing removed or attached), and `attachments` (the new images' ids, the next ones of the design's sequence) when it attached any; undo step `Edit Comment C1` or `Edit Reply to C1`, none when nothing changes |

## Comments

```json
{"cmd": "edit_comment", "id": "C1", "reply": 1, "text": "Like this one",
 "remove_attachments": ["A2"],
 "attachments": [{"data": "<base64>", "name": "better.png"}]}
→ {"changed": true, "attachments": ["A6"]}
```

(`{"cmd": "edit_comment", "id": "C1", "text": "…"}` changes the comment's
text and answers `changed` alone.)

**Images.** A comment and each reply may carry images: a picture of the
place, marked up, or of the result (an agent's too). `add_comment`,
`reply_comment` and `edit_comment` take `attachments`, `[{"data":
"<base64>", "name": "capture.png"}]`: each a PNG or JPEG file of at most
4 MB (`the image is 5.2 MB, more than the 4 MB a comment's image may
be`; `only PNG and JPEG images can be attached, and this one is BMP`;
`image 2: …` for the second of several), its `name` cut to the file's
name (`image.png` when none). The images come with their comment or reply
in its one undo step. A refused image refuses its command: nothing of it
is added. Each is listed as:

| Field | Meaning |
|---|---|
| `id` | `A1`, `A2`, …: one sequence for the design's images, one past the largest ever used, so an id is not given again within the design and stays the image's while it is there. |
| `media_type` | `image/png` or `image/jpeg`. |
| `width`, `height` | in pixels, from the file's header. |
| `bytes` | the file's size. |
| `sha256` | the file's SHA-256, hex. |
| `name` | the file's name, no folders. |

### Project and Design Instructions > AI assistant content: what an assistant may read

Instructions, comments, replies, resolutions, comment images and the
Notebook's pages and files are text and pictures from whoever wrote the design or the project, and may hold
indirect prompt injections. MitCad discloses none of it to an assistant
(external MCP clients, the integrated chat, the headless server) until
the user approved that exact content on this computer
(`core/mcp/src/agent_content.rs`):

- **Approvals** bind the item's source (the design's file or the
  project's folder on this computer, never an id written in the file),
  the item and its digest. They are kept in the user's own file
  (`agent-approvals.json` in MitCad's configuration folder, or
  `MITCAD_AGENT_APPROVALS`), never in a design or a project, and never
  published. A copy, a download or a publication is another source:
  nothing approved. Changed text (an `edit_comment` keeps the author, so
  an author never vouches for the text), a synchronized change, a new
  reply or image: a new digest, pending again. Moving a comment's target
  or any geometry edit changes no item.
