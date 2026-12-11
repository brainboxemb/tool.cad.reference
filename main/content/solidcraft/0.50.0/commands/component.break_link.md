{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.50.0",
  "title": "component.break_link",
  "type": "reference",
  "url": "/solidcraft/0.50.0/commands/component.break_link.html"
}

[Registry JSON](../../../../solidcraft/0.50.0/commands/component.break_link.json) · [Exact engine.describe JSON](../../../../solidcraft/0.50.0/describe/component.break_link.json)

## Input JSON Schema

Forget a component's link to its design file and keep its bodies as they are. One undo step.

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
  "description": "Forget a component's link to its design file and keep its bodies as they are. One undo step.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The linked component, by id or name."
    }
  },
  "required": [
    "component"
  ],
  "title": "BreakLinkParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.break\_link\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` path ` | ` string ` | Yes | The file it was linked to, as the link stored it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.break_link` returns.",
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
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The file it was linked to, as the link stored it.",
      "type": "string"
    }
  },
  "required": [
    "component",
    "path"
  ],
  "title": "BreakLinkResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id or name of a linked component — keeps its bodies as they are and forgets the source file, and the importer that read it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "break",
  "id": "component.break_link",
  "label": "Break Link",
  "panel": "",
  "params": "component: id or name of a linked component — keeps its bodies as they are and forgets the source file, and the importer that read it",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/component.break_link.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/component.break_link.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.break_link.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.break_link.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.break_link.md) | metadata changed | input: modified, output: modified |
| [0.52.0](../../0.52.0/commands/component.break_link.md) | unchanged | unchanged |
| 0.50.0 (current) | metadata changed | unchanged |
| [0.49.0](../../0.49.0/commands/component.break_link.md) | metadata changed | unchanged |
| [0.48.1](../../0.48.1/commands/component.break_link.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.break_link.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.break_link.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.break_link.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
