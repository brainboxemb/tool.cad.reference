{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "component.copies",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/component.copies.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/component.copies.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/component.copies.json)

## Input JSON Schema

Find the components, not linked, whose own history builds the same bodies as a linked component. The design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The linked component, by id or name. |  |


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
  "description": "Find the components, not linked, whose own history builds the same bodies as a linked\ncomponent. The design is not changed.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The linked component, by id or name."
    }
  },
  "required": [
    "component"
  ],
  "title": "CopiesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.copies\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` copies ` | ` array ` of ([` CopyInfo `](#output-json-schema-type-copyinfo)) | Yes | The components that build the same bodies, not linked. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` copies `

- ` Array item ` — [` CopyInfo `](#output-json-schema-type-copyinfo)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type CopyInfo

` object `

A component, by id and name.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string \| null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CopyInfo": {
      "description": "A component, by id and name.",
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
        "name": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "component",
        "name"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.copies` returns.",
  "properties": {
    "copies": {
      "description": "The components that build the same bodies, not linked.",
      "items": {
        "$ref": "#/$defs/CopyInfo"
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
    "copies"
  ],
  "title": "CopiesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id or name of a linked component → copies: [{component, name}], the components not linked whose own history builds the same bodies
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "component.copies",
  "label": "Find Identical Copies",
  "panel": "",
  "params": "component: id or name of a linked component → copies: [{component, name}], the components not linked whose own history builds the same bodies",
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
| [0.61.0](../../0.61.0/commands/component.copies.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.copies.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.copies.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.copies.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.copies.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.copies.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.copies.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.copies.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.copies.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.copies.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.copies.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
