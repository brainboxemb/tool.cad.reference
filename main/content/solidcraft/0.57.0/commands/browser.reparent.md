{
  "referenceBackend": "solidcraft",
  "referenceCategory": "browser",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "browser.reparent",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/browser.reparent.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/browser.reparent.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/browser.reparent.json)

## Input JSON Schema

Move placements, timeline features and bodies into a component in one undo step, all or nothing. Placements move first and take what they hold, then features, which take the bodies they made, then the bodies still elsewhere (a body transfer, which leaves its features behind). Anything already in the component is left alone.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array \| null ` | No | The bodies to move, by name. | default: ` null ` |
| ` component ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | The component they go to, by id or name. Default: the active component. |  |
| ` component_path ` | ` array \| null ` | No | The placement of that component to place them by, as occurrence ids from the top. | default: ` null ` |
| ` features ` | ` array \| null ` | No | The features to move, by id or name. |  |
| ` occurrences ` | ` array \| null ` | No | The placements to move. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` component `

- ` anyOf 1 ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 2 ` — ` null `

### Structure: ` component_path `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` features `

- ` Array item ` — [` IdOrName `](#input-json-schema-type-idorname)

### Structure: ` occurrences `

- ` Array item ` — [` PlacementRef `](#input-json-schema-type-placementref)

### Referenced types

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type PlacementRef

` integer ` \| ` array ` of (` integer `)

A placement: an occurrence id, or its path of occurrence ids from the top of the design.

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `
- ` anyOf 2 ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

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
    },
    "PlacementRef": {
      "anyOf": [
        {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      ],
      "description": "A placement: an occurrence id, or its path of occurrence ids from the top of the design."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move placements, timeline features and bodies into a component in one undo step, all or\nnothing. Placements move first and take what they hold, then features, which take the bodies\nthey made, then the bodies still elsewhere (a body transfer, which leaves its features\nbehind). Anything already in the component is left alone.",
  "properties": {
    "bodies": {
      "default": null,
      "description": "The bodies to move, by name.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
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
    "component_path": {
      "default": null,
      "description": "The placement of that component to place them by, as occurrence ids from the top.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "features": {
      "description": "The features to move, by id or name.",
      "items": {
        "$ref": "#/$defs/IdOrName"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "occurrences": {
      "description": "The placements to move.",
      "items": {
        "$ref": "#/$defs/PlacementRef"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "title": "ReparentItemsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`browser.reparent\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies that were transferred on their own. |  |
| ` component ` | ` integer ` | Yes | The component they went to. | minimum: ` 0 `; format: ` "uint64" ` |
| ` features ` | ` array ` of (` string `) | Yes | The names of the features that moved. |  |
| ` occurrences ` | ` array ` of (` integer `) | Yes | The occurrence ids that moved. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` features `

- ` Array item ` — ` string `

### Structure: ` occurrences `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `browser.reparent` returns.",
  "properties": {
    "bodies": {
      "description": "The bodies that were transferred on their own.",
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
    "features": {
      "description": "The names of the features that moved.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "occurrences": {
      "description": "The occurrence ids that moved.",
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
    }
  },
  "required": [
    "component",
    "occurrences",
    "features",
    "bodies"
  ],
  "title": "ReparentItemsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Moves placements, features and bodies into a component. occurrences?: [ids or paths], features?: [ids or names], bodies?: [names], component?: where they go (default: the active one), component_path?: its placement → component, occurrences, features, bodies (what moved). One undo step, all or nothing: placements move first (taking what they hold), then features (taking the bodies they made), then the bodies still elsewhere (a body transfer, which leaves its features behind)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "move",
  "id": "browser.reparent",
  "label": "Move to Component",
  "panel": "",
  "params": "Moves placements, features and bodies into a component. occurrences?: [ids or paths], features?: [ids or names], bodies?: [names], component?: where they go (default: the active one), component_path?: its placement → component, occurrences, features, bodies (what moved). One undo step, all or nothing: placements move first (taking what they hold), then features (taking the bodies they made), then the bodies still elsewhere (a body transfer, which leaves its features behind)",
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
| [0.61.0](../../0.61.0/commands/browser.reparent.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/browser.reparent.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/browser.reparent.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/browser.reparent.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/browser.reparent.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/browser.reparent.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/browser.reparent.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/browser.reparent.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/browser.reparent.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/browser.reparent.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/browser.reparent.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
