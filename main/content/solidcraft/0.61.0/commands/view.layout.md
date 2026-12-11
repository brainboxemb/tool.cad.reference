{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.layout",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.layout.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.layout.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.layout.json)

## Input JSON Schema

\`view.layout\`: the workspace layout, floating or compact. A display preference the app keeps; the design, the camera and the active tool are not changed, and it never opens a dialog.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mode ` | [` LayoutMode `](#input-json-schema-type-layoutmode) | Yes | \`floating\` or \`compact\`. |  |


### Referenced types

#### Input JSON Schema type LayoutMode

` string `

How the workspace is drawn. enum: ` ["floating", "compact"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "LayoutMode": {
      "description": "How the workspace is drawn.",
      "enum": [
        "floating",
        "compact"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.layout`: the workspace layout, floating or compact. A display preference the app keeps;\nthe design, the camera and the active tool are not changed, and it never opens a dialog.",
  "properties": {
    "mode": {
      "$ref": "#/$defs/LayoutMode",
      "description": "`floating` or `compact`."
    }
  },
  "required": [
    "mode"
  ],
  "title": "LayoutParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.layout\` returns: the layout asked for.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mode ` | [` LayoutMode `](#output-json-schema-type-layoutmode) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type LayoutMode

` string `

How the workspace is drawn. enum: ` ["floating", "compact"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "LayoutMode": {
      "description": "How the workspace is drawn.",
      "enum": [
        "floating",
        "compact"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.layout` returns: the layout asked for.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "mode": {
      "$ref": "#/$defs/LayoutMode"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "mode"
  ],
  "title": "LayoutResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
mode: floating|compact → validated workspace layout; display only, never opens a dialog
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "view.layout",
  "label": "Workspace layout",
  "panel": "",
  "params": "mode: floating|compact → validated workspace layout; display only, never opens a dialog",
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
| [0.57.0](../../0.57.0/commands/view.layout.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.layout.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.layout.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.layout.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.layout.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.layout.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.layout.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.layout.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.layout.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.layout.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.layout.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
