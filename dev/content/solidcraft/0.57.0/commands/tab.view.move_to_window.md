{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tab",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "tab.view.move_to_window",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/tab.view.move_to_window.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/tab.view.move_to_window.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/tab.view.move_to_window.json)

## Input JSON Schema

Move a view to another window of its design.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` view ` | ` integer ` | Yes | The open view's id, as reported by \`tab.view.list\`. | minimum: ` 0 `; format: ` "uint64" ` |
| ` display ` | [` TabWindowDisplay `](#input-json-schema-type-tabwindowdisplay) \| ` null ` | No |  |  |
| ` h ` | ` number \| null ` | No | Height in logical points. | format: ` "float" ` |
| ` index ` | ` integer \| null ` | No | Zero-based insertion position in an existing strip, after removing the view if it was there. | minimum: ` 0 `; format: ` "uint" ` |
| ` level ` | [` TabNewWindowLevel `](#input-json-schema-type-tabnewwindowlevel) \| ` null ` | No | The chrome level of a new window. Defaults to Views only. |  |
| ` placement ` | [` TabViewPlacement `](#input-json-schema-type-tabviewplacement) \| ` null ` | No | A tile placement in an existing destination window. |  |
| ` w ` | ` number \| null ` | No | Width in logical points. | format: ` "float" ` |
| ` window ` | [` TabWindowTarget `](#input-json-schema-type-tabwindowtarget) | No | Open a new window by default, or move to an existing window (main is 0). | default: ` "new" ` |
| ` x ` | ` number \| null ` | No | Horizontal position in logical points relative to the selected display. | format: ` "float" ` |
| ` y ` | ` number \| null ` | No | Vertical position in logical points relative to the selected display. | format: ` "float" ` |


### Structure: ` display `

- ` anyOf 1 ` — [` TabWindowDisplay `](#input-json-schema-type-tabwindowdisplay)
- ` anyOf 2 ` — ` null `

### Structure: ` level `

- ` anyOf 1 ` — [` TabNewWindowLevel `](#input-json-schema-type-tabnewwindowlevel)
- ` anyOf 2 ` — ` null `

### Structure: ` placement `

- ` anyOf 1 ` — [` TabViewPlacement `](#input-json-schema-type-tabviewplacement)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type TabNewWindowLevel

` string `

The supported level of a new pop-out. enum: ` ["views_only"] `


#### Input JSON Schema type TabViewEdge

` string `

Which side of the active view another view is shown on. enum: ` ["left", "right", "top", "bottom"] `


#### Input JSON Schema type TabViewPlacement

` object ` \| ` object ` \| ` object `

The destination of a view within the window showing the design.

- ` oneOf 1 ` — ` object `: An empty cell, numbered from zero in reading order.
    - ` index ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` kind ` — ` "empty" ` (required in this object)
- ` oneOf 2 ` — ` object `: Replace the view in this cell or swap positions if both views are shown.
    - ` kind ` — ` "replace" ` (required in this object)
    - ` target ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
- ` oneOf 3 ` — ` object `: Split this cell and place the view on the given edge.
    - ` edge ` — [` TabViewEdge `](#input-json-schema-type-tabviewedge) (required in this object)
    - ` kind ` — ` "split" ` (required in this object)
    - ` target ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `

#### Input JSON Schema type TabWindowDisplay

` string ` \| ` integer `

A display by name or zero-based index.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; format: ` "uint32" `

#### Input JSON Schema type TabWindowTarget

` string ` \| ` integer `

The destination can be a new pop-out or the id of an open window.

- ` anyOf 1 ` — ` string `: enum: ` ["new"] `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; format: ` "uint32" `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "TabNewWindowLevel": {
      "description": "The supported level of a new pop-out.",
      "enum": [
        "views_only"
      ],
      "type": "string"
    },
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
    "TabViewPlacement": {
      "description": "The destination of a view within the window showing the design.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "An empty cell, numbered from zero in reading order.",
          "properties": {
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
    },
    "TabWindowDisplay": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "A display by name or zero-based index."
    },
    "TabWindowTarget": {
      "anyOf": [
        {
          "enum": [
            "new"
          ],
          "type": "string"
        },
        {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "The destination can be a new pop-out or the id of an open window."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move a view to another window of its design.",
  "properties": {
    "display": {
      "anyOf": [
        {
          "$ref": "#/$defs/TabWindowDisplay"
        },
        {
          "type": "null"
        }
      ]
    },
    "h": {
      "description": "Height in logical points.",
      "format": "float",
      "type": [
        "number",
        "null"
      ]
    },
    "index": {
      "description": "Zero-based insertion position in an existing strip, after removing the view if it was there.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "level": {
      "anyOf": [
        {
          "$ref": "#/$defs/TabNewWindowLevel"
        },
        {
          "type": "null"
        }
      ],
      "description": "The chrome level of a new window. Defaults to Views only."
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
      "description": "A tile placement in an existing destination window."
    },
    "view": {
      "description": "The open view's id, as reported by `tab.view.list`.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "w": {
      "description": "Width in logical points.",
      "format": "float",
      "type": [
        "number",
        "null"
      ]
    },
    "window": {
      "$ref": "#/$defs/TabWindowTarget",
      "default": "new",
      "description": "Open a new window by default, or move to an existing window (main is 0)."
    },
    "x": {
      "description": "Horizontal position in logical points relative to the selected display.",
      "format": "float",
      "type": [
        "number",
        "null"
      ]
    },
    "y": {
      "description": "Vertical position in logical points relative to the selected display.",
      "format": "float",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "view"
  ],
  "title": "TabViewMoveToWindowParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The checked request from the engine or the completed move from its host.

- ` anyOf 1 ` — [` TabWindowMoveResult `](#output-json-schema-type-tabwindowmoveresult)
- ` anyOf 2 ` — [` TabViewMoveToWindowParams `](#output-json-schema-type-tabviewmovetowindowparams)

### Referenced types

#### Output JSON Schema type TabNewWindowLevel

` string `

The supported level of a new pop-out. enum: ` ["views_only"] `


#### Output JSON Schema type TabViewEdge

` string `

Which side of the active view another view is shown on. enum: ` ["left", "right", "top", "bottom"] `


#### Output JSON Schema type TabViewMoveToWindowParams

` object `

Move a view to another window of its design.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` view ` | ` integer ` | Yes | The open view's id, as reported by \`tab.view.list\`. | minimum: ` 0 `; format: ` "uint64" ` |
| ` window ` | [` TabWindowTarget `](#output-json-schema-type-tabwindowtarget) | Yes | Open a new window by default, or move to an existing window (main is 0). | default: ` "new" ` |
| ` display ` | [` TabWindowDisplay `](#output-json-schema-type-tabwindowdisplay) \| ` null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` h ` | ` number \| null ` | No | Height in logical points. | format: ` "float" ` |
| ` index ` | ` integer \| null ` | No | Zero-based insertion position in an existing strip, after removing the view if it was there. | minimum: ` 0 `; format: ` "uint" ` |
| ` level ` | [` TabNewWindowLevel `](#output-json-schema-type-tabnewwindowlevel) \| ` null ` | No | The chrome level of a new window. Defaults to Views only. |  |
| ` placement ` | [` TabViewPlacement `](#output-json-schema-type-tabviewplacement) \| ` null ` | No | A tile placement in an existing destination window. |  |
| ` w ` | ` number \| null ` | No | Width in logical points. | format: ` "float" ` |
| ` x ` | ` number \| null ` | No | Horizontal position in logical points relative to the selected display. | format: ` "float" ` |
| ` y ` | ` number \| null ` | No | Vertical position in logical points relative to the selected display. | format: ` "float" ` |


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

#### Output JSON Schema type TabWindowDisplay

` string ` \| ` integer `

A display by name or zero-based index.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; format: ` "uint32" `

#### Output JSON Schema type TabWindowGeometry

` object `

The geometry of a native window in logical points.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fullscreen ` | ` boolean ` | Yes |  |  |
| ` h ` | ` number ` | Yes |  | format: ` "float" ` |
| ` maximised ` | ` boolean ` | Yes |  |  |
| ` w ` | ` number ` | Yes |  | format: ` "float" ` |
| ` x ` | ` number ` | Yes |  | format: ` "float" ` |
| ` y ` | ` number ` | Yes |  | format: ` "float" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TabWindowMoveResult

` object `

The result of moving a view in a host with design tabs.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` closed_source ` | ` boolean ` | Yes |  |  |
| ` created ` | ` boolean ` | Yes |  |  |
| ` from ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` placement ` | [` TabWindowGeometry `](#output-json-schema-type-tabwindowgeometry) \| ` null ` | Yes |  |  |
| ` view ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` window ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TabWindowTarget

` string ` \| ` integer `

The destination can be a new pop-out or the id of an open window.

- ` anyOf 1 ` — ` string `: enum: ` ["new"] `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; format: ` "uint32" `

### Exact Output JSON Schema

```json
{
  "$defs": {
    "TabNewWindowLevel": {
      "description": "The supported level of a new pop-out.",
      "enum": [
        "views_only"
      ],
      "type": "string"
    },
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
    "TabViewMoveToWindowParams": {
      "additionalProperties": false,
      "description": "Move a view to another window of its design.",
      "properties": {
        "display": {
          "anyOf": [
            {
              "$ref": "#/$defs/TabWindowDisplay"
            },
            {
              "type": "null"
            }
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "h": {
          "description": "Height in logical points.",
          "format": "float",
          "type": [
            "number",
            "null"
          ]
        },
        "index": {
          "description": "Zero-based insertion position in an existing strip, after removing the view if it was there.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "level": {
          "anyOf": [
            {
              "$ref": "#/$defs/TabNewWindowLevel"
            },
            {
              "type": "null"
            }
          ],
          "description": "The chrome level of a new window. Defaults to Views only."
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
          "description": "A tile placement in an existing destination window."
        },
        "view": {
          "description": "The open view's id, as reported by `tab.view.list`.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "w": {
          "description": "Width in logical points.",
          "format": "float",
          "type": [
            "number",
            "null"
          ]
        },
        "window": {
          "$ref": "#/$defs/TabWindowTarget",
          "default": "new",
          "description": "Open a new window by default, or move to an existing window (main is 0)."
        },
        "x": {
          "description": "Horizontal position in logical points relative to the selected display.",
          "format": "float",
          "type": [
            "number",
            "null"
          ]
        },
        "y": {
          "description": "Vertical position in logical points relative to the selected display.",
          "format": "float",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "view",
        "window"
      ],
      "type": "object"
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
    },
    "TabWindowDisplay": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "A display by name or zero-based index."
    },
    "TabWindowGeometry": {
      "description": "The geometry of a native window in logical points.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fullscreen": {
          "type": "boolean"
        },
        "h": {
          "format": "float",
          "type": "number"
        },
        "maximised": {
          "type": "boolean"
        },
        "w": {
          "format": "float",
          "type": "number"
        },
        "x": {
          "format": "float",
          "type": "number"
        },
        "y": {
          "format": "float",
          "type": "number"
        }
      },
      "required": [
        "x",
        "y",
        "w",
        "h",
        "maximised",
        "fullscreen"
      ],
      "type": "object"
    },
    "TabWindowMoveResult": {
      "description": "The result of moving a view in a host with design tabs.",
      "properties": {
        "closed_source": {
          "type": "boolean"
        },
        "created": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "placement": {
          "anyOf": [
            {
              "$ref": "#/$defs/TabWindowGeometry"
            },
            {
              "type": "null"
            }
          ]
        },
        "view": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "window": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "view",
        "window",
        "created",
        "from",
        "closed_source",
        "placement"
      ],
      "type": "object"
    },
    "TabWindowTarget": {
      "anyOf": [
        {
          "enum": [
            "new"
          ],
          "type": "string"
        },
        {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "The destination can be a new pop-out or the id of an open window."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/TabWindowMoveResult"
    },
    {
      "$ref": "#/$defs/TabViewMoveToWindowParams"
    }
  ],
  "description": "The checked request from the engine or the completed move from its host.",
  "title": "TabWindowMoveReply"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: an open view id; window?: id or new (default); existing only: index?: insertion position (0 first); new only: display?: name or index, x?, y?, w?, h?: logical points, level?: views_only → view, window, created, from, closed_source, placement
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "panel_popout",
  "id": "tab.view.move_to_window",
  "label": "Move View to Window",
  "panel": "",
  "params": "view: an open view id; window?: id or new (default); existing only: index?: insertion position (0 first); new only: display?: name or index, x?, y?, w?, h?: logical points, level?: views_only → view, window, created, from, closed_source, placement",
  "shortcut": "Ctrl+Alt+W",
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
| [0.61.0](../../0.61.0/commands/tab.view.move_to_window.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/tab.view.move_to_window.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/tab.view.move_to_window.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/tab.view.move_to_window.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/tab.view.move_to_window.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/tab.view.move_to_window.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/tab.view.move_to_window.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/tab.view.move_to_window.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
