{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "cam_my_post_put",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/cam_my_post_put.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/cam_my_post_put.json)

CAM: posts, machines and tool libraries

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/cam_my_post_put.json)

## Native command JSON Schema

Puts a post of your own into the design as id, replacing the post of that id (its version one up when it changed); a machine's controller my:\<id\> then writes with it. Result: controller (my:\<id\>) and version (model\_reference \{"section": "CAM: posts of your own"\}). Its reference: model\_reference \{"command": "cam\_my\_post\_put"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_my_post_put" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The post's id in the design | pattern: ` "^[A-Za-z0-9_-]{1,64}$" ` |
| ` post ` | ` object ` | Yes | The post as cam\_my\_post\_template gives it: format mitcad-cam-post, revision, name, base and milling or turning with its lines |  |


### Structure: ` post `

- ` base ` — ` string `: The built-in dialect it was copied from
- ` format ` — ` "mitcad-cam-post" ` (required in this object)
- ` milling ` — ` object `
- ` name ` — ` string ` (required in this object): Its name
- ` revision ` — ` integer ` (required in this object): minimum: ` 1 `
- ` turning ` — ` object `
- ` version ` — ` integer `: minimum: ` 0 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_my_post_put",
    "id": "shop-grbl",
    "post": {
      "base": "grbl",
      "format": "mitcad-cam-post",
      "milling": {
        "extension": "nc"
      },
      "name": "Shop grbl",
      "revision": 1
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Puts a post of your own into the design as id, replacing the post of that id (its version one up when it changed); a machine's controller my:<id> then writes with it. Result: controller (my:<id>) and version (model_reference {\"section\": \"CAM: posts of your own\"}). Its reference: model_reference {\"command\": \"cam_my_post_put\"}.",
  "examples": [
    {
      "cmd": "cam_my_post_put",
      "id": "shop-grbl",
      "post": {
        "base": "grbl",
        "format": "mitcad-cam-post",
        "milling": {
          "extension": "nc"
        },
        "name": "Shop grbl",
        "revision": 1
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_my_post_put"
    },
    "id": {
      "description": "The post's id in the design",
      "pattern": "^[A-Za-z0-9_-]{1,64}$",
      "type": "string"
    },
    "post": {
      "description": "The post as cam_my_post_template gives it: format mitcad-cam-post, revision, name, base and milling or turning with its lines",
      "properties": {
        "base": {
          "description": "The built-in dialect it was copied from",
          "type": "string"
        },
        "format": {
          "const": "mitcad-cam-post",
          "type": "string"
        },
        "milling": {
          "type": "object"
        },
        "name": {
          "description": "Its name",
          "type": "string"
        },
        "revision": {
          "minimum": 1,
          "type": "integer"
        },
        "turning": {
          "type": "object"
        },
        "version": {
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "format",
        "revision",
        "name"
      ],
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "id",
    "post"
  ],
  "title": "cam_my_post_put",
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

CAM: posts, machines and tool libraries

| Command | Fields | Result |
|---|---|---|
| `cam_my_post_put` | `id` (letters, digits, `_`, `-`), `post` (as `cam_my_post_template` gives it: `{format: "mitcad-cam-post", revision, version, name, base, milling \| turning}`) | `{controller: "my:<id>", version}`: kept in the design, replacing the post of that id; its version one up when it changed, the same when it did not; undo `Set CAM Post`. Refused in words: a post a newer MitCad saved ("This post was saved by a newer MitCad, which writes programs in ways this MitCad does not know: it refuses to post with it rather than write the program differently."), settings this MitCad does not know, a value in braces its part does not have, a character a controller does not read, a tape mark inside a line, more than 64 posts, and the refusals of a milling post's own keys ([CAM: posts of your own](#cam-posts-of-your-own)) |

### CAM: posts, machines and tool libraries > CAM: posts of your own

- **Copies:** `cam_my_post_template` copies every milling dialect,
  MillenniumOS and Estlcam too, but `haas_pre_ngc`, and the turning
  dialects; `cam_my_post_put` keeps the post in the design,
  `cam_my_post_from_library` / `cam_my_post_to_library` move it between the
  design and a library.
