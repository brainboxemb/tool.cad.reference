{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "parameters.name_driven",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/parameters.name_driven.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/parameters.name_driven.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/parameters.name_driven.json)

## Input JSON Schema

Give a driven dimension that has no name one, so it is listed as a parameter (#25214). Works outside sketch editing. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | ` string ` | Yes | The driven dimension's constraint id. | minLength: ` 1 ` |
| ` name ` | ` string ` | Yes | The name to give it, as for a new parameter. Spaces at either end are dropped. | minLength: ` 1 ` |
| ` sketch ` | ` integer ` | Yes | The sketch feature's id. | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Give a driven dimension that has no name one, so it is listed as a parameter (#25214). Works\noutside sketch editing. One undo step.",
  "properties": {
    "constraint": {
      "description": "The driven dimension's constraint id.",
      "minLength": 1,
      "type": "string"
    },
    "name": {
      "description": "The name to give it, as for a new parameter. Spaces at either end are dropped.",
      "minLength": 1,
      "type": "string"
    },
    "sketch": {
      "description": "The sketch feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "sketch",
    "constraint",
    "name"
  ],
  "title": "ParamNameDrivenParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parameters.name\_driven\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | ` string ` | Yes | The driven dimension's constraint id. |  |
| ` name ` | ` string ` | Yes | The name it now has. |  |
| ` sketch ` | ` integer ` | Yes | The sketch feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parameters.name_driven` returns.",
  "properties": {
    "constraint": {
      "description": "The driven dimension's constraint id.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The name it now has.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "sketch",
    "constraint",
    "name"
  ],
  "title": "ParamDrivenNamed",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch: the sketch feature's id, constraint: a driven dimension's id that has no name, name: the parameter name to give it. The dimension then shows in Parameters, read-only, and other dimensions of its sketch can use it; use parameters.rename to change a name later
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "dimension",
  "id": "parameters.name_driven",
  "label": "Name Driven Dimension",
  "panel": "",
  "params": "sketch: the sketch feature's id, constraint: a driven dimension's id that has no name, name: the parameter name to give it. The dimension then shows in Parameters, read-only, and other dimensions of its sketch can use it; use parameters.rename to change a name later",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
