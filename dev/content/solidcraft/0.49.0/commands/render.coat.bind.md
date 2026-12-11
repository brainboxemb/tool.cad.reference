{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.49.0",
  "title": "render.coat.bind",
  "type": "reference",
  "url": "/solidcraft/0.49.0/commands/render.coat.bind.html"
}

[Registry JSON](../../../../solidcraft/0.49.0/commands/render.coat.bind.json) · [Exact engine.describe JSON](../../../../solidcraft/0.49.0/describe/render.coat.bind.json)

Save Clear Coat

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body_index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` body_name ` | ` string ` | Yes |  |  |
| ` coat ` | [` CoatNumbers `](#input-json-schema-type-coatnumbers) | Yes |  |  |
| ` expected_revision ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` replace ` | ` boolean ` | No |  | default: ` false ` |
| ` set ` | ` not specified ` | No | Numerical shot snapshot; cannot replace existing coat bindings through this patch. | default: ` {} ` |


### Referenced types

#### Input JSON Schema type CoatNumbers

` object `

Shared clear-coat numbers; the handler validates the renderer's exact domain.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` ior ` | ` number ` | No |  | default: ` 1.5 `; format: ` "double" ` |
| ` roughness ` | ` number ` | No |  | default: ` 0.12 `; format: ` "double" ` |
| ` weight ` | ` number ` | No |  | default: ` 1.0 `; format: ` "double" ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "CoatNumbers": {
      "additionalProperties": false,
      "description": "Shared clear-coat numbers; the handler validates the renderer's exact domain.",
      "properties": {
        "ior": {
          "default": 1.5,
          "format": "double",
          "type": "number"
        },
        "roughness": {
          "default": 0.12,
          "format": "double",
          "type": "number"
        },
        "weight": {
          "default": 1.0,
          "format": "double",
          "type": "number"
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "body_index": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "body_name": {
      "type": "string"
    },
    "coat": {
      "$ref": "#/$defs/CoatNumbers"
    },
    "expected_revision": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "type": "string"
    },
    "replace": {
      "default": false,
      "type": "boolean"
    },
    "set": {
      "default": {},
      "description": "Numerical shot snapshot; cannot replace existing coat bindings through this patch."
    }
  },
  "required": [
    "name",
    "body_index",
    "body_name",
    "coat",
    "expected_revision"
  ],
  "title": "CoatBindParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` geometry_and_engineering_unchanged ` | ` boolean ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` setup ` | ` any ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "geometry_and_engineering_unchanged": {
      "type": "boolean"
    },
    "name": {
      "type": "string"
    },
    "setup": true
  },
  "required": [
    "name",
    "setup",
    "geometry_and_engineering_unchanged"
  ],
  "title": "CoatBindResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name; set?: numerical setup patch; body_index/body_name: exact render.scene identity; expected_revision; coat:{weight:0..1,roughness:0.045..1,ior:1..3}; replace?:false. Stores up to the existing 64 target bound as stable definition/feature/component/occurrence bindings for CPU/GPU. Even zero-weight coats require opaque targets. Same-target Glass refuses. One undo; no geometry, engineering material or appearance mutation.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "render.coat.bind",
  "label": "Save Clear Coat",
  "panel": "",
  "params": "name; set?: numerical setup patch; body_index/body_name: exact render.scene identity; expected_revision; coat:{weight:0..1,roughness:0.045..1,ior:1..3}; replace?:false. Stores up to the existing 64 target bound as stable definition/feature/component/occurrence bindings for CPU/GPU. Even zero-weight coats require opaque targets. Same-target Glass refuses. One undo; no geometry, engineering material or appearance mutation.",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/render.coat.bind.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/render.coat.bind.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.coat.bind.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.coat.bind.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.coat.bind.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.coat.bind.md) | unchanged | input: modified |
| [0.50.0](../../0.50.0/commands/render.coat.bind.md) | unchanged | unchanged |
| 0.49.0 (current) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.coat.bind.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.coat.bind.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.coat.bind.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.coat.bind.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
