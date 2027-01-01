{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.export_face_dxf",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.export_face_dxf.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.export_face_dxf.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.export_face_dxf.json)

## Input JSON Schema

Save one flat face of a solid body as a 2D DXF drawing at its real size, in mm: to the file \`path\`, or, without it, as text in the reply. The drawing has the face's outline and its holes, seen from outside the body, with lines, arcs, circles, ellipses and splines written as themselves. Its 0,0 is the model origin seen square to the face. The design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name. Solid bodies only. |  |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) | Yes | A point on the flat face to export, in mm. |  |
| ` path ` | ` string \| null ` | No | The file to write. Default (also when blank): none, and the DXF text is returned. | default: ` null ` |


### Referenced types

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Save one flat face of a solid body as a 2D DXF drawing at its real size, in mm: to the file\n`path`, or, without it, as text in the reply. The drawing has the face's outline and its holes,\nseen from outside the body, with lines, arcs, circles, ellipses and splines written as\nthemselves. Its 0,0 is the model origin seen square to the face. The design is not changed.",
  "properties": {
    "body": {
      "description": "The body, by name. Solid bodies only.",
      "type": "string"
    },
    "path": {
      "default": null,
      "description": "The file to write. Default (also when blank): none, and the DXF text is returned.",
      "type": [
        "string",
        "null"
      ]
    },
    "point": {
      "$ref": "#/$defs/Point3",
      "description": "A point on the flat face to export, in mm."
    }
  },
  "required": [
    "body",
    "point"
  ],
  "title": "ExportFaceDxfParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.export\_dxf\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of (` string `) | No | What the sketch holds that the file does not. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "With a `path`: the file was written.",
      "properties": {
        "entities": {
          "description": "How many entities it holds.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "description": "The file written, as given.",
          "type": "string"
        }
      },
      "required": [
        "path",
        "entities"
      ],
      "type": "object"
    },
    {
      "description": "Without one: the DXF as text.",
      "properties": {
        "dxf": {
          "description": "The DXF file's text.",
          "type": "string"
        },
        "entities": {
          "description": "How many entities it holds.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "dxf",
        "entities"
      ],
      "type": "object"
    }
  ],
  "description": "What `sketch.export_dxf` returns.",
  "properties": {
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
    "warnings": {
      "description": "What the sketch holds that the file does not.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "ExportDxfResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: its name; point: [x, y, z] on a flat face of it, in mm; path?: .dxf file to write (else the DXF text is returned) → {path | dxf, entities}: the face's outline and holes at 1:1 in mm, as seen from outside the body, with lines, arcs, circles, ellipses and splines written as themselves. The drawing's 0,0 is the model origin seen square to the face. Flat faces of solid bodies only; the design is not changed
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export_face_dxf",
  "label": "Export Face as DXF",
  "panel": "",
  "params": "body: its name; point: [x, y, z] on a flat face of it, in mm; path?: .dxf file to write (else the DXF text is returned) → {path | dxf, entities}: the face's outline and holes at 1:1 in mm, as seen from outside the body, with lines, arcs, circles, ellipses and splines written as themselves. The drawing's 0,0 is the model origin seen square to the face. Flat faces of solid bodies only; the design is not changed",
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
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
