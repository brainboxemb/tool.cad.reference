{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "plugin.run",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/plugin.run.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/plugin.run.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/plugin.run.json)

Run Plugin

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` approval ` | ` string ` | Yes | Exact approval hash returned by plugin.inspect, after permission review. |  |
| ` entry ` | ` string ` | Yes |  |  |
| ` path ` | ` string ` | Yes |  |  |
| ` named ` | ` boolean ` | No | Called by name (\`\<plugin\>.\<entry\>\`, as a tool): a missing grant or a read entry's refusal comes back naming the plugin, the grant and how to approve it, or the refused import. | default: ` false ` |
| ` params ` | ` not specified ` | No |  | default: ` {} ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "approval": {
      "description": "Exact approval hash returned by plugin.inspect, after permission review.",
      "type": "string"
    },
    "entry": {
      "type": "string"
    },
    "named": {
      "default": false,
      "description": "Called by name (`<plugin>.<entry>`, as a tool): a missing grant or a read entry's refusal\ncomes back naming the plugin, the grant and how to approve it, or the refused import.",
      "type": "boolean"
    },
    "params": {
      "default": {}
    },
    "path": {
      "type": "string"
    }
  },
  "required": [
    "path",
    "approval",
    "entry"
  ],
  "title": "RunParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` result ` | ` any ` | Yes |  |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` sketch_exits ` | ` array ` of (` integer \| null `) | No | Sketches closed by accepted guest commands, for the caller's authoring-state cleanup. |  |
| ` view ` | [` PluginView `](#output-json-schema-type-pluginview) \| ` null ` | No | The last view command the plugin called. The window moves the camera from this after the run is accepted. Omitted when the plugin called none. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sketch_exits `

- ` Array item ` — ` integer \| null `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` view `

- ` anyOf 1 ` — [` PluginView `](#output-json-schema-type-pluginview)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type PluginView

` object ` \| ` object ` \| ` object ` \| ` object `

A view command a plugin called, for the window to apply after the run lands. The last one in call order is the only one kept.

- ` oneOf 1 ` — ` object `: \`view.fit\`: frame the model, keeping the view direction.
    - ` kind ` — ` "fit" ` (required in this object)
- ` oneOf 2 ` — ` object `: \`view.home\`: frame the model from the home direction.
    - ` kind ` — ` "home" ` (required in this object)
- ` oneOf 3 ` — ` object `: A command stored this camera on its session (\`view.apply\` and the others that do). \`null\` when the command cleared it.
    - ` camera ` — ` any ` (required in this object)
    - ` kind ` — ` "camera" ` (required in this object)
- ` oneOf 4 ` — ` object `: \`view.navigate\`: the window applies this reply the way the navigator does. The command does not store a camera on the session.
    - ` kind ` — ` "navigate" ` (required in this object)
    - ` reply ` — ` any ` (required in this object)

### Exact Output JSON Schema

```json
{
  "$defs": {
    "PluginView": {
      "description": "A view command a plugin called, for the window to apply after the run lands.\nThe last one in call order is the only one kept.",
      "oneOf": [
        {
          "description": "`view.fit`: frame the model, keeping the view direction.",
          "properties": {
            "kind": {
              "const": "fit",
              "type": "string"
            }
          },
          "required": [
            "kind"
          ],
          "type": "object"
        },
        {
          "description": "`view.home`: frame the model from the home direction.",
          "properties": {
            "kind": {
              "const": "home",
              "type": "string"
            }
          },
          "required": [
            "kind"
          ],
          "type": "object"
        },
        {
          "description": "A command stored this camera on its session (`view.apply` and the others that do).\n`null` when the command cleared it.",
          "properties": {
            "camera": true,
            "kind": {
              "const": "camera",
              "type": "string"
            }
          },
          "required": [
            "kind",
            "camera"
          ],
          "type": "object"
        },
        {
          "description": "`view.navigate`: the window applies this reply the way the navigator does.\nThe command does not store a camera on the session.",
          "properties": {
            "kind": {
              "const": "navigate",
              "type": "string"
            },
            "reply": true
          },
          "required": [
            "kind",
            "reply"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "result": true,
    "sketch_exits": {
      "description": "Sketches closed by accepted guest commands, for the caller's authoring-state cleanup.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "type": "array"
    },
    "view": {
      "anyOf": [
        {
          "$ref": "#/$defs/PluginView"
        },
        {
          "type": "null"
        }
      ],
      "description": "The last view command the plugin called. The window moves the camera from this after\nthe run is accepted. Omitted when the plugin called none."
    }
  },
  "required": [
    "result"
  ],
  "title": "RunResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path, approval: exact hash from plugin.inspect after reviewing permissions, entry, params?: JSON, named?: bool (refusals name the missing grant and how to approve it); explicit native Wasm component execution, one undo step; errors discard all edits
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "play",
  "id": "plugin.run",
  "label": "Run Plugin",
  "panel": "",
  "params": "path, approval: exact hash from plugin.inspect after reviewing permissions, entry, params?: JSON, named?: bool (refusals name the missing grant and how to approve it); explicit native Wasm component execution, one undo step; errors discard all edits",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/plugin.run.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/plugin.run.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/plugin.run.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/plugin.run.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/plugin.run.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/plugin.run.md) | unchanged | input: modified |
| [0.50.0](../../0.50.0/commands/plugin.run.md) | unchanged | output: modified |
| [0.49.0](../../0.49.0/commands/plugin.run.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/plugin.run.md) | metadata changed | input: modified, output: modified |
| 0.45.0 (current) | metadata changed | input: modified, output: modified |
| [0.43.0](../../0.43.0/commands/plugin.run.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/plugin.run.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
