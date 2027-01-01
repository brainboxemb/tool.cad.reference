{
  "referenceBackend": "solidcraft",
  "referenceCategory": "body",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "body.print_face",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/body.print_face.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/body.print_face.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/body.print_face.json)

## Input JSON Schema

Mark the flat face of a body at a point as the body's print face, or clear it. A slicer export (\`file.send\_to\_slicer\`, \`file.save\_mesh\` with \`slicer\`, \`file.open\_in\_easyprint\`), and an STL or 3MF export with \`lay\_on\_print\_faces\` (\`file.export\`, \`file.export\_stl\`, \`file.export\_3mf\`, \`file.save\_mesh\`), lays the body on its print face: turned so the face points down and lies at Z = 0, the centre of mass over the origin. A body has one print face at most; marking another replaces it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name. Solid bodies only: a mesh body can't have a print face yet. |  |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | A point on the flat face to mark, in mm. Default: none, which clears the body's print face. |  |


### Structure: ` point `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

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
  "description": "Mark the flat face of a body at a point as the body's print face, or clear it. A slicer\nexport (`file.send_to_slicer`, `file.save_mesh` with `slicer`, `file.open_in_easyprint`), and an\nSTL or 3MF export with `lay_on_print_faces` (`file.export`, `file.export_stl`, `file.export_3mf`,\n`file.save_mesh`), lays the body on its print face: turned so the face points down and lies at\nZ = 0, the centre of mass over the origin. A body has one print face at most; marking another\nreplaces it.",
  "properties": {
    "body": {
      "description": "The body, by name. Solid bodies only: a mesh body can't have a print face yet.",
      "type": "string"
    },
    "point": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point on the flat face to mark, in mm. Default: none, which clears the body's print face."
    }
  },
  "required": [
    "body"
  ],
  "title": "PrintFaceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`body.print\_face\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body. |  |
| ` saved_with_design ` | ` boolean ` | Yes | Whether a save keeps the body's print face in the design's file. False when a face was marked and print faces are not kept (#11512): the design keeps it for this session only. True after a clear. |  |
| ` face ` | ` string \| null ` | No | The persistent name of the face now marked. Absent when the print face was cleared. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `body.print_face` returns.",
  "properties": {
    "body": {
      "description": "The body.",
      "type": "string"
    },
    "face": {
      "description": "The persistent name of the face now marked. Absent when the print face was cleared.",
      "type": [
        "string",
        "null"
      ]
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
    "saved_with_design": {
      "description": "Whether a save keeps the body's print face in the design's file. False when a face was\nmarked and print faces are not kept (#11512): the design keeps it for this session only.\nTrue after a clear.",
      "type": "boolean"
    }
  },
  "required": [
    "body",
    "saved_with_design"
  ],
  "title": "PrintFaceResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: its name; point?: [x, y, z] on a flat face of it, in mm (omit to clear) → {body, face?, saved_with_design}: marks the face a slicer export (file.send_to_slicer, file.save_mesh with slicer, file.open_in_easyprint), or an STL or 3MF export with lay_on_print_faces (file.export, file.export_stl, file.export_3mf, file.save_mesh), lays the body on: turned so the face points down at Z = 0, the centre of mass over the origin. One per body, replacing the last; flat faces of solid bodies only. A print face that is gone or no longer flat is reported in the export's warnings, and the body exported as it lies. saved_with_design is false when saves leave the face out (print faces not kept, as in the app by default)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "print_face",
  "id": "body.print_face",
  "label": "Print Face",
  "panel": "",
  "params": "body: its name; point?: [x, y, z] on a flat face of it, in mm (omit to clear) → {body, face?, saved_with_design}: marks the face a slicer export (file.send_to_slicer, file.save_mesh with slicer, file.open_in_easyprint), or an STL or 3MF export with lay_on_print_faces (file.export, file.export_stl, file.export_3mf, file.save_mesh), lays the body on: turned so the face points down at Z = 0, the centre of mass over the origin. One per body, replacing the last; flat faces of solid bodies only. A print face that is gone or no longer flat is reported in the export's warnings, and the body exported as it lies. saved_with_design is false when saves leave the face out (print faces not kept, as in the app by default)",
  "ribbon": [],
  "shortcut": "Ctrl+B",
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
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
