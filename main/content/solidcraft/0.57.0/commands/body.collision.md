{
  "referenceBackend": "solidcraft",
  "referenceCategory": "body",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "body.collision",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/body.collision.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/body.collision.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/body.collision.json)

## Input JSON Schema

Set what a body, or every body of a component, looks like to a simulator.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` shape ` | ` string ` | Yes | \`auto\` (the export decides), \`mesh\`, \`box\`, \`cylinder\`, \`sphere\` or \`none\`. |  |
| ` body ` | ` string \| null ` | No | The body, by name. Give this or \`component\`. | default: ` null ` |
| ` component ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | The component whose bodies to set, by id or name. Give this or \`body\`. |  |


### Structure: ` component `

- ` anyOf 1 ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 2 ` — ` null `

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
  "description": "Set what a body, or every body of a component, looks like to a simulator.",
  "properties": {
    "body": {
      "default": null,
      "description": "The body, by name. Give this or `component`.",
      "type": [
        "string",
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
      "description": "The component whose bodies to set, by id or name. Give this or `body`."
    },
    "shape": {
      "description": "`auto` (the export decides), `mesh`, `box`, `cylinder`, `sphere` or `none`.",
      "type": "string"
    }
  },
  "required": [
    "shape"
  ],
  "title": "BodyCollisionParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`body.collision\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies set. |  |
| ` shape ` | ` string ` | Yes | The shape they now have. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `body.collision` returns.",
  "properties": {
    "bodies": {
      "description": "The bodies set.",
      "items": {
        "type": "string"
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
    },
    "shape": {
      "description": "The shape they now have.",
      "type": "string"
    }
  },
  "required": [
    "bodies",
    "shape"
  ],
  "title": "BodyCollisionResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: its name, or component: id or name for all its bodies; shape: auto|mesh|box|cylinder|sphere|none: what it looks like to a simulator (URDF export; box, cylinder and sphere are set in the body's bounding box)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "body",
  "id": "body.collision",
  "label": "Collision Shape",
  "panel": "",
  "params": "body: its name, or component: id or name for all its bodies; shape: auto|mesh|box|cylinder|sphere|none: what it looks like to a simulator (URDF export; box, cylinder and sphere are set in the body's bounding box)",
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
| [0.61.0](../../0.61.0/commands/body.collision.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/body.collision.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/body.collision.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/body.collision.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/body.collision.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/body.collision.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/body.collision.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
