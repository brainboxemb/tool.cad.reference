{
  "referenceBackend": "solidcraft",
  "referenceCategory": "browser",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "browser.ungroup",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/browser.ungroup.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/browser.ungroup.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/browser.ungroup.json)

## Input JSON Schema

Remove a group: its items and child groups go up to the group that holds it, or the folder, in the place the group had. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | [` GroupId `](#input-json-schema-type-groupid) | Yes |  |  |


### Referenced types

#### Input JSON Schema type GroupId

` integer `

A browser group's id (see \`browser.group\`). minimum: ` 0 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "GroupId": {
      "description": "A browser group's id (see `browser.group`).",
      "minimum": 0,
      "type": "integer"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Remove a group: its items and child groups go up to the group that holds it, or the folder,\nin the place the group had. One undo step.",
  "properties": {
    "group": {
      "$ref": "#/$defs/GroupId"
    }
  },
  "required": [
    "group"
  ],
  "title": "BrowserUngroupParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`browser.ungroup\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | ` integer ` | Yes | The group that is gone. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `browser.ungroup` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "group": {
      "description": "The group that is gone.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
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
    "group"
  ],
  "title": "BrowserUngrouped",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
group: id (its items and child groups go up to the group that holds it, or the folder)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "folder",
  "id": "browser.ungroup",
  "label": "Ungroup",
  "panel": "",
  "params": "group: id (its items and child groups go up to the group that holds it, or the folder)",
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
| [0.57.0](../../0.57.0/commands/browser.ungroup.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/browser.ungroup.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/browser.ungroup.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/browser.ungroup.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/browser.ungroup.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/browser.ungroup.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/browser.ungroup.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/browser.ungroup.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/browser.ungroup.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/browser.ungroup.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/browser.ungroup.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
