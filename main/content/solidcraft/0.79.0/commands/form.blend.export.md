{
  "referenceBackend": "solidcraft",
  "referenceCategory": "form",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "form.blend.export",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/form.blend.export.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/form.blend.export.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/form.blend.export.json)

Export Blender Forms

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes |  |  |
| ` features ` | ` array ` of (` integer `) | No |  | default: ` [] ` |
| ` name ` | ` string \| null ` | No |  |  |
| ` operation ` | ` string \| null ` | No |  |  |
| ` surface ` | ` boolean ` | No |  | default: ` false ` |
| ` targets ` | ` array \| null ` | No |  |  |
| ` tolerance ` | ` number \| null ` | No |  | format: ` "double" ` |


### Structure: ` features `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` targets `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "features": {
      "default": [],
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "name": {
      "type": [
        "string",
        "null"
      ]
    },
    "operation": {
      "type": [
        "string",
        "null"
      ]
    },
    "path": {
      "type": "string"
    },
    "surface": {
      "default": false,
      "type": "boolean"
    },
    "targets": {
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "tolerance": {
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "path"
  ],
  "title": "BlendExport",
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
path: .blend destination; surface?: false (editable quad cages with subdivision and creases) or true (evaluated CAD triangle meshes, no subdivision modifier); features?: saved feature ids (cages require Forms); name?: current editor object name; tolerance?, operation?, targets?: active Form fitting/Finish options. Default: current editor and staged Forms, otherwise saved Forms for cages or current bodies for surfaces. Export never finishes the live editor.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.blend.export",
  "label": "Export Blender Forms",
  "panel": "FORMS",
  "params": "path: .blend destination; surface?: false (editable quad cages with subdivision and creases) or true (evaluated CAD triangle meshes, no subdivision modifier); features?: saved feature ids (cages require Forms); name?: current editor object name; tolerance?, operation?, targets?: active Form fitting/Finish options. Default: current editor and staged Forms, otherwise saved Forms for cages or current bodies for surfaces. Export never finishes the live editor.",
  "ribbon": [
    {
      "group": "Forms",
      "in_menu": true,
      "label": "Export Blender Forms",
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
