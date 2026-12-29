{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "sketch.set_projection_link",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/sketch.set_projection_link.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/sketch.set_projection_link.json)

Projections \> Projection Link of projected geometry, and what a projection reused

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/sketch.set_projection_link.json)

## Native command JSON Schema

Projection Link: the Project results that list any of the entities follow their sources again (linked true) or keep their geometry where it is, fixed reference geometry, with their sources remembered (linked false); entity ids stay, so constraints and profiles that use them stay. Turning on needs a remembered source (a projection made linked, or with keep\_source); one that is gone or no longer matches its curves is refused in words and nothing changes. Section curves, a sketch's face outline, projections seen in a saved Position and projections linked to an assembly's file are not switched. One undo step. Result: changed (the entities), projections (how many), linked. Its reference: model\_reference \{"command": "sketch.set\_projection\_link"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_projection_link" ` | Yes |  |  |
| ` entities ` | ` array ` of (` string `) | Yes | Curves and points of the projections (c\<n\>, p\<n\>) |  |
| ` linked ` | ` boolean ` | Yes | Follow the source again; false keeps the geometry where it is | default: ` true ` |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` entities `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.set_projection_link",
    "entities": [
      "c4"
    ],
    "linked": false,
    "sketch": "F2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Projection Link: the Project results that list any of the entities follow their sources again (linked true) or keep their geometry where it is, fixed reference geometry, with their sources remembered (linked false); entity ids stay, so constraints and profiles that use them stay. Turning on needs a remembered source (a projection made linked, or with keep_source); one that is gone or no longer matches its curves is refused in words and nothing changes. Section curves, a sketch's face outline, projections seen in a saved Position and projections linked to an assembly's file are not switched. One undo step. Result: changed (the entities), projections (how many), linked. Its reference: model_reference {\"command\": \"sketch.set_projection_link\"}.",
  "examples": [
    {
      "cmd": "sketch.set_projection_link",
      "entities": [
        "c4"
      ],
      "linked": false,
      "sketch": "F2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.set_projection_link"
    },
    "entities": {
      "description": "Curves and points of the projections (c<n>, p<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "linked": {
      "default": true,
      "description": "Follow the source again; false keeps the geometry where it is",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "entities",
    "linked"
  ],
  "title": "sketch.set_projection_link",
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

Projections > Projection Link of projected geometry, and what a projection reused

| Command | Fields | Result |
|---|---|---|
| `sketch.set_projection_link` | `sketch`; `entities` (curves and points of the projections, `c<n>`, `p<n>`); `linked` (required: true follows the source again, false keeps the geometry where it is) | the sketch edit's report with `changed` (the entities of the projections that changed), `projections` (how many) and `linked`; one undo step, `Projection Link Off in <sketch>` or `Projection Link On in <sketch>` |

### Projections > Projection Link of projected geometry, and what a projection reused

```json
{"cmd": "sketch.project", "sketch": "F2", "source": {"sketch": "F1", "curve": "c5"},
 "linked": false, "keep_source": true}
{"cmd": "sketch.set_projection_link", "sketch": "F2", "entities": ["c9"], "linked": true}
```

- **`sketch.set_projection_link`**: every Project result of the sketch that
  lists one of `entities` keeps its entities where they are and does not
  follow its source (`linked` false; the record moves to
  `unlinked_projections`), or follows it again (`linked` true; the record
  moves back to `projections`, the last ones). Entity ids stay, so the
  constraints, dimensions and profiles that use them stay; turned on, the
  entities move to where the source is at the next evaluation, each the
  fresh curve of its kind most like it, as a linked projection follows.
