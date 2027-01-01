{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_render_shot",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_render_shot.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_render_shot.json)

Render settings \> Render shots

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_render_shot.json)

## Native command JSON Schema

Changes the given fields of a shot: name renames it, the camera's fields move it (null: the field's default). Result: changed. Its reference: model\_reference \{"command": "edit\_render\_shot"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_render_shot" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The shot (shot1); needed |  |
| ` display_state ` | ` string \| null ` | No | The display state whose bodies the image shows, by name, without applying it; null or left out: the bodies the design shows |  |
| ` eye ` | ` array ` of (` number `) | No | Where the camera is, mm | minItems: ` 3 `; maxItems: ` 3 ` |
| ` height ` | ` number ` | No | How much of the design the image shows: its height at the target, mm |  |
| ` name ` | ` string ` | No | Its name, unique among the shots (Shot\<n\> when left out) |  |
| ` perspective ` | ` boolean ` | No | A perspective projection; orthographic when false | default: ` true ` |
| ` target ` | ` array ` of (` number `) | No | The point it looks at, mm | minItems: ` 3 `; maxItems: ` 3 ` |
| ` up ` | ` array ` of (` number `) | No | Upwards in the image, a vector not along the line of sight | minItems: ` 3 `; maxItems: ` 3 ` |


### Structure: ` eye `

- ` Array item ` — ` number `

### Structure: ` target `

- ` Array item ` — ` number `

### Structure: ` up `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_render_shot",
    "id": "shot1",
    "name": "Front"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes the given fields of a shot: name renames it, the camera's fields move it (null: the field's default). Result: changed. Its reference: model_reference {\"command\": \"edit_render_shot\"}.",
  "examples": [
    {
      "cmd": "edit_render_shot",
      "id": "shot1",
      "name": "Front"
    }
  ],
  "properties": {
    "cmd": {
      "const": "edit_render_shot"
    },
    "display_state": {
      "description": "The display state whose bodies the image shows, by name, without applying it; null or left out: the bodies the design shows",
      "type": [
        "string",
        "null"
      ]
    },
    "eye": {
      "description": "Where the camera is, mm",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "height": {
      "description": "How much of the design the image shows: its height at the target, mm",
      "type": "number"
    },
    "id": {
      "description": "The shot (shot1); needed",
      "type": "string"
    },
    "name": {
      "description": "Its name, unique among the shots (Shot<n> when left out)",
      "type": "string"
    },
    "perspective": {
      "default": true,
      "description": "A perspective projection; orthographic when false",
      "type": "boolean"
    },
    "target": {
      "description": "The point it looks at, mm",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "up": {
      "description": "Upwards in the image, a vector not along the line of sight",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "id"
  ],
  "title": "edit_render_shot",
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

Render settings > Render shots

| Command | Fields | Result |
|---|---|---|
| `edit_render_shot` | `id`, the fields that change (`null`: the field's default): `name` renames, the camera's fields move it (the workspace's Update to View) | `changed`; undo step `Rename Shot <old> to <new>` or `Change Shot <name>` unless nothing changes |

### Display States > Display States in renders and exports

A Display State can be chosen where a picture or a drawing is made,
without applying it: the model works out the bodies the
state shows on copies of the display and the light bulbs
(`Document::display_state_instances`, `document/display_states.rs`), the
state put in as `apply_display_state` would put it: View › Show's kinds of
the design and of each occurrence, the folders' eyes, Isolate and the
light bulbs of the bodies and occurrences. The design's own display stays
as it is and no undo step is made. One function serves all of these:

- **Deleting** a state is not refused: the named views drop it (they
  keep their cameras), while the render shots and drawing views keep its
  name and show the design's display. The `delete_display_state` answer
  lists them (`shots`, `drawing_views`) with a warning, each drawing view
  says in its `warnings` that its display state is gone, and
  `mitcad-cli render --shot` warns on stderr. Saving a state of that name
  again, or choosing another state or none (`edit_render_shot` with
  `display_state` null, `edit_drawing_view` with another `subject`), ends
  it. A shot whose state is gone still takes other edits (its camera).
