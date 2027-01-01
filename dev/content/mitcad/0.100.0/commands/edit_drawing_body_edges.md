{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_drawing_body_edges",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_drawing_body_edges.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_drawing_body_edges.json)

Lines of a view \> Hidden and tangent edges per body

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_drawing_body_edges.json)

## Native command JSON Schema

Hidden and tangent edges per body in a view (mitcad#5158): whether the hidden lines and the tangent lines of a body, or of every body an occurrence places, are drawn, whatever the view's Hidden Edges and Tangent Edges say. A body's choice wins over its occurrence's; an occurrence's replaces the same choices within it. A field given as null follows the view again; reset removes the choice (an occurrence's with those within it). Every body the view shows still hides the others' lines. A base view, or a view with a style of its own; projected, section and detail views that take their parent's style take its choices. A section draws no hidden lines. One undo step. Result: drawing, view, body\_edges (the view's choices). Its reference: model\_reference \{"command": "edit\_drawing\_body\_edges"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_drawing_body_edges" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` view ` | ` integer ` | Yes | The view by its id in the drawing (the drawing query lists them) | minimum: ` 1 ` |
| ` body ` | ` string ` | No | The body (F2.b0) |  |
| ` hidden ` | ` boolean \| null ` | No | True: its hidden lines drawn; false: not; null: as the view's Hidden Edges; null sets it back to its default |  |
| ` occurrence ` | ` string ` | No | The occurrence path that places the body (O1/O4); alone, every body it places |  |
| ` reset ` | ` boolean ` | No | The view's own Hidden Edges and Tangent Edges again: the choice removed | default: ` false ` |
| ` tangent ` | ` boolean \| null ` | No | True: its tangent lines drawn; false: not; null: as the view's Tangent Edges; null sets it back to its default |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "body": "F6.b0",
    "cmd": "edit_drawing_body_edges",
    "drawing": "D1",
    "hidden": true,
    "occurrence": "O2",
    "view": 1
  },
  {
    "cmd": "edit_drawing_body_edges",
    "drawing": "D1",
    "occurrence": "O3",
    "tangent": false,
    "view": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Hidden and tangent edges per body in a view (mitcad#5158): whether the hidden lines and the tangent lines of a body, or of every body an occurrence places, are drawn, whatever the view's Hidden Edges and Tangent Edges say. A body's choice wins over its occurrence's; an occurrence's replaces the same choices within it. A field given as null follows the view again; reset removes the choice (an occurrence's with those within it). Every body the view shows still hides the others' lines. A base view, or a view with a style of its own; projected, section and detail views that take their parent's style take its choices. A section draws no hidden lines. One undo step. Result: drawing, view, body_edges (the view's choices). Its reference: model_reference {\"command\": \"edit_drawing_body_edges\"}.",
  "examples": [
    {
      "body": "F6.b0",
      "cmd": "edit_drawing_body_edges",
      "drawing": "D1",
      "hidden": true,
      "occurrence": "O2",
      "view": 1
    },
    {
      "cmd": "edit_drawing_body_edges",
      "drawing": "D1",
      "occurrence": "O3",
      "tangent": false,
      "view": 1
    }
  ],
  "properties": {
    "body": {
      "description": "The body (F2.b0)",
      "type": "string"
    },
    "cmd": {
      "const": "edit_drawing_body_edges"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "hidden": {
      "description": "True: its hidden lines drawn; false: not; null: as the view's Hidden Edges; null sets it back to its default",
      "type": [
        "boolean",
        "null"
      ]
    },
    "occurrence": {
      "description": "The occurrence path that places the body (O1/O4); alone, every body it places",
      "type": "string"
    },
    "reset": {
      "default": false,
      "description": "The view's own Hidden Edges and Tangent Edges again: the choice removed",
      "type": "boolean"
    },
    "tangent": {
      "description": "True: its tangent lines drawn; false: not; null: as the view's Tangent Edges; null sets it back to its default",
      "type": [
        "boolean",
        "null"
      ]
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
    "view"
  ],
  "title": "edit_drawing_body_edges",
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

Lines of a view > Hidden and tangent edges per body

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_body_edges` | `drawing`, `view`; what: `body` (`F6.b0`) with the `occurrence` path that places it, or an `occurrence` alone (every body it places); `hidden`, `tangent`: true draws them, false not, null follows the view again, a field left out stays as it is; or `reset: true` (Use View Style: the choice removed, an occurrence's with those of the bodies and occurrences within it) | `drawing`, `view`, `body_edges` (the view's choices as kept); undo step `Edit hidden and tangent edges in view 1 of Drawing1` or `Use view style in view 1 of Drawing1`; nothing changed, no step |

### Lines of a view > Hidden and tangent edges per body

```json
{"cmd": "edit_drawing_body_edges", "drawing": "D1", "view": 1, "body": "F6.b0", "occurrence": "O2", "hidden": true}
→ {"drawing": "D1", "view": 1, "body_edges": [{"body": "F6.b0", "occurrence": "O2", "hidden": true}]}
{"cmd": "edit_drawing_body_edges", "drawing": "D1", "view": 1, "occurrence": "O3", "tangent": false}
{"cmd": "edit_drawing_body_edges", "drawing": "D1", "view": 1, "body": "F6.b0", "occurrence": "O2", "hidden": null}
{"cmd": "edit_drawing_body_edges", "drawing": "D1", "view": 1, "occurrence": "O3", "reset": true}
```
