{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_drawing_link",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_drawing_link.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_drawing_link.json)

Leaders and offsets between a sheet's views \> \`edit\_drawing\_link\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_drawing_link.json)

## Native command JSON Schema

Changes a leader or an offset between a sheet's views (mitcad#5816), one undo step (Edit Linked Leader, Edit Offset): a new first or second point, a leader's text (empty takes it away), an offset's axis or distance; the offset's view moves to hold it. Refused in words for an offset whose view cannot move along its axis, one another offset holds there already, or whose first point would move with its view. Result as add\_drawing\_link's. Its reference: model\_reference \{"command": "edit\_drawing\_link"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_drawing_link" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` link ` | ` integer ` | Yes | The leader or offset, by its id | minimum: ` 1 ` |
| ` axis ` | ` string ` | No | An offset's axis on the sheet | enum: ` ["x", "y"] ` |
| ` distance ` | ` number ` | No | An offset's distance from the first point to the second along its axis, signed, in the first point's space: the drafting's unit on a model space view, model millimeters on a design view, paper millimeters on the sheet |  |
| ` first ` | ` object ` | No | A new first point |  |
| ` second ` | ` object ` | No | A new second point |  |
| ` text ` | ` string ` | No | A leader's text at its second end; an empty one takes it away |  |


### Structure: ` first `

- ` at ` — ` array ` of (` number `): A click on the view (sheet millimeters): the pick nearest it on a design view, the drafting's snap point on a model space view; without view, the point of the sheet; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` entity ` — ` string `: On a model space view: a drafted item of the model space by its handle, with point
- ` pick ` — ` object `: On a design view: a pick of its model, as the drawing\_pick query answers it (a center line's point along it too)
- ` point ` — ` array ` of (` number `): On a model space view: the item's point in the model space (the drawing's unit), with entity; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` view ` — ` integer `: The view the point is on; left out, a point of the sheet; minimum: ` 1 `

### Structure: ` second `

- ` at ` — ` array ` of (` number `): A click on the view (sheet millimeters): the pick nearest it on a design view, the drafting's snap point on a model space view; without view, the point of the sheet; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` entity ` — ` string `: On a model space view: a drafted item of the model space by its handle, with point
- ` pick ` — ` object `: On a design view: a pick of its model, as the drawing\_pick query answers it (a center line's point along it too)
- ` point ` — ` array ` of (` number `): On a model space view: the item's point in the model space (the drawing's unit), with entity; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` view ` — ` integer `: The view the point is on; left out, a point of the sheet; minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_drawing_link",
    "distance": 1200,
    "drawing": "D1",
    "link": 1
  },
  {
    "cmd": "edit_drawing_link",
    "drawing": "D1",
    "link": 2,
    "text": "Valve"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a leader or an offset between a sheet's views (mitcad#5816), one undo step (Edit Linked Leader, Edit Offset): a new first or second point, a leader's text (empty takes it away), an offset's axis or distance; the offset's view moves to hold it. Refused in words for an offset whose view cannot move along its axis, one another offset holds there already, or whose first point would move with its view. Result as add_drawing_link's. Its reference: model_reference {\"command\": \"edit_drawing_link\"}.",
  "examples": [
    {
      "cmd": "edit_drawing_link",
      "distance": 1200,
      "drawing": "D1",
      "link": 1
    },
    {
      "cmd": "edit_drawing_link",
      "drawing": "D1",
      "link": 2,
      "text": "Valve"
    }
  ],
  "properties": {
    "axis": {
      "description": "An offset's axis on the sheet",
      "enum": [
        "x",
        "y"
      ],
      "type": "string"
    },
    "cmd": {
      "const": "edit_drawing_link"
    },
    "distance": {
      "description": "An offset's distance from the first point to the second along its axis, signed, in the first point's space: the drafting's unit on a model space view, model millimeters on a design view, paper millimeters on the sheet",
      "type": "number"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "first": {
      "additionalProperties": false,
      "description": "A new first point",
      "properties": {
        "at": {
          "description": "A click on the view (sheet millimeters): the pick nearest it on a design view, the drafting's snap point on a model space view; without view, the point of the sheet",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "entity": {
          "description": "On a model space view: a drafted item of the model space by its handle, with point",
          "type": "string"
        },
        "pick": {
          "description": "On a design view: a pick of its model, as the drawing_pick query answers it (a center line's point along it too)",
          "type": "object"
        },
        "point": {
          "description": "On a model space view: the item's point in the model space (the drawing's unit), with entity",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "view": {
          "description": "The view the point is on; left out, a point of the sheet",
          "minimum": 1,
          "type": "integer"
        }
      },
      "type": "object"
    },
    "link": {
      "description": "The leader or offset, by its id",
      "minimum": 1,
      "type": "integer"
    },
    "second": {
      "additionalProperties": false,
      "description": "A new second point",
      "properties": {
        "at": {
          "description": "A click on the view (sheet millimeters): the pick nearest it on a design view, the drafting's snap point on a model space view; without view, the point of the sheet",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "entity": {
          "description": "On a model space view: a drafted item of the model space by its handle, with point",
          "type": "string"
        },
        "pick": {
          "description": "On a design view: a pick of its model, as the drawing_pick query answers it (a center line's point along it too)",
          "type": "object"
        },
        "point": {
          "description": "On a model space view: the item's point in the model space (the drawing's unit), with entity",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "view": {
          "description": "The view the point is on; left out, a point of the sheet",
          "minimum": 1,
          "type": "integer"
        }
      },
      "type": "object"
    },
    "text": {
      "description": "A leader's text at its second end; an empty one takes it away",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "link"
  ],
  "title": "edit_drawing_link",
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

### `edit_drawing_link`

```json
{"cmd": "edit_drawing_link", "drawing": "D1", "link": 1, "distance": 1200}
{"cmd": "edit_drawing_link", "drawing": "D1", "link": 2, "text": ""}
```

`first`, `second` (picked again), a leader's `text` (an empty one takes
it away), an offset's `axis` and `distance`; at least one. The view
moves to hold the offset as edited. One undo step, `Edit Linked Leader`
or `Edit Offset`. Refused as `add_drawing_link` is, and for an axis or a
distance of a leader, a text of an offset.
