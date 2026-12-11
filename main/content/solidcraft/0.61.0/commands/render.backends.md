{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.backends",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.backends.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.backends.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.backends.json)

## Input JSON Schema

No parameters: an empty object, as the handlers take it.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "No parameters: an empty object, as the handlers take it.",
  "title": "NoParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.backends\` returns: metadata only; nothing renders and no GPU is probed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` backends ` | ` array ` of (` object `) | Yes | Each backend with its executors, their availability, profiles and limits. |  |
| ` cpu_resource_profiles ` | ` array ` of ([` CpuResourceProfile `](#output-json-schema-type-cpuresourceprofile)) | Yes | The CPU raytracer's resource profiles. |  |
| ` default_backend ` | ` string ` | Yes | The backend a render uses unless a setup names another: \`builtin\`. |  |
| ` schema_version ` | ` integer ` | Yes | The version of this reply's shape: 1. | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` backends `

- ` Array item ` — ` object `

### Structure: ` cpu_resource_profiles `

- ` Array item ` — [` CpuResourceProfile `](#output-json-schema-type-cpuresourceprofile)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type CpuResourceProfile

` object `

A CPU render resource profile: its id and its image, geometry, memory and work limits.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` not specified ` | Yes | The profile's id (\`compact\`, \`studio\`, \`workstation\`). |  |
| ` limits ` | ` object ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CpuResourceProfile": {
      "description": "A CPU render resource profile: its id and its image, geometry, memory and work limits.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The profile's id (`compact`, `studio`, `workstation`)."
        },
        "limits": {
          "additionalProperties": true,
          "type": "object"
        }
      },
      "required": [
        "id",
        "limits"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.backends` returns: metadata only; nothing renders and no GPU is probed.",
  "properties": {
    "backends": {
      "description": "Each backend with its executors, their availability, profiles and limits.",
      "items": {
        "additionalProperties": true,
        "type": "object"
      },
      "type": "array"
    },
    "cpu_resource_profiles": {
      "description": "The CPU raytracer's resource profiles.",
      "items": {
        "$ref": "#/$defs/CpuResourceProfile"
      },
      "type": "array"
    },
    "default_backend": {
      "description": "The backend a render uses unless a setup names another: `builtin`.",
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
    },
    "schema_version": {
      "description": "The version of this reply's shape: 1.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "schema_version",
    "default_backend",
    "backends",
    "cpu_resource_profiles"
  ],
  "title": "RenderBackends",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
No parameters. Returns {schema_version: 1, default_backend: builtin, backends: [{id, label, availability, executors: [{id, availability, profiles, limits, scratch}]}]}. Metadata only; does not start rendering or probe a GPU. See docs/render-backends.md
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "render.backends",
  "label": "Render Backends",
  "panel": "",
  "params": "No parameters. Returns {schema_version: 1, default_backend: builtin, backends: [{id, label, availability, executors: [{id, availability, profiles, limits, scratch}]}]}. Metadata only; does not start rendering or probe a GPU. See docs/render-backends.md",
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
| [0.57.0](../../0.57.0/commands/render.backends.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.backends.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.backends.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.backends.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.backends.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.backends.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.backends.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.backends.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.backends.md) | unchanged | input: introduced, output: introduced |
| [0.43.0](../../0.43.0/commands/render.backends.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.backends.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
