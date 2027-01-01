{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "move_drawing_views",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/move_drawing_views.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/move_drawing_views.json)

Views moved to another sheet

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/move_drawing_views.json)

## Native command JSON Schema

Moves views to another sheet of their drawing (mitcad#6961): the same views (ids, letters) with their annotations, sketches, drawn lines, breaks, local sections, labels and choices. Each keeps its place where it fits the sheet, else they go together clear of the other views. The views made from one stay and keep it as their parent: its cutting line, circle and letters stay on the parent's sheet, naming the other sheet. Leaders and offsets to a view left behind are removed. A revolved cross-section goes with its parent only; not on a cut sheet. One undo step; views on the sheet already change nothing. Result: drawing, sheet, views (those moved), links\_removed (how many leaders and offsets). Its reference: model\_reference \{"command": "move\_drawing\_views"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "move_drawing_views" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` sheet ` | ` integer ` | Yes | The sheet they go on, from 0 | minimum: ` 0 ` |
| ` views ` | ` array ` of (` integer `) | Yes | The views moved, by their ids in the drawing, on whichever sheets they are (the drawing query lists them) | minItems: ` 1 ` |


### Structure: ` views `

- ` Array item ` — ` integer `: minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "move_drawing_views",
    "drawing": "D1",
    "sheet": 1,
    "views": [
      3,
      4
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves views to another sheet of their drawing (mitcad#6961): the same views (ids, letters) with their annotations, sketches, drawn lines, breaks, local sections, labels and choices. Each keeps its place where it fits the sheet, else they go together clear of the other views. The views made from one stay and keep it as their parent: its cutting line, circle and letters stay on the parent's sheet, naming the other sheet. Leaders and offsets to a view left behind are removed. A revolved cross-section goes with its parent only; not on a cut sheet. One undo step; views on the sheet already change nothing. Result: drawing, sheet, views (those moved), links_removed (how many leaders and offsets). Its reference: model_reference {\"command\": \"move_drawing_views\"}.",
  "examples": [
    {
      "cmd": "move_drawing_views",
      "drawing": "D1",
      "sheet": 1,
      "views": [
        3,
        4
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "move_drawing_views"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "sheet": {
      "description": "The sheet they go on, from 0",
      "minimum": 0,
      "type": "integer"
    },
    "views": {
      "description": "The views moved, by their ids in the drawing, on whichever sheets they are (the drawing query lists them)",
      "items": {
        "minimum": 1,
        "type": "integer"
      },
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "views",
    "sheet"
  ],
  "title": "move_drawing_views",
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

Views moved to another sheet

| Command | Fields | Result |
|---|---|---|
| `move_drawing_views` | `drawing`, `views` (their ids, on whichever sheets), `sheet` (the sheet they go on, from 0) | `drawing`, `sheet`, `views` (those moved), `links_removed` (how many leaders and offsets were removed); undo step `Move view 3 to Sheet2 of Drawing1` or `Move 3 views to Sheet2 of Drawing1` |

## Views moved to another sheet

```json
{"cmd": "move_drawing_views", "drawing": "D1", "views": [3], "sheet": 1}
→ {"drawing": "D1", "sheet": 1, "views": [3], "links_removed": 0}
```

The view that moves is the same view, not a copy: it keeps its id and its
letter, its annotations with their inspection balloons, the fiducials on it,
its view sketches, drawn lines, breaks, local sections,
label, line styles and hidden marks, and the frame of a model space view its
layer and its lock. A linked drawing view moves too. Views on the sheet
already stay as they are; when none moves there is no undo step.

## 2D drafting: details of a model space view

`add_drawing_view` with `type` `detail` takes a model space viewport, or a
detail of one, as its `parent`:

- Moved to another sheet (`move_drawing_views`), it goes on showing and
  following the same place. The viewport's sheet keeps the circle and the
  letter with the detail's sheet named beside it, in `drafting_export_dxf`'s
  layouts too.
