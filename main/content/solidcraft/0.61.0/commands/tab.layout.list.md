{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tab",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "tab.layout.list",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/tab.layout.list.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/tab.layout.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/tab.layout.list.json)

## Input JSON Schema

\`tab.view.reopen\` and \`tab.view.list\` take no parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`tab.view.reopen` and `tab.view.list` take no parameters.",
  "title": "TabViewNoParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The app's saved layout names.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` layouts ` | ` array ` of (` string `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` layouts `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The app's saved layout names.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "layouts": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "layouts"
  ],
  "title": "TabLayoutListReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → layouts: names of the app's saved view layouts; read-only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "tab.layout.list",
  "label": "List Saved View Layouts",
  "panel": "",
  "params": "no parameters → layouts: names of the app's saved view layouts; read-only",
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
| [0.57.0](../../0.57.0/commands/tab.layout.list.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/tab.layout.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/tab.layout.list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/tab.layout.list.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/tab.layout.list.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/tab.layout.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/tab.layout.list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/tab.layout.list.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
