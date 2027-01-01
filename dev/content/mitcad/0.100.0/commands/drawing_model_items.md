{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drawing_model_items",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drawing_model_items.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drawing_model_items.json)

The model's items in drawing views

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drawing_model_items.json)

## Native command JSON Schema

The given views of a sheet (all its views when none are) retrieve the sketch dimensions and the model's annotations they see square on; true switches each on, false leaves it. One undo step. Its reference: model\_reference \{"command": "drawing\_model\_items"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drawing_model_items" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` model_annotations ` | ` boolean ` | No | The model's annotations | default: ` true ` |
| ` sheet ` | ` integer ` | No | The sheet, from 0 (default 0) | minimum: ` 0 ` |
| ` sketch_dimensions ` | ` boolean ` | No | Sketch dimensions | default: ` true ` |
| ` views ` | ` array ` of (` integer `) | No | The views by their ids; all the sheet's when left out |  |


### Structure: ` views `

- ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drawing_model_items",
    "drawing": "D1",
    "model_annotations": false,
    "views": [
      1,
      2
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The given views of a sheet (all its views when none are) retrieve the sketch dimensions and the model's annotations they see square on; true switches each on, false leaves it. One undo step. Its reference: model_reference {\"command\": \"drawing_model_items\"}.",
  "examples": [
    {
      "cmd": "drawing_model_items",
      "drawing": "D1",
      "model_annotations": false,
      "views": [
        1,
        2
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drawing_model_items"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "model_annotations": {
      "default": true,
      "description": "The model's annotations",
      "type": "boolean"
    },
    "sheet": {
      "description": "The sheet, from 0 (default 0)",
      "minimum": 0,
      "type": "integer"
    },
    "sketch_dimensions": {
      "default": true,
      "description": "Sketch dimensions",
      "type": "boolean"
    },
    "views": {
      "description": "The views by their ids; all the sheet's when left out",
      "items": {
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drawing_model_items",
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

The model's items in drawing views

| Command | Fields | Result |
|---|---|---|
| `drawing_model_items` | `drawing`, `sheet` (0), `views` (ids; all the sheet's when left out or empty), `sketch_dimensions`, `model_annotations` (each `true` when left out: switched on; `false` leaves it as it is) | `views` (those acted on), `switched` (those that changed); one undo step `Model Items on Sheet1 of Drawing1`, none when nothing changes; refused for a cut sheet, a view the sheet has not, and both `false` |

### Visibility and display > The eyes of a component's folders

- `annotations`: the root's Annotations folder in the Browser, which holds
  all the design's annotations (the `annotations` query's). Hidden, the
  application draws none of them in the view and none can be picked
  there; each one's own light bulb (`set_measurement_visible`,
  `edit_annotation`'s `visible`) stays as it is and can still be changed,
  and the `annotations` query lists them with their own `visible`. A
  drawing brings in the annotations by their own light bulbs
  (`drawing_model_items`), as a hidden Bodies folder leaves a drawing's
  bodies as they are. Kept in the file as `"display": {"folders": {"C0":
  {"annotations": true}}}`.
