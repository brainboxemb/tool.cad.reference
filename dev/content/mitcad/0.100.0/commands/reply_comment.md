{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "reply_comment",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/reply_comment.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/reply_comment.json)

Comments

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/reply_comment.json)

## Native command JSON Schema

Replies to a comment; its status stays. Result: reply (its number from 1), and attachments (the images' ids) when it has images. Its reference: model\_reference \{"command": "reply\_comment"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "reply_comment" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The comment (C3) | minLength: ` 1 ` |
| ` text ` | ` string ` | Yes | The reply |  |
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
    "cmd": "reply_comment",
    "id": "C1",
    "text": "Done in Extrude2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Replies to a comment; its status stays. Result: reply (its number from 1), and attachments (the images' ids) when it has images. Its reference: model_reference {\"command\": \"reply_comment\"}.",
  "examples": [
    {
      "cmd": "reply_comment",
      "id": "C1",
      "text": "Done in Extrude2"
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
      "const": "reply_comment"
    },
    "id": {
      "description": "The comment (C3)",
      "minLength": 1,
      "type": "string"
    },
    "text": {
      "description": "The reply",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id",
    "text"
  ],
  "title": "reply_comment",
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
| `reply_comment` | `id`, `text`, `author`, optional `attachments` | `reply` (its number from 1), and `attachments` when it has images; undo step `Reply to C1`; the status stays |

## Comments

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
