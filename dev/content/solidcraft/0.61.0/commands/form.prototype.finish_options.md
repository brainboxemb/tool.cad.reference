{
  "referenceBackend": "solidcraft",
  "referenceCategory": "form",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "form.prototype.finish_options",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/form.prototype.finish_options.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/form.prototype.finish_options.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/form.prototype.finish_options.json)

Form Finish Options

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` operation ` | ` string \| null ` | No |  |  |
| ` tolerance ` | ` string \| null ` | No |  |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "operation": {
      "type": [
        "string",
        "null"
      ]
    },
    "tolerance": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "FinishOptions",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` operation ` | ` string \| null ` | No |  |  |
| ` tolerance ` | ` string \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "operation": {
      "type": [
        "string",
        "null"
      ]
    },
    "tolerance": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "FinishOptions",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
tolerance?: CAD fitting expression in mm; operation?: new|join|cut|intersect|new_component. Stages output settings in the active Form without committing it.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.prototype.finish_options",
  "label": "Form Finish Options",
  "panel": "",
  "params": "tolerance?: CAD fitting expression in mm; operation?: new|join|cut|intersect|new_component. Stages output settings in the active Form without committing it.",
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
| 0.61.0 (current) | metadata changed | unchanged |
| [0.57.0](../../0.57.0/commands/form.prototype.finish_options.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/form.prototype.finish_options.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/form.prototype.finish_options.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/form.prototype.finish_options.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/form.prototype.finish_options.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
