{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tab",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "tab.view.layout",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/tab.view.layout.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/tab.view.layout.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/tab.view.layout.json)

## Input JSON Schema

\`tab.view.layout\`: show Model, Sheet and Render views of the design together.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` layout ` | [` TabViewLayout `](#input-json-schema-type-tabviewlayout) | Yes | How to lay them out. \`single\` shows one view at a time again. |  |
| ` window ` | ` integer \| null ` | No | The target window. Defaults to the last focused window. | default: ` null `; minimum: ` 0 `; format: ` "uint32" ` |


### Referenced types

#### Input JSON Schema type TabViewLayout

` string ` \| ` "single" ` \| ` "large_and_two" ` \| ` "grid" `

How the window lays its Model views out side by side.

- ` oneOf 1 ` — ` string `: enum: ` ["side_by_side", "stacked"] `
- ` oneOf 2 ` — ` "single" `: One view at a time.
- ` oneOf 3 ` — ` "large_and_two" `: One large view and two small ones.
- ` oneOf 4 ` — ` "grid" `: Two by two.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "TabViewLayout": {
      "description": "How the window lays its Model views out side by side.",
      "oneOf": [
        {
          "enum": [
            "side_by_side",
            "stacked"
          ],
          "type": "string"
        },
        {
          "const": "single",
          "description": "One view at a time.",
          "type": "string"
        },
        {
          "const": "large_and_two",
          "description": "One large view and two small ones.",
          "type": "string"
        },
        {
          "const": "grid",
          "description": "Two by two.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`tab.view.layout`: show Model, Sheet and Render views of the design together.",
  "properties": {
    "layout": {
      "$ref": "#/$defs/TabViewLayout",
      "description": "How to lay them out. `single` shows one view at a time again."
    },
    "window": {
      "default": null,
      "description": "The target window. Defaults to the last focused window.",
      "format": "uint32",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "layout"
  ],
  "title": "TabViewLayoutParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the \`tab.view.\*\` commands return. The engine echoes the request it checked (the keys the call gave); the window then fills in \`id\` (the view it opened, closed or now shows) and, for \`tab.view.list\`, \`views\`. The design is not changed and nothing is added to undo.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` collapsed ` | ` boolean \| null ` | No | Whether the shown design's views are folded into its tab: asked for (\`tab.view.collapse\`), then (from the window) as they are after the call; \`tab.view.list\` says it too. |  |
| ` edge ` | [` TabViewEdge `](#output-json-schema-type-tabviewedge) \| ` null ` | No | The side asked for (\`tab.view.beside\`). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` from ` | ` integer \| null ` | No | The place asked to move from (\`tab.view.move\`). | minimum: ` 0 `; format: ` "uint64" ` |
| ` id ` | ` integer \| null ` | No | The view acted on: asked for, or (from the window) the one opened, reopened, closed or now shown. | minimum: ` 0 `; format: ` "uint64" ` |
| ` index ` | ` integer \| null ` | No | The place asked for (\`tab.view.activate\`). | minimum: ` 0 `; format: ` "uint64" ` |
| ` kind ` | [` TabViewKind `](#output-json-schema-type-tabviewkind) \| ` null ` | No | The kind asked for. |  |
| ` layout ` | [` TabViewLayout `](#output-json-schema-type-tabviewlayout) \| ` null ` | No | The layout asked for (\`tab.view.layout\`). |  |
| ` name ` | ` string \| null ` | No | The name asked for, trimmed (\`tab.view.rename\`). |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` placement ` | [` TabViewPlacement `](#output-json-schema-type-tabviewplacement) \| ` null ` | No | An explicit cell and position asked for by \`tab.view.beside\`. |  |
| ` reuse ` | ` boolean \| null ` | No | Whether reuse was asked for (after the default). |  |
| ` shown ` | ` integer \| null ` | No | How many views the window shows together after the call (from the window). | minimum: ` 0 `; format: ` "uint64" ` |
| ` subject ` | ` string \| null ` | No | The subject asked for. |  |
| ` to ` | ` integer \| null ` | No | The place asked to move to (\`tab.view.move\`). | minimum: ` 0 `; format: ` "uint64" ` |
| ` views ` | ` array \| null ` | No | The views of the shown design in tab order (\`tab.view.list\`, from the window). |  |
| ` window ` | ` integer \| null ` | No | The window asked for. | minimum: ` 0 `; format: ` "uint32" ` |


### Structure: ` edge `

- ` anyOf 1 ` — [` TabViewEdge `](#output-json-schema-type-tabviewedge)
- ` anyOf 2 ` — ` null `

### Structure: ` kind `

- ` anyOf 1 ` — [` TabViewKind `](#output-json-schema-type-tabviewkind)
- ` anyOf 2 ` — ` null `

### Structure: ` layout `

- ` anyOf 1 ` — [` TabViewLayout `](#output-json-schema-type-tabviewlayout)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` placement `

- ` anyOf 1 ` — [` TabViewPlacement `](#output-json-schema-type-tabviewplacement)
- ` anyOf 2 ` — ` null `

### Structure: ` views `

- ` Array item ` — [` TabViewInfo `](#output-json-schema-type-tabviewinfo)

### Referenced types

#### Output JSON Schema type TabViewEdge

` string `

Which side of the active view another view is shown on. enum: ` ["left", "right", "top", "bottom"] `


#### Output JSON Schema type TabViewInfo

` object `

One view in a \`tab.view.list\` reply.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` boolean ` | Yes | Whether it is the view shown. |  |
| ` id ` | ` integer ` | Yes | Unique within the design while it is open. | minimum: ` 0 `; format: ` "uint64" ` |
| ` kind ` | [` TabViewKind `](#output-json-schema-type-tabviewkind) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` subject ` | ` string \| null ` | No | The sheet it shows, when it shows one. |  |


#### Output JSON Schema type TabViewKind

` string `

What a view shows of its design. enum: ` ["model", "sheet", "render", "animation"] `


#### Output JSON Schema type TabViewLayout

` string ` \| ` "single" ` \| ` "large_and_two" ` \| ` "grid" `

How the window lays its Model views out side by side.

- ` oneOf 1 ` — ` string `: enum: ` ["side_by_side", "stacked"] `
- ` oneOf 2 ` — ` "single" `: One view at a time.
- ` oneOf 3 ` — ` "large_and_two" `: One large view and two small ones.
- ` oneOf 4 ` — ` "grid" `: Two by two.

#### Output JSON Schema type TabViewPlacement

` object ` \| ` object ` \| ` object `

The destination of a view within the window showing the design.

- ` oneOf 1 ` — ` object `: An empty cell, numbered from zero in reading order.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` index ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` kind ` — ` "empty" ` (required in this object)
- ` oneOf 2 ` — ` object `: Replace the view in this cell or swap positions if both views are shown.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "replace" ` (required in this object)
    - ` target ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
- ` oneOf 3 ` — ` object `: Split this cell and place the view on the given edge.
    - ` edge ` — [` TabViewEdge `](#output-json-schema-type-tabviewedge) (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "split" ` (required in this object)
    - ` target ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `

### Exact Output JSON Schema

```json
{
  "$defs": {
    "TabViewEdge": {
      "description": "Which side of the active view another view is shown on.",
      "enum": [
        "left",
        "right",
        "top",
        "bottom"
      ],
      "type": "string"
    },
    "TabViewInfo": {
      "description": "One view in a `tab.view.list` reply.",
      "properties": {
        "active": {
          "description": "Whether it is the view shown.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Unique within the design while it is open.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "kind": {
          "$ref": "#/$defs/TabViewKind"
        },
        "name": {
          "type": "string"
        },
        "subject": {
          "description": "The sheet it shows, when it shows one.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "kind",
        "name",
        "active"
      ],
      "type": "object"
    },
    "TabViewKind": {
      "description": "What a view shows of its design.",
      "enum": [
        "model",
        "sheet",
        "render",
        "animation"
      ],
      "type": "string"
    },
    "TabViewLayout": {
      "description": "How the window lays its Model views out side by side.",
      "oneOf": [
        {
          "enum": [
            "side_by_side",
            "stacked"
          ],
          "type": "string"
        },
        {
          "const": "single",
          "description": "One view at a time.",
          "type": "string"
        },
        {
          "const": "large_and_two",
          "description": "One large view and two small ones.",
          "type": "string"
        },
        {
          "const": "grid",
          "description": "Two by two.",
          "type": "string"
        }
      ]
    },
    "TabViewPlacement": {
      "description": "The destination of a view within the window showing the design.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "An empty cell, numbered from zero in reading order.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "index": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "kind": {
              "const": "empty",
              "type": "string"
            }
          },
          "required": [
            "kind",
            "index"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Replace the view in this cell or swap positions if both views are shown.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "replace",
              "type": "string"
            },
            "target": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "kind",
            "target"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Split this cell and place the view on the given edge.",
          "properties": {
            "edge": {
              "$ref": "#/$defs/TabViewEdge"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "split",
              "type": "string"
            },
            "target": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "kind",
            "target",
            "edge"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the `tab.view.*` commands return. The engine echoes the request it checked (the keys\nthe call gave); the window then fills in `id` (the view it opened, closed or now shows) and,\nfor `tab.view.list`, `views`. The design is not changed and nothing is added to undo.",
  "properties": {
    "collapsed": {
      "description": "Whether the shown design's views are folded into its tab: asked for (`tab.view.collapse`),\nthen (from the window) as they are after the call; `tab.view.list` says it too.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "edge": {
      "anyOf": [
        {
          "$ref": "#/$defs/TabViewEdge"
        },
        {
          "type": "null"
        }
      ],
      "description": "The side asked for (`tab.view.beside`)."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "from": {
      "description": "The place asked to move from (`tab.view.move`).",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "id": {
      "description": "The view acted on: asked for, or (from the window) the one opened, reopened, closed or\nnow shown.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "index": {
      "description": "The place asked for (`tab.view.activate`).",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "kind": {
      "anyOf": [
        {
          "$ref": "#/$defs/TabViewKind"
        },
        {
          "type": "null"
        }
      ],
      "description": "The kind asked for."
    },
    "layout": {
      "anyOf": [
        {
          "$ref": "#/$defs/TabViewLayout"
        },
        {
          "type": "null"
        }
      ],
      "description": "The layout asked for (`tab.view.layout`)."
    },
    "name": {
      "description": "The name asked for, trimmed (`tab.view.rename`).",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "placement": {
      "anyOf": [
        {
          "$ref": "#/$defs/TabViewPlacement"
        },
        {
          "type": "null"
        }
      ],
      "description": "An explicit cell and position asked for by `tab.view.beside`."
    },
    "reuse": {
      "description": "Whether reuse was asked for (after the default).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "shown": {
      "description": "How many views the window shows together after the call (from the window).",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "subject": {
      "description": "The subject asked for.",
      "type": [
        "string",
        "null"
      ]
    },
    "to": {
      "description": "The place asked to move to (`tab.view.move`).",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "views": {
      "description": "The views of the shown design in tab order (`tab.view.list`, from the window).",
      "items": {
        "$ref": "#/$defs/TabViewInfo"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "window": {
      "description": "The window asked for.",
      "format": "uint32",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "TabViewReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
layout: single|side_by_side|stacked|large_and_two|grid; window?: id (default: last focused) → layout, shown: how many views the window shows together; fills the layout with the window's Model, Sheet and Render views in tab order (the active one among them); single shows one view at a time again; never edits the design
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "tab.view.layout",
  "label": "Show Views Together",
  "panel": "",
  "params": "layout: single|side_by_side|stacked|large_and_two|grid; window?: id (default: last focused) → layout, shown: how many views the window shows together; fills the layout with the window's Model, Sheet and Render views in tab order (the active one among them); single shows one view at a time again; never edits the design",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/tab.view.layout.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/tab.view.layout.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/tab.view.layout.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/tab.view.layout.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/tab.view.layout.md) | unchanged | output: modified |
| [0.50.0](../../0.50.0/commands/tab.view.layout.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/tab.view.layout.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/tab.view.layout.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
