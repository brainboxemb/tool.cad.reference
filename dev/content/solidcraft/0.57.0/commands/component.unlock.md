{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "component.unlock",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/component.unlock.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/component.unlock.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/component.unlock.json)

## Input JSON Schema

Remove the rigid joints that hold a component's contents together (an imported assembly's rigid group), so its parts move and take joints one by one. Refused for the design and when nothing holds the contents together.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The component, by id or name. |  |


### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentRef": {
      "description": "A component's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Remove the rigid joints that hold a component's contents together (an imported assembly's\nrigid group), so its parts move and take joints one by one. Refused for the design and when\nnothing holds the contents together.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component, by id or name."
    }
  },
  "required": [
    "component"
  ],
  "title": "UnlockParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.unlock\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` joints ` | ` array ` of (` integer `) | Yes | The rigid joints removed, by id (an import saved before rigid groups held its contents with these). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` rigid_group ` | ` integer \| null ` | No | The rigid group removed, by id. | minimum: ` 0 `; format: ` "uint64" ` |


### Structure: ` joints `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.unlock` returns.",
  "properties": {
    "component": {
      "description": "The component, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joints": {
      "description": "The rigid joints removed, by id (an import saved before rigid groups held its contents\nwith these).",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "rigid_group": {
      "description": "The rigid group removed, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "component",
    "joints"
  ],
  "title": "UnlockResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: removes the rigid joints that hold its contents together (an imported assembly's rigid group), so its parts move and take joints one by one → joints (the ids removed)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rigid_group",
  "id": "component.unlock",
  "label": "Unlock Contents",
  "panel": "",
  "params": "component: removes the rigid joints that hold its contents together (an imported assembly's rigid group), so its parts move and take joints one by one → joints (the ids removed)",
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
| [0.61.0](../../0.61.0/commands/component.unlock.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.unlock.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.unlock.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.unlock.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.unlock.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.unlock.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.unlock.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.unlock.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.unlock.md) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/component.unlock.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.unlock.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
