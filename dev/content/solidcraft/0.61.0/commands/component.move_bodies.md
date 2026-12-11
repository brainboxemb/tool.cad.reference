{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "component.move_bodies",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/component.move_bodies.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/component.move_bodies.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/component.move_bodies.json)

## Input JSON Schema

Move bodies into another component, keeping them where they are in the world. All or nothing, one undo step; refused while the timeline is rolled back.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | [` DefinitionBodies `](#input-json-schema-type-definitionbodies) | Yes | The bodies, by name. |  |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The component they go to, by id or name. |  |
| ` component_path ` | [` PlacementPath `](#input-json-schema-type-placementpath) | No | The placement of that component to place them by, as occurrence ids from the top (up to 64). A component placed more than once gets them in every instance. Default: its only placement, else the active one. |  |
| ` from_path ` | [` PlacementPath `](#input-json-schema-type-placementpath) | No | The placement of their component they move from, as occurrence ids from the top (up to 64). Default: its only placement, else its first, where its bodies have their own names. |  |


### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


#### Input JSON Schema type DefinitionBodies

` array ` of (` string `)

1 to 1000 different body names. minItems: ` 1 `; maxItems: ` 1000 `

- ` Array item ` — ` string `

#### Input JSON Schema type PlacementPath

` array ` of (` integer `)

An exact placement path: up to 64 occurrence ids from the root down; empty for the design itself. maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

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
    "DefinitionBodies": {
      "description": "1 to 1000 different body names.",
      "items": {
        "type": "string"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array",
      "uniqueItems": true
    },
    "PlacementPath": {
      "description": "An exact placement path: up to 64 occurrence ids from the root down; empty for the design itself.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move bodies into another component, keeping them where they are in the world. All or\nnothing, one undo step; refused while the timeline is rolled back.",
  "properties": {
    "bodies": {
      "$ref": "#/$defs/DefinitionBodies",
      "description": "The bodies, by name."
    },
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component they go to, by id or name."
    },
    "component_path": {
      "$ref": "#/$defs/PlacementPath",
      "description": "The placement of that component to place them by, as occurrence ids from the top (up to\n64). A component placed more than once gets them in every instance. Default: its only\nplacement, else the active one."
    },
    "from_path": {
      "$ref": "#/$defs/PlacementPath",
      "description": "The placement of their component they move from, as occurrence ids from the top (up to\n64). Default: its only placement, else its first, where its bodies have their own names."
    }
  },
  "required": [
    "component",
    "bodies"
  ],
  "title": "MoveBodiesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.move\_bodies\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies that moved. |  |
| ` component ` | ` integer ` | Yes | The component they went to, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` features ` | ` array ` of (` integer `) | Yes | The Body Transfer features that moved them, by id, in the order of \`bodies\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` features `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.move_bodies` returns.",
  "properties": {
    "bodies": {
      "description": "The bodies that moved.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "component": {
      "description": "The component they went to, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "features": {
      "description": "The Body Transfer features that moved them, by id, in the order of `bodies`.",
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
    "bodies",
    "component",
    "features"
  ],
  "title": "MoveBodiesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies: [names], component; component_path?: its placement to place them by (default: its only one, else the active one; a component placed more than once gets them in every instance); from_path?: the placement of their component they move from (default: its only one, else its first, where its bodies have their own names)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "move",
  "id": "component.move_bodies",
  "label": "Move Bodies to Component",
  "panel": "",
  "params": "bodies: [names], component; component_path?: its placement to place them by (default: its only one, else the active one; a component placed more than once gets them in every instance); from_path?: the placement of their component they move from (default: its only one, else its first, where its bodies have their own names)",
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
| [0.57.0](../../0.57.0/commands/component.move_bodies.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.move_bodies.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.move_bodies.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.move_bodies.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.move_bodies.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.move_bodies.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.move_bodies.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.move_bodies.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.move_bodies.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.move_bodies.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.move_bodies.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
