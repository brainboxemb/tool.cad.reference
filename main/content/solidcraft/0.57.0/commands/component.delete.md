{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "component.delete",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/component.delete.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/component.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/component.delete.json)

## Input JSON Schema

Delete a component with its subcomponents, placements and features. Refused for the design itself, and for a tree that supplies a body transfer recorded outside it.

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
  "description": "Delete a component with its subcomponents, placements and features. Refused for the design\nitself, and for a tree that supplies a body transfer recorded outside it.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component, by id or name."
    }
  },
  "required": [
    "component"
  ],
  "title": "DeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` array ` of (` integer `) | Yes | The components removed, by id: it and everything inside it. |  |
| ` features ` | ` array ` of (` integer `) | Yes | The features that were inside them, by id. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` deleted `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` features `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.delete` returns.",
  "properties": {
    "deleted": {
      "description": "The components removed, by id: it and everything inside it.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "features": {
      "description": "The features that were inside them, by id.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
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
    "deleted",
    "features"
  ],
  "title": "DeleteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: deletes it, its subcomponents, occurrences and features
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "component.delete",
  "label": "Delete Component",
  "panel": "",
  "params": "component: deletes it, its subcomponents, occurrences and features",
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
| [0.61.0](../../0.61.0/commands/component.delete.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.delete.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.delete.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.delete.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
