{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "joint.rigid_group",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/joint.rigid_group.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/joint.rigid_group.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/joint.rigid_group.json)

## Input JSON Schema

Join occurrences so that they move together, as they are: a rigid joint, made as built, from the first occurrence to each of the others. One undo step for each joint.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrences ` | [` OccurrenceList `](#input-json-schema-type-occurrencelist) | Yes | The occurrences, each by id or name: 2 to 1000. The first is the one the others are joined to. |  |


### Referenced types

#### Input JSON Schema type OccurrenceKey

` number \| string `

An occurrence by id or name (0 or \`root\`: the root), or the name of a component: its first occurrence.


#### Input JSON Schema type OccurrenceList

` array ` of ([` OccurrenceKey `](#input-json-schema-type-occurrencekey))

2 to 1000 occurrences, each by id or name. minItems: ` 2 `; maxItems: ` 1000 `

- ` Array item ` — [` OccurrenceKey `](#input-json-schema-type-occurrencekey)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "OccurrenceKey": {
      "description": "An occurrence by id or name (0 or `root`: the root), or the name of a component: its first occurrence.",
      "type": [
        "number",
        "string"
      ]
    },
    "OccurrenceList": {
      "description": "2 to 1000 occurrences, each by id or name.",
      "items": {
        "$ref": "#/$defs/OccurrenceKey"
      },
      "maxItems": 1000,
      "minItems": 2,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Join occurrences so that they move together, as they are: a rigid joint, made as built, from\nthe first occurrence to each of the others. One undo step for each joint.",
  "properties": {
    "occurrences": {
      "$ref": "#/$defs/OccurrenceList",
      "description": "The occurrences, each by id or name: 2 to 1000. The first is the one the others are joined\nto."
    }
  },
  "required": [
    "occurrences"
  ],
  "title": "RigidGroupParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.rigid\_group\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joints ` | ` array ` of (` integer `) | Yes | The rigid joints made, by id: one for each occurrence after the first. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` joints `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `joint.rigid_group` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joints": {
      "description": "The rigid joints made, by id: one for each occurrence after the first.",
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
    "joints"
  ],
  "title": "RigidGroupResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrences: [ids or names] (move together, as they are)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rigid_group",
  "id": "joint.rigid_group",
  "label": "Rigid Group",
  "panel": "ASSEMBLE",
  "params": "occurrences: [ids or names] (move together, as they are)",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/joint.rigid_group.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/joint.rigid_group.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/joint.rigid_group.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/joint.rigid_group.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/joint.rigid_group.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/joint.rigid_group.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/joint.rigid_group.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/joint.rigid_group.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/joint.rigid_group.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/joint.rigid_group.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/joint.rigid_group.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
