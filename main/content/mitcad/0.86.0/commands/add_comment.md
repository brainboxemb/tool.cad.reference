{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "add_comment",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/add_comment.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/add_comment.json)

Comments

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/add_comment.json)

## Native command JSON Schema

Pins a comment to the model. Result: id, and attachments (the images' ids) when it has images. Its reference: model\_reference \{"command": "add\_comment"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_comment" ` | Yes |  |  |
| ` target ` | ` object ` | Yes | What the comment is pinned to: \{"feature"\}, \{"body"\} with face, edge or vertex, \{"sketch"\} with curve, point, constraint or dimension, \{"parameter"\}, \{"at": \[x, y, z\]\} (mm in its component's coordinates) with component, or \{"design": true\} (the whole design, also an empty one); occurrence places a body or a point's component |  |
| ` text ` | ` string ` | Yes | The comment |  |
| ` attachments ` | ` array ` of (` object `) | No | Images to attach: a picture of the place or of the result; comment\_attachment gives one back |  |
| ` author ` | ` string ` | No | Set by MCP to the client's name; a value given is replaced |  |


### Structure: ` attachments `

- ` Array item ` — ` object `
    - ` data ` — ` string ` (required in this object): The PNG or JPEG file's bytes in base64, at most 4 MB of file; minLength: ` 1 `
    - ` name ` — ` string `: The file's name, shown with the image (capture.png)

### Structure: ` target `

- ` at ` — ` array ` of (` number `): A free point, mm; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` body ` — ` string `: A body (F2.b0)
- ` component ` — ` string \| null `: The component a free point is in; left out, "" or null: the root
- ` constraint ` — ` string `: A sketch's constraint (k\<n\>)
- ` curve ` — ` string `: A sketch's curve (c\<n\>)
- ` design ` — ` true `: The whole design, alone: no place, never orphaned
- ` dimension ` — ` string `: A sketch's dimension (k\<n\>)
- ` edge ` — ` string `: An edge of the body, by its name
- ` face ` — ` string `: A face of the body, by its name
- ` feature ` — ` string `: A feature (F3)
- ` occurrence ` — ` string `: The occurrence that places the body or the point's component (O1/O4); "" the root's
- ` parameter ` — ` string `: A parameter, by its name
- ` point ` — ` string `: A sketch's point (p\<n\>)
- ` sketch ` — ` string `: A sketch (its uid), with one of curve, point, constraint and dimension
- ` vertex ` — ` string `: A vertex of the body, by its name

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_comment",
    "target": {
      "feature": "F2"
    },
    "text": "Make this wall 3 mm"
  },
  {
    "cmd": "add_comment",
    "target": {
      "parameter": "w"
    },
    "text": "Check this size"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Pins a comment to the model. Result: id, and attachments (the images' ids) when it has images. Its reference: model_reference {\"command\": \"add_comment\"}.",
  "examples": [
    {
      "cmd": "add_comment",
      "target": {
        "feature": "F2"
      },
      "text": "Make this wall 3 mm"
    },
    {
      "cmd": "add_comment",
      "target": {
        "parameter": "w"
      },
      "text": "Check this size"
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
      "const": "add_comment"
    },
    "target": {
      "additionalProperties": false,
      "description": "What the comment is pinned to: {\"feature\"}, {\"body\"} with face, edge or vertex, {\"sketch\"} with curve, point, constraint or dimension, {\"parameter\"}, {\"at\": [x, y, z]} (mm in its component's coordinates) with component, or {\"design\": true} (the whole design, also an empty one); occurrence places a body or a point's component",
      "properties": {
        "at": {
          "description": "A free point, mm",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "body": {
          "description": "A body (F2.b0)",
          "type": "string"
        },
        "component": {
          "description": "The component a free point is in; left out, \"\" or null: the root",
          "type": [
            "string",
            "null"
          ]
        },
        "constraint": {
          "description": "A sketch's constraint (k<n>)",
          "type": "string"
        },
        "curve": {
          "description": "A sketch's curve (c<n>)",
          "type": "string"
        },
        "design": {
          "const": true,
          "description": "The whole design, alone: no place, never orphaned",
          "type": "boolean"
        },
        "dimension": {
          "description": "A sketch's dimension (k<n>)",
          "type": "string"
        },
        "edge": {
          "description": "An edge of the body, by its name",
          "type": "string"
        },
        "face": {
          "description": "A face of the body, by its name",
          "type": "string"
        },
        "feature": {
          "description": "A feature (F3)",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrence that places the body or the point's component (O1/O4); \"\" the root's",
          "type": "string"
        },
        "parameter": {
          "description": "A parameter, by its name",
          "type": "string"
        },
        "point": {
          "description": "A sketch's point (p<n>)",
          "type": "string"
        },
        "sketch": {
          "description": "A sketch (its uid), with one of curve, point, constraint and dimension",
          "type": "string"
        },
        "vertex": {
          "description": "A vertex of the body, by its name",
          "type": "string"
        }
      },
      "type": "object"
    },
    "text": {
      "description": "The comment",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "text",
    "target"
  ],
  "title": "add_comment",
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
| `add_comment` | `text`, `target`, `author` (default `user`), optional `attachments` (images, below) | `id`, and `attachments` (the images' ids) when it has images; undo step `Add Comment C1` |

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

## Comments

**Images** (mitcad#2011, GitHub mitcad/Mitcad#402). A comment and each
reply may carry images: a picture of the place, marked up, or of the
result (an agent's too). `add_comment` and `reply_comment` take
`attachments`, `[{"data": "<base64>", "name": "capture.png"}]`: each a
PNG or JPEG file of at most 4 MB (`the image is 5.2 MB, more than the 4
MB a comment's image may be`; `only PNG and JPEG images can be attached,
and this one is BMP`; `image 2: …` for the second of several), its
`name` cut to the file's name (`image.png` when none). The images come
with their comment or reply in its one undo step. Each is listed as:

| Field | Meaning |
|---|---|
| `id` | `A1`, `A2`, …: one sequence for the design's images, one past the largest ever used, so an id is not given again within the design and stays the image's while it is there. |
| `media_type` | `image/png` or `image/jpeg`. |
| `width`, `height` | in pixels, from the file's header. |
| `bytes` | the file's size. |
| `sha256` | the file's SHA-256, hex. |
| `name` | the file's name, no folders. |
