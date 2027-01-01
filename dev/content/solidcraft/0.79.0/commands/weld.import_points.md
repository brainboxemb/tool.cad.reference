{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "weld.import_points",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/weld.import_points.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/weld.import_points.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/weld.import_points.json)

## Input JSON Schema

Import resistance spot-weld points from CSV text or a CSV file.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` coordinates ` | [` WeldImportCoordinates `](#input-json-schema-type-weldimportcoordinates) | Yes | Where the file's points lie. Required: a file's convention is never guessed. |  |
| ` duplicate_distance ` | ` number \| null ` | No | Two spots on the same sheets this near or nearer are one spot twice, mm (default 0.05). | default: ` null `; format: ` "double" ` |
| ` partial ` | ` boolean \| null ` | No | Import the rows that fit and report the rest (default false: one failing row imports nothing). | default: ` null ` |
| ` path ` | ` string \| null ` | No | The CSV file to read. Give this or \`text\`. | default: ` null ` |
| ` system ` | ` string \| null ` | No | The system or data set the file's ids belong to. An id is there once per system; with none, once among the points without one. Never taken from the file or its path. | default: ` null ` |
| ` text ` | ` string \| null ` | No | The CSV itself. Give this or \`path\`. | default: ` null ` |


### Referenced types

#### Input JSON Schema type WeldImportCoordinates

` "top_face" `

Where a file's points lie on the parts.

- ` oneOf 1 ` — ` "top_face" `: On the outer face of the top sheet, in the design's coordinates, in millimetres.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "WeldImportCoordinates": {
      "description": "Where a file's points lie on the parts.",
      "oneOf": [
        {
          "const": "top_face",
          "description": "On the outer face of the top sheet, in the design's coordinates, in millimetres.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Import resistance spot-weld points from CSV text or a CSV file.",
  "properties": {
    "coordinates": {
      "$ref": "#/$defs/WeldImportCoordinates",
      "description": "Where the file's points lie. Required: a file's convention is never guessed."
    },
    "duplicate_distance": {
      "default": null,
      "description": "Two spots on the same sheets this near or nearer are one spot twice, mm (default 0.05).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "partial": {
      "default": null,
      "description": "Import the rows that fit and report the rest (default false: one failing row imports nothing).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "path": {
      "default": null,
      "description": "The CSV file to read. Give this or `text`.",
      "type": [
        "string",
        "null"
      ]
    },
    "system": {
      "default": null,
      "description": "The system or data set the file's ids belong to. An id is there once per system; with none,\nonce among the points without one. Never taken from the file or its path.",
      "type": [
        "string",
        "null"
      ]
    },
    "text": {
      "default": null,
      "description": "The CSV itself. Give this or `path`.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "coordinates"
  ],
  "title": "WeldImportPointsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What an import did: one weld a row imported, and the rows a partial import left out.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` failed ` | ` array ` of ([` WeldImportFailedRow `](#output-json-schema-type-weldimportfailedrow)) | Yes | Rows left out. Empty unless \`partial\` was asked for. |  |
| ` imported ` | ` array ` of ([` WeldImportedPoint `](#output-json-schema-type-weldimportedpoint)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | Parameter diagnostics in warn mode. |  |


### Structure: ` failed `

- ` Array item ` — [` WeldImportFailedRow `](#output-json-schema-type-weldimportfailedrow)

### Structure: ` imported `

- ` Array item ` — [` WeldImportedPoint `](#output-json-schema-type-weldimportedpoint)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type WeldImportFailedRow

` object `

One row left out, with why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` reason ` | ` string ` | Yes |  |  |
| ` row ` | ` integer ` | Yes | The row in the file, the header being row 1. | minimum: ` 0 `; format: ` "uint" ` |
| ` field ` | ` string \| null ` | No | The column the problem is in, when it is in one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type WeldImportedPoint

` object `

One row imported: the weld it became.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | Shared document identity of the new weld. | minimum: ` 0 `; format: ` "uint64" ` |
| ` number ` | ` string ` | Yes | Visible weld number, W1, W2, etc. |  |
| ` row ` | ` integer ` | Yes | The row in the file, the header being row 1. | minimum: ` 0 `; format: ` "uint" ` |
| ` external_id ` | ` string \| null ` | No | The row's id, as saved on the spot's point. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "WeldImportFailedRow": {
      "description": "One row left out, with why.",
      "properties": {
        "field": {
          "description": "The column the problem is in, when it is in one.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "type": "string"
        },
        "row": {
          "description": "The row in the file, the header being row 1.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "row",
        "reason"
      ],
      "type": "object"
    },
    "WeldImportedPoint": {
      "description": "One row imported: the weld it became.",
      "properties": {
        "external_id": {
          "description": "The row's id, as saved on the spot's point.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Shared document identity of the new weld.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "number": {
          "description": "Visible weld number, W1, W2, etc.",
          "type": "string"
        },
        "row": {
          "description": "The row in the file, the header being row 1.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "row",
        "id",
        "number"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What an import did: one weld a row imported, and the rows a partial import left out.",
  "properties": {
    "failed": {
      "description": "Rows left out. Empty unless `partial` was asked for.",
      "items": {
        "$ref": "#/$defs/WeldImportFailedRow"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "imported": {
      "items": {
        "$ref": "#/$defs/WeldImportedPoint"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "Parameter diagnostics in warn mode.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "imported",
    "failed"
  ],
  "title": "WeldPointsImported",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
text?|path?: the CSV (header row; columns by name: x_mm, y_mm, z_mm, diameter_mm, and optionally external_id, top_sheet, sheets separated by `;`); coordinates: top_face (required: each point lies on the outer face of its top sheet, design coordinates, mm); duplicate_distance?: mm (default 0.05); partial?: bool (default false: one failing row imports nothing); system?: the system the ids belong to → imported: [{row, external_id?, id, number}], failed: [{row, field?, reason}]; one resistance spot weld (process 21) a row, each built once before anything is saved, one undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "weld.import_points",
  "label": "Import Weld Points",
  "panel": "",
  "params": "text?|path?: the CSV (header row; columns by name: x_mm, y_mm, z_mm, diameter_mm, and optionally external_id, top_sheet, sheets separated by `;`); coordinates: top_face (required: each point lies on the outer face of its top sheet, design coordinates, mm); duplicate_distance?: mm (default 0.05); partial?: bool (default false: one failing row imports nothing); system?: the system the ids belong to → imported: [{row, external_id?, id, number}], failed: [{row, field?, reason}]; one resistance spot weld (process 21) a row, each built once before anything is saved, one undo step",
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
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
