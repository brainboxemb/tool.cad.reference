{
  "referenceBackend": "solidcraft",
  "referenceCategory": "form",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "form.blend.import",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/form.blend.import.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/form.blend.import.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/form.blend.import.json)

Import Blender Forms

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes |  |  |
| ` objects ` | ` array ` of (` string `) | No |  | default: ` [] ` |


### Structure: ` objects `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "objects": {
      "default": [],
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "title": "BlendImport",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` boolean ` | Yes |  |  |
| ` objects ` | ` array ` of ([` BlendObject `](#output-json-schema-type-blendobject)) | Yes |  |  |
| ` path ` | ` string ` | Yes |  |  |
| ` rejected ` | ` array ` of (` string `) | Yes |  |  |
| ` bytes ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` surface ` | ` boolean \| null ` | No |  |  |


### Structure: ` objects `

- ` Array item ` — [` BlendObject `](#output-json-schema-type-blendobject)

### Structure: ` rejected `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type BlendObject

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` faces ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` levels ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` points ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BlendObject": {
      "properties": {
        "faces": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "levels": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "points": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "name",
        "points",
        "faces",
        "levels"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "active": {
      "type": "boolean"
    },
    "bytes": {
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "objects": {
      "items": {
        "$ref": "#/$defs/BlendObject"
      },
      "type": "array"
    },
    "path": {
      "type": "string"
    },
    "rejected": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "surface": {
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "path",
    "objects",
    "rejected",
    "active"
  ],
  "title": "BlendReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: .blend file; objects?: exact names (default all supported mesh objects, maximum 16). Open editable cages with units, transforms and creases; Finish saves staged Forms, Cancel discards the import. Unsupported objects are reported.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.blend.import",
  "label": "Import Blender Forms",
  "panel": "FORMS",
  "params": "path: .blend file; objects?: exact names (default all supported mesh objects, maximum 16). Open editable cages with units, transforms and creases; Finish saves staged Forms, Cancel discards the import. Unsupported objects are reported.",
  "ribbon": [
    {
      "group": "Forms",
      "in_menu": true,
      "label": "Import Blender Forms",
      "tab": "Surface"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SURFACE"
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
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
