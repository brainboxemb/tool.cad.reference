{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "motion.delete",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/motion.delete.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/motion.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/motion.delete.json)

## Input JSON Schema

Delete a motion study. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` study ` | ` number \| string ` | Yes | The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete a motion study. One undo step.",
  "properties": {
    "study": {
      "description": "The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "study"
  ],
  "title": "MotionStudyDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`motion.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` string ` | Yes | The deleted study's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `motion.delete` returns.",
  "properties": {
    "deleted": {
      "description": "The deleted study's name.",
      "type": "string"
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
    "deleted"
  ],
  "title": "MotionStudyDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
study
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "motion.delete",
  "label": "Delete Motion Study",
  "panel": "",
  "params": "study",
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
| [0.57.0](../../0.57.0/commands/motion.delete.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/motion.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/motion.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/motion.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/motion.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/motion.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/motion.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/motion.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/motion.delete.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/motion.delete.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/motion.delete.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
