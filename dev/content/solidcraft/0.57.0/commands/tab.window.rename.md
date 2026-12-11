{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tab",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "tab.window.rename",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/tab.window.rename.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/tab.window.rename.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/tab.window.rename.json)

## Input JSON Schema

Set a native view window's display name.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` window ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set a native view window's display name.",
  "properties": {
    "name": {
      "type": "string"
    },
    "window": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "window",
    "name"
  ],
  "title": "TabWindowRenameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Set a native view window's display name.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` window ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set a native view window's display name.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "window": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "window",
    "name"
  ],
  "title": "TabWindowRenameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
window: a pop-out id; name: new window name → window, name
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rename",
  "id": "tab.window.rename",
  "label": "Rename Window",
  "panel": "",
  "params": "window: a pop-out id; name: new window name → window, name",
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
| [0.61.0](../../0.61.0/commands/tab.window.rename.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/tab.window.rename.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/tab.window.rename.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/tab.window.rename.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/tab.window.rename.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/tab.window.rename.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/tab.window.rename.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/tab.window.rename.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
