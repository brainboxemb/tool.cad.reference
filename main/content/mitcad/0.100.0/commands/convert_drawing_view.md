{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "convert_drawing_view",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/convert_drawing_view.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/convert_drawing_view.json)

Converting views

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/convert_drawing_view.json)

## Native command JSON Schema

Converts a view with everything on it kept (dimensions, notes, breaks, the views from it), one undo step (mitcad#6966). to base: a projected view becomes a base view that looks, draws and stands as before, so that deleting its old parent leaves it. to projected: a base view becomes a projected view of parent and moves onto its line (drawn as before, its own breaks kept); refused unless a view projected from parent to one side would look the same way and show the same, and when parent comes from the view itself. Result: drawing, view, type; to projected also parent, side. Its reference: model\_reference \{"command": "convert\_drawing\_view"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "convert_drawing_view" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` to ` | ` string ` | Yes | What it becomes: base (of a projected view) or projected (of a base view) | enum: ` ["base", "projected"] ` |
| ` view ` | ` integer ` | Yes | The view by its id in the drawing (the drawing query lists them) | minimum: ` 1 ` |
| ` parent ` | ` integer ` | No | to projected: the view on the same sheet it is to come from | minimum: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "convert_drawing_view",
    "drawing": "D1",
    "to": "base",
    "view": 2
  },
  {
    "cmd": "convert_drawing_view",
    "drawing": "D1",
    "parent": 1,
    "to": "projected",
    "view": 3
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Converts a view with everything on it kept (dimensions, notes, breaks, the views from it), one undo step (mitcad#6966). to base: a projected view becomes a base view that looks, draws and stands as before, so that deleting its old parent leaves it. to projected: a base view becomes a projected view of parent and moves onto its line (drawn as before, its own breaks kept); refused unless a view projected from parent to one side would look the same way and show the same, and when parent comes from the view itself. Result: drawing, view, type; to projected also parent, side. Its reference: model_reference {\"command\": \"convert_drawing_view\"}.",
  "examples": [
    {
      "cmd": "convert_drawing_view",
      "drawing": "D1",
      "to": "base",
      "view": 2
    },
    {
      "cmd": "convert_drawing_view",
      "drawing": "D1",
      "parent": 1,
      "to": "projected",
      "view": 3
    }
  ],
  "properties": {
    "cmd": {
      "const": "convert_drawing_view"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "parent": {
      "description": "to projected: the view on the same sheet it is to come from",
      "minimum": 1,
      "type": "integer"
    },
    "to": {
      "description": "What it becomes: base (of a projected view) or projected (of a base view)",
      "enum": [
        "base",
        "projected"
      ],
      "type": "string"
    },
    "view": {
      "description": "The view by its id in the drawing (the drawing query lists them)",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "view",
    "to"
  ],
  "title": "convert_drawing_view",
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

Converting views

| Command | Fields | Result |
|---|---|---|
| `convert_drawing_view` | `drawing`, `view`, `to`: `"base"` (a projected view) or `"projected"` (a base view), then with `parent`: the view on the same sheet it is to come from | `drawing`, `view`, `type`; to projected also `parent` and `side` |

## Converting views

A projected view may be made a base view of its own, and a base view a
projected view of another view, with everything on it kept:

```json
{"cmd": "convert_drawing_view", "drawing": "D1", "view": 2, "to": "base"}
→ {"drawing": "D1", "view": 2, "type": "base"}
{"cmd": "convert_drawing_view", "drawing": "D1", "view": 3, "to": "projected", "parent": 1}
→ {"drawing": "D1", "view": 3, "type": "projected", "parent": 1, "side": "right"}
```

One undo step: `Convert view 2 of Drawing1 to a base view`, `Convert view 3
of Drawing1 to a projected view`. The view keeps its id, what it draws, its
label, annotations, sketches, local sections, line styles, center marks and
settings, and the views projected, sectioned or detailed from it.
