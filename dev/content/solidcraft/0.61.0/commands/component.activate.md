{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "component.activate",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/component.activate.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/component.activate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/component.activate.json)

## Input JSON Schema

Make a component the active one: new sketches and features go into it, authored in its frame. With \`occurrence\` (and \`path\`), the placement that shared geometry is authored through. A change of what is active, not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The component to make active, by id or name (0 or \`"root"\` for the design). |  |
| ` occurrence ` | [` OccurrenceRef `](#input-json-schema-type-occurrenceref) | No | The placement the component is authored in, by id or name, for a component placed more than once. Needed when \`path\` is given. |  |
| ` path ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) | No | The occurrence's exact placement, as occurrence ids from the top of the design (1 to 64), ending in \`occurrence\`, and a placement of the component. Default: the occurrence's first placement. |  |


### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type OccurrenceRef

` number \| string `

An occurrence's id (a number) or its name.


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
    },
    "OccurrencePath": {
      "description": "An exact placement path: 1 to 64 occurrence ids from the root down.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    },
    "OccurrenceRef": {
      "description": "An occurrence's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "dependentRequired": {
    "path": [
      "occurrence"
    ]
  },
  "description": "Make a component the active one: new sketches and features go into it, authored in its\nframe. With `occurrence` (and `path`), the placement that shared geometry is authored\nthrough. A change of what is active, not an undo step.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component to make active, by id or name (0 or `\"root\"` for the design)."
    },
    "occurrence": {
      "$ref": "#/$defs/OccurrenceRef",
      "description": "The placement the component is authored in, by id or name, for a component placed more\nthan once. Needed when `path` is given."
    },
    "path": {
      "$ref": "#/$defs/OccurrencePath",
      "description": "The occurrence's exact placement, as occurrence ids from the top of the design (1 to 64),\nending in `occurrence`, and a placement of the component. Default: the occurrence's\nfirst placement."
    }
  },
  "required": [
    "component"
  ],
  "title": "ActivateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.activate\` and \`component.activate.parent\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` integer ` | Yes | The active component now, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.activate` and `component.activate.parent` return.",
  "properties": {
    "active": {
      "description": "The active component now, by id.",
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
    }
  },
  "required": [
    "active"
  ],
  "title": "ActivateResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id or name (0 or "root" for the design); occurrence?, path?: exact placement used to author shared geometry
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "activate",
  "id": "component.activate",
  "label": "Activate Component",
  "panel": "",
  "params": "component: id or name (0 or \"root\" for the design); occurrence?, path?: exact placement used to author shared geometry",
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
| [0.57.0](../../0.57.0/commands/component.activate.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.activate.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.activate.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.activate.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.activate.md) | unchanged | output: modified |
| [0.50.0](../../0.50.0/commands/component.activate.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.activate.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.activate.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.activate.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.activate.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.activate.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
