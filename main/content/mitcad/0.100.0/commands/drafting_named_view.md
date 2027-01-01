{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_named_view",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_named_view.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_named_view.json)

2D drafting \> Drafting named views \> \`drafting\_named\_view\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_named_view.json)

## Native command JSON Schema

Saves, edits or deletes a named view of a drawing's 2D drafting (mitcad#5226), one undo step: a window of the model space (or with sheet of that sheet's paper space, millimeters) saved under a name by its center and height (width the height when left out) or by two window corners, the view of that name saved again; rename, category, description and layer\_state change a view; delete removes it. Restoring a view is the user's (View on the command line, the drawing panel): read the windows with drafting\_named\_views. Result: drawing, name, handle, space, sheet, center, height, width, window, twist, ucs, category, description, layer\_state; deleted for a deleted view. Its reference: model\_reference \{"command": "drafting\_named\_view"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_named_view" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` name ` | ` string ` | Yes | The view's name (any case finds it) |  |
| ` category ` | ` string ` | No | The view's category |  |
| ` center ` | ` array ` of (` number `) | No | The window's middle, with height: saves the view | minItems: ` 2 `; maxItems: ` 2 ` |
| ` delete ` | ` boolean ` | No | Deletes the view |  |
| ` description ` | ` string ` | No | The view's description |  |
| ` height ` | ` number ` | No | The window's height | exclusiveMinimum: ` 0 ` |
| ` layer_state ` | ` string ` | No | The layer state restored with it, by name |  |
| ` rename ` | ` string ` | No | A new name for the view |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): the view saved is of its paper space; left out, of the model space | minimum: ` 0 ` |
| ` twist ` | ` number ` | No | How far the view is turned, radians counter-clockwise, saved with the window |  |
| ` width ` | ` number ` | No | The window's width; the height when left out | exclusiveMinimum: ` 0 ` |
| ` window ` | ` array ` of (` array ` of (` number `)) | No | Two opposite corners of the window: saves the view | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` center `

- ` Array item ` — ` number `

### Structure: ` window `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_named_view",
    "drawing": "D1",
    "name": "Detail A",
    "window": [
      [
        0,
        0
      ],
      [
        200,
        120
      ]
    ]
  },
  {
    "center": [
      380,
      30
    ],
    "cmd": "drafting_named_view",
    "drawing": "D1",
    "height": 60,
    "name": "Title block",
    "sheet": 0,
    "width": 80
  },
  {
    "category": "Details",
    "cmd": "drafting_named_view",
    "drawing": "D1",
    "name": "Detail A",
    "rename": "Detail B"
  },
  {
    "cmd": "drafting_named_view",
    "delete": true,
    "drawing": "D1",
    "name": "Detail B"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Saves, edits or deletes a named view of a drawing's 2D drafting (mitcad#5226), one undo step: a window of the model space (or with sheet of that sheet's paper space, millimeters) saved under a name by its center and height (width the height when left out) or by two window corners, the view of that name saved again; rename, category, description and layer_state change a view; delete removes it. Restoring a view is the user's (View on the command line, the drawing panel): read the windows with drafting_named_views. Result: drawing, name, handle, space, sheet, center, height, width, window, twist, ucs, category, description, layer_state; deleted for a deleted view. Its reference: model_reference {\"command\": \"drafting_named_view\"}.",
  "examples": [
    {
      "cmd": "drafting_named_view",
      "drawing": "D1",
      "name": "Detail A",
      "window": [
        [
          0,
          0
        ],
        [
          200,
          120
        ]
      ]
    },
    {
      "center": [
        380,
        30
      ],
      "cmd": "drafting_named_view",
      "drawing": "D1",
      "height": 60,
      "name": "Title block",
      "sheet": 0,
      "width": 80
    },
    {
      "category": "Details",
      "cmd": "drafting_named_view",
      "drawing": "D1",
      "name": "Detail A",
      "rename": "Detail B"
    },
    {
      "cmd": "drafting_named_view",
      "delete": true,
      "drawing": "D1",
      "name": "Detail B"
    }
  ],
  "properties": {
    "category": {
      "description": "The view's category",
      "type": "string"
    },
    "center": {
      "description": "The window's middle, with height: saves the view",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "drafting_named_view"
    },
    "delete": {
      "description": "Deletes the view",
      "type": "boolean"
    },
    "description": {
      "description": "The view's description",
      "type": "string"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "height": {
      "description": "The window's height",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "layer_state": {
      "description": "The layer state restored with it, by name",
      "type": "string"
    },
    "name": {
      "description": "The view's name (any case finds it)",
      "type": "string"
    },
    "rename": {
      "description": "A new name for the view",
      "type": "string"
    },
    "sheet": {
      "description": "A sheet (from 0): the view saved is of its paper space; left out, of the model space",
      "minimum": 0,
      "type": "integer"
    },
    "twist": {
      "description": "How far the view is turned, radians counter-clockwise, saved with the window",
      "type": "number"
    },
    "width": {
      "description": "The window's width; the height when left out",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "window": {
      "description": "Two opposite corners of the window: saves the view",
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "name"
  ],
  "title": "drafting_named_view",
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

#### `drafting_named_view`

- `drafting_named_view` `{drawing, name, sheet?, center?, height?,
  width?, window?, twist?, category?, description?, layer_state?,
  rename?, delete?}`, one undo step: with `center` and `height` (`width`
  the height when left out) or `window` (two opposite corners) it saves
  that window under the name, of the model space, or with `sheet` (from
  0) of that sheet's paper space; a view of that name (any case) is
  saved again, keeping its handle, its details, its UCS and the groups it
  was read with (its twist too unless `twist` is given). Without a
  window it changes the view of that name: `rename`, `category`,
  `description`, `layer_state`; `delete` removes it. Answers the view as
  the query does (`deleted` with its name for a deletion). Refused in
  words: a name DXF's tables do not take (empty, over 255 letters, one of
  `< > / \ " : ; ? * | , =` or backquote), a name another view has, the
  name of a 3D view the file keeps, both a window and a middle, a window
  of no size, a detail over 255 letters or of more than one line, a view
  that is not there.
