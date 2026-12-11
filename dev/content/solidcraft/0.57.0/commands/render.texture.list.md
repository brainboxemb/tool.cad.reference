{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.texture.list",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.texture.list.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.texture.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.texture.list.json)

List Embedded Surface Images

## Input JSON Schema


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "title": "ListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` encoded_bytes ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` resources ` | ` array ` of ([` ResourceInfo `](#output-json-schema-type-resourceinfo)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` resources `

- ` Array item ` — [` ResourceInfo `](#output-json-schema-type-resourceinfo)

### Referenced types

#### Output JSON Schema type ResourceInfo

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimensions ` | ` array ` of (` integer `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` encoded_bytes ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` provenance ` | ` any ` | Yes |  |  |
| ` sha256 ` | ` string ` | Yes |  |  |
| ` users ` | ` array ` of (` string `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ResourceInfo": {
      "properties": {
        "dimensions": {
          "items": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "encoded_bytes": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "provenance": true,
        "sha256": {
          "type": "string"
        },
        "users": {
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "sha256",
        "encoded_bytes",
        "dimensions",
        "provenance",
        "users"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "encoded_bytes": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "resources": {
      "items": {
        "$ref": "#/$defs/ResourceInfo"
      },
      "type": "array"
    }
  },
  "required": [
    "resources",
    "encoded_bytes"
  ],
  "title": "ListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
No parameters. Lists bounded design-owned texture digests, byte counts, dimensions, declared provenance and referencing setups; never returns image bytes or source filesystem paths.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "render.texture.list",
  "label": "List Embedded Surface Images",
  "panel": "",
  "params": "No parameters. Lists bounded design-owned texture digests, byte counts, dimensions, declared provenance and referencing setups; never returns image bytes or source filesystem paths.",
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
| [0.61.0](../../0.61.0/commands/render.texture.list.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.texture.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.texture.list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.texture.list.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.texture.list.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.texture.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.texture.list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.texture.list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.texture.list.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.texture.list.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.texture.list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
