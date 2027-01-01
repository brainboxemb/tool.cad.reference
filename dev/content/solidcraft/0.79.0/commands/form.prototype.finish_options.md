{
  "referenceBackend": "solidcraft",
  "referenceCategory": "form",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "form.prototype.finish_options",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/form.prototype.finish_options.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/form.prototype.finish_options.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/form.prototype.finish_options.json)

Form Finish Options

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` operation ` | ` string \| null ` | No |  |  |
| ` result ` | [` ResultKind `](#input-json-schema-type-resultkind) \| ` null ` | No | What Finish makes. Kept on the Form itself, not among the staged options. |  |
| ` tolerance ` | ` string \| null ` | No |  |  |


### Structure: ` result `

- ` anyOf 1 ` — [` ResultKind `](#input-json-schema-type-resultkind)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ResultKind

` string `

What a Form makes when it is finished: a solid (its cage must be closed) or a surface body. enum: ` ["solid", "surface"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ResultKind": {
      "description": "What a Form makes when it is finished: a solid (its cage must be closed) or a surface body.",
      "enum": [
        "solid",
        "surface"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "operation": {
      "type": [
        "string",
        "null"
      ]
    },
    "result": {
      "anyOf": [
        {
          "$ref": "#/$defs/ResultKind"
        },
        {
          "type": "null"
        }
      ],
      "description": "What Finish makes. Kept on the Form itself, not among the staged options."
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
| ` result ` | [` ResultKind `](#output-json-schema-type-resultkind) \| ` null ` | No | What Finish makes. Kept on the Form itself, not among the staged options. |  |
| ` tolerance ` | ` string \| null ` | No |  |  |


### Structure: ` result `

- ` anyOf 1 ` — [` ResultKind `](#output-json-schema-type-resultkind)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type ResultKind

` string `

What a Form makes when it is finished: a solid (its cage must be closed) or a surface body. enum: ` ["solid", "surface"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ResultKind": {
      "description": "What a Form makes when it is finished: a solid (its cage must be closed) or a surface body.",
      "enum": [
        "solid",
        "surface"
      ],
      "type": "string"
    }
  },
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
    "result": {
      "anyOf": [
        {
          "$ref": "#/$defs/ResultKind"
        },
        {
          "type": "null"
        }
      ],
      "description": "What Finish makes. Kept on the Form itself, not among the staged options."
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
tolerance?: CAD fitting expression in mm; operation?: new|join|cut|intersect|new_component; result?: solid|surface, what Finish makes. Stages output settings in the active Form without committing it.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.prototype.finish_options",
  "label": "Form Finish Options",
  "panel": "",
  "params": "tolerance?: CAD fitting expression in mm; operation?: new|join|cut|intersect|new_component; result?: solid|surface, what Finish makes. Stages output settings in the active Form without committing it.",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
