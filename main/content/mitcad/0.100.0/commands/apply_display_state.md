{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "apply_display_state",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/apply_display_state.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/apply_display_state.json)

Display States

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/apply_display_state.json)

## Native command JSON Schema

Brings a Display State back in one undo step: the display as saved and the saved light bulbs of the items still there; items added after it keep theirs. Its reference: model\_reference \{"command": "apply\_display\_state"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "apply_display_state" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The Display State by its name | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "apply_display_state",
    "name": "Review"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Brings a Display State back in one undo step: the display as saved and the saved light bulbs of the items still there; items added after it keep theirs. Its reference: model_reference {\"command\": \"apply_display_state\"}.",
  "examples": [
    {
      "cmd": "apply_display_state",
      "name": "Review"
    }
  ],
  "properties": {
    "cmd": {
      "const": "apply_display_state"
    },
    "name": {
      "description": "The Display State by its name",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "apply_display_state",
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

Display States

| Command | Fields | Result |
|---|---|---|
| `apply_display_state` | `name` | undo step `Apply Display State Review` unless the display is already so |

### Display States > Display States in renders and exports

A Display State can be chosen where a picture or a drawing is made,
without applying it: the model works out the bodies the
state shows on copies of the display and the light bulbs
(`Document::display_state_instances`, `document/display_states.rs`), the
state put in as `apply_display_state` would put it: View › Show's kinds of
the design and of each occurrence, the folders' eyes, Isolate and the
light bulbs of the bodies and occurrences. The design's own display stays
as it is and no undo step is made. One function serves all of these:

| Where | How | |
|---|---|---|
| `instances` query | `"display_state": "Review"` | the placements the state shows, as `"shown": true` lists them once the state is applied; not with `hidden`. What `mitcad-cli render --display-state` renders (`docs/rendering.md`, "Final render") |
| render shot | the shot's `display_state` ([Render shots](#render-shots)) | the bodies a render through the shot shows (`mitcad-cli render --shot`); a state that is not there is refused when it is set |
| drawing view | a base view's `"subject": {"type": "display_state", "name": "Review"}` (`drawing-views.md`, "Base views") | the state's bodies in the drawing's component, worked out each time the view is drawn; its projected, section and detail views show them too |
| `export` | `"display_state": "Review"` (`import-export.md`, "Export of the visible bodies") | the visible bodies as the state shows them; stands for `visible`. MCP's `model_export` takes it too |

- **Renaming** a state renames it in the named views, the render shots
  and the drawing views that name it, in the same undo step.

- **Saving a state again** (`add_display_state` with `replace`) changes
  what the shots and views that name it show; nothing of theirs changes.

- **Deleting** a state is not refused: the named views drop it (they
  keep their cameras), while the render shots and drawing views keep its
  name and show the design's display. The `delete_display_state` answer
  lists them (`shots`, `drawing_views`) with a warning, each drawing view
  says in its `warnings` that its display state is gone, and
  `mitcad-cli render --shot` warns on stderr. Saving a state of that name
  again, or choosing another state or none (`edit_render_shot` with
  `display_state` null, `edit_drawing_view` with another `subject`), ends
  it. A shot whose state is gone still takes other edits (its camera).

- The `display_states` query lists with each state the shots
  (`shots`) and drawing views (`drawing_views`) that show by it.

- The design file keeps a shot's `display_state` and a view's subject
  with the rest of them; a design without them reads as before.

- The `drawings` query's sheet `contents` give a base view of a state
  its `display_state` and, once the state is deleted,
  `"display_state_gone": true`: the application's Drawings
  card marks such a view. The application chooses the states in the
  Render workspace's Frame stage, a base view's panel and File › Export
  (`app/COMMANDS.md`, "Display States for shots, drawing views and
  Export").
