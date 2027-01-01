{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_viewport_layers",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_viewport_layers.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_viewport_layers.json)

2D drafting \> Layers, line types and the Properties palette \> \`drafting\_viewport\_layers\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_viewport_layers.json)

## Native command JSON Schema

Freezes or thaws layers in one model space viewport only (mitcad#4743), in one undo step: its view's frozen\_layers. Result: drawing, view, frozen\_layers. Its reference: model\_reference \{"command": "drafting\_viewport\_layers"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_viewport_layers" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` view ` | ` integer ` | Yes | The model space viewport's view id | minimum: ` 1 ` |
| ` freeze ` | ` array ` of (` string `) | No | Layers to freeze in it, by name or handle |  |
| ` thaw ` | ` array ` of (` string `) | No | Layers to thaw in it, by name or handle |  |


### Structure: ` freeze `

- ` Array item ` — ` string `

### Structure: ` thaw `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_viewport_layers",
    "drawing": "D1",
    "freeze": [
      "Walls"
    ],
    "view": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Freezes or thaws layers in one model space viewport only (mitcad#4743), in one undo step: its view's frozen_layers. Result: drawing, view, frozen_layers. Its reference: model_reference {\"command\": \"drafting_viewport_layers\"}.",
  "examples": [
    {
      "cmd": "drafting_viewport_layers",
      "drawing": "D1",
      "freeze": [
        "Walls"
      ],
      "view": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_viewport_layers"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "freeze": {
      "description": "Layers to freeze in it, by name or handle",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "thaw": {
      "description": "Layers to thaw in it, by name or handle",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "view": {
      "description": "The model space viewport's view id",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "view"
  ],
  "title": "drafting_viewport_layers",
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

#### `drafting_viewport_layers`

```json
{"cmd": "drafting_viewport_layers", "drawing": "D1", "view": 3,
 "freeze": ["Walls"], "thaw": ["Grid"]}
```

- Freezes and thaws layers (by name or handle) in one model space
  viewport only: its view's `frozen_layers`. Answer: `drawing`, `view`,
  `frozen_layers`.


## 2D drafting: the model space on a sheet

A **model space viewport** is a base view of a sheet that shows a window
of the drawing's model space at a scale: its subject is `model_space`
(`window`, `scale`, `frozen_layers`; `drafting_viewport_layers` above
freezes layers in it). A DXF or DWG file's layout viewports are read as
such views; these commands make and change them. The **scale** is the
sheet's ratio, sheet millimetres per model millimetre (`0.1` is 1:10,
`2` is 2:1), as the view keeps it; the view's **frame** on the sheet is
its window times the scale and the drawing's millimetres per unit (1 in
a millimetre drawing, 25.4 in an inch one), about its **place** (the
frame's middle, sheet millimetres). A model point `p` lies on the sheet
at `place + (p - middle) × scale × mm per unit`, `middle` the window's
middle (`drafting_view`'s `viewport` gives the last factor as its
`scale`), in a view turned on the sheet (below) turned about `place`.

## 2D drafting: details of a model space view

`add_drawing_view` with `type` `detail` takes a model space viewport, or a
detail of one, as its `parent`:

- It shows the drawing's model space inside the circle, cut to the circle,
  and follows it. It keeps no window and no frozen layers of its own: both
  come from the viewport it is made from, whose `drafting_viewport_layers`
  hold in it too. `drafting_edit_viewport` and `drafting_viewport_layers`
  refuse the detail itself.
