{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tab",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "tab.view.rename",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/tab.view.rename.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/tab.view.rename.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/tab.view.rename.json)

## Input JSON Schema

\`tab.view.rename\`: give a view a new name.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer \| null ` | No | The view's id (\`tab.view.list\`). Default: the active view. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string \| null ` | No | The new name: 1 to 64 characters after trimming, no control characters. Left out, the window opens the name field of the view for typing. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`tab.view.rename`: give a view a new name.",
  "properties": {
    "id": {
      "default": null,
      "description": "The view's id (`tab.view.list`). Default: the active view.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The new name: 1 to 64 characters after trimming, no control characters. Left out, the window\nopens the name field of the view for typing.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "TabViewRenameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the \`tab.view.\*\` commands return. The engine echoes the request it checked (the keys the call gave); the window then fills in \`id\` (the view it opened, closed or now shows) and, for \`tab.view.list\`, \`views\`. The design is not changed and nothing is added to undo.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | ` integer \| null ` | No | The place asked to move from (\`tab.view.move\`). | minimum: ` 0 `; format: ` "uint64" ` |
| ` id ` | ` integer \| null ` | No | The view acted on: asked for, or (from the window) the one opened, reopened, closed or now shown. | minimum: ` 0 `; format: ` "uint64" ` |
| ` index ` | ` integer \| null ` | No | The place asked for (\`tab.view.activate\`). | minimum: ` 0 `; format: ` "uint64" ` |
| ` kind ` | [` TabViewKind `](#output-json-schema-type-tabviewkind) \| ` null ` | No | The kind asked for. |  |
| ` name ` | ` string \| null ` | No | The name asked for, trimmed (\`tab.view.rename\`). |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` reuse ` | ` boolean \| null ` | No | Whether reuse was asked for (after the default). |  |
| ` subject ` | ` string \| null ` | No | The subject asked for. |  |
| ` to ` | ` integer \| null ` | No | The place asked to move to (\`tab.view.move\`). | minimum: ` 0 `; format: ` "uint64" ` |
| ` views ` | ` array \| null ` | No | The views of the shown design in tab order (\`tab.view.list\`, from the window). |  |


### Structure: ` kind `

- ` anyOf 1 ` — [` TabViewKind `](#output-json-schema-type-tabviewkind)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` views `

- ` Array item ` — [` TabViewInfo `](#output-json-schema-type-tabviewinfo)

### Referenced types

#### Output JSON Schema type TabViewInfo

` object `

One view in a \`tab.view.list\` reply.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` boolean ` | Yes | Whether it is the view shown. |  |
| ` id ` | ` integer ` | Yes | Unique within the design while it is open. | minimum: ` 0 `; format: ` "uint64" ` |
| ` kind ` | [` TabViewKind `](#output-json-schema-type-tabviewkind) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` subject ` | ` string \| null ` | No | The sketch or sheet it shows, when it shows one. |  |


#### Output JSON Schema type TabViewKind

` string `

What a view shows of its design. enum: ` ["model", "sketch", "sheet", "render", "animation"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "TabViewInfo": {
      "description": "One view in a `tab.view.list` reply.",
      "properties": {
        "active": {
          "description": "Whether it is the view shown.",
          "type": "boolean"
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
          "description": "The sketch or sheet it shows, when it shows one.",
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
        "sketch",
        "sheet",
        "render",
        "animation"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the `tab.view.*` commands return. The engine echoes the request it checked (the keys\nthe call gave); the window then fills in `id` (the view it opened, closed or now shows) and,\nfor `tab.view.list`, `views`. The design is not changed and nothing is added to undo.",
  "properties": {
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
    "reuse": {
      "description": "Whether reuse was asked for (after the default).",
      "type": [
        "boolean",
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
name?: 1 to 64 characters after trimming, no control characters (left out, the window opens the view's name field for typing); id?: the view (default: the active one) → id, name
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rename",
  "id": "tab.view.rename",
  "label": "Rename View",
  "panel": "",
  "params": "name?: 1 to 64 characters after trimming, no control characters (left out, the window opens the view's name field for typing); id?: the view (default: the active one) → id, name",
  "shortcut": "F2",
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/tab.view.rename.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/tab.view.rename.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/tab.view.rename.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/tab.view.rename.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/tab.view.rename.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/tab.view.rename.md) | unchanged | output: modified |
| [0.50.0](../../0.50.0/commands/tab.view.rename.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/tab.view.rename.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/tab.view.rename.md) | unchanged | output: modified |
| 0.45.0 (current) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/tab.view.rename.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
