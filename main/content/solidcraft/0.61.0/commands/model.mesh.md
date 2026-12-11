{
  "referenceBackend": "solidcraft",
  "referenceCategory": "model",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "model.mesh",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/model.mesh.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/model.mesh.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/model.mesh.json)

## Input JSON Schema

Read a body's evaluated triangle mesh in its owning component's coordinates (millimetres).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` tolerance ` | ` number ` | No | Chord tolerance in mm. Default: 0.05; must be finite and positive. | default: ` 0.05 `; format: ` "double" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read a body's evaluated triangle mesh in its owning component's coordinates (millimetres).",
  "properties": {
    "body": {
      "type": "string"
    },
    "tolerance": {
      "default": 0.05,
      "description": "Chord tolerance in mm. Default: 0.05; must be finite and positive.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "body"
  ],
  "title": "MeshParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` frame ` | ` string ` | Yes |  |  |
| ` positions ` | ` array ` of (` array ` of (` number `)) | Yes |  |  |
| ` triangles ` | ` array ` of (` array ` of (` integer `)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` positions `

- ` Array item ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` triangles `

- ` Array item ` — ` array ` of (` integer `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint32" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "body": {
      "type": "string"
    },
    "component": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frame": {
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "positions": {
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": "array"
    },
    "triangles": {
      "items": {
        "items": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": "array"
    }
  },
  "required": [
    "body",
    "component",
    "frame",
    "positions",
    "triangles"
  ],
  "title": "MeshResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body, tolerance?: finite positive chord tolerance in mm (default 0.05); evaluated component-local mesh, corners at the same point shared, at most 8192 vertices and 16384 triangles; no files or model changes
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "model.mesh",
  "label": "Read Body Mesh",
  "panel": "",
  "params": "body, tolerance?: finite positive chord tolerance in mm (default 0.05); evaluated component-local mesh, corners at the same point shared, at most 8192 vertices and 16384 triangles; no files or model changes",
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
| [0.57.0](../../0.57.0/commands/model.mesh.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/model.mesh.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/model.mesh.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/model.mesh.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/model.mesh.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/model.mesh.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/model.mesh.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/model.mesh.md) | metadata changed | output: modified |
| [0.45.0](../../0.45.0/commands/model.mesh.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/model.mesh.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/model.mesh.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
