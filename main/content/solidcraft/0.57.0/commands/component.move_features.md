{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "component.move_features",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/component.move_features.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/component.move_features.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/component.move_features.json)

## Input JSON Schema

Move timeline features (sketches too) into a component. Their ids, names and timeline order stay, the geometry stays where it is in the world, and the bodies they made move with them. Nothing changes when the move would break a feature, while the timeline is rolled back, or for a component placed more than once.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` features ` | ` array ` of ([` IdOrName `](#input-json-schema-type-idorname)) | Yes | The features to move, by id or name. |  |
| ` component ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | The component they go to, by id or name. Default: the active component. |  |


### Structure: ` component `

- ` anyOf 1 ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 2 ` — ` null `

### Structure: ` features `

- ` Array item ` — [` IdOrName `](#input-json-schema-type-idorname)

### Referenced types

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move timeline features (sketches too) into a component. Their ids, names and timeline order\nstay, the geometry stays where it is in the world, and the bodies they made move with them.\nNothing changes when the move would break a feature, while the timeline is rolled back, or\nfor a component placed more than once.",
  "properties": {
    "component": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdOrName"
        },
        {
          "type": "null"
        }
      ],
      "description": "The component they go to, by id or name. Default: the active component."
    },
    "features": {
      "description": "The features to move, by id or name.",
      "items": {
        "$ref": "#/$defs/IdOrName"
      },
      "type": "array"
    }
  },
  "required": [
    "features"
  ],
  "title": "MoveFeaturesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.move\_features\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies that moved with them. |  |
| ` component ` | ` integer ` | Yes | The component they went to. | minimum: ` 0 `; format: ` "uint64" ` |
| ` moved ` | ` array ` of (` string `) | Yes | The names of the features that moved. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` moved `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.move_features` returns.",
  "properties": {
    "bodies": {
      "description": "The bodies that moved with them.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "component": {
      "description": "The component they went to.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "moved": {
      "description": "The names of the features that moved.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "moved",
    "component",
    "bodies"
  ],
  "title": "MoveFeaturesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
features: [ids or names] (sketches too); component?: where they go (default: the active one) → moved, component, bodies. Ids, names and timeline order stay; the geometry stays where it is in the world; the bodies the features made move with them. Refused while the timeline is rolled back, for a component placed more than once, and for a move that would break a feature (nothing changes)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "move",
  "id": "component.move_features",
  "label": "Move Features to Component",
  "panel": "",
  "params": "features: [ids or names] (sketches too); component?: where they go (default: the active one) → moved, component, bodies. Ids, names and timeline order stay; the geometry stays where it is in the world; the bodies the features made move with them. Refused while the timeline is rolled back, for a component placed more than once, and for a move that would break a feature (nothing changes)",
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
| [0.61.0](../../0.61.0/commands/component.move_features.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.move_features.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.move_features.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.move_features.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.move_features.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.move_features.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.move_features.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.move_features.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.move_features.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.move_features.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.move_features.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
