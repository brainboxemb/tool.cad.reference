{
  "referenceBackend": "solidcraft",
  "referenceCategory": "frame",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "frame.profile_file.inspect",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/frame.profile_file.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/frame.profile_file.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/frame.profile_file.inspect.json)

## Input JSON Schema

Parameters for \`frame.profile\_file.inspect\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` file_name ` | ` string \| null ` | No | Optional display file name when supplying \`text\`. | default: ` null ` |
| ` format ` | ` string \| null ` | No | Optional explicit file format (\`"dxf"\` or \`"solidcraft"\`). | default: ` null ` |
| ` layers ` | ` array \| null ` | No | For DXF files: optional list of layer names to include when detecting enclosed areas. | default: ` null ` |
| ` path ` | ` string \| null ` | No | Path to a DXF or SolidCraft design/part file on disk. Give \`path\` or \`text\`. | default: ` null ` |
| ` text ` | ` string \| null ` | No | Inline DXF or JSON design text. Give \`text\` or \`path\`. | default: ` null ` |
| ` units ` | ` string \| null ` | No | For DXF files: unit mode (\`"file"\`, \`"mm"\`, \`"in"\`, or \`"cm"\`). Default: \`"file"\`. | default: ` null ` |


### Structure: ` layers `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Parameters for `frame.profile_file.inspect`.",
  "properties": {
    "file_name": {
      "default": null,
      "description": "Optional display file name when supplying `text`.",
      "type": [
        "string",
        "null"
      ]
    },
    "format": {
      "default": null,
      "description": "Optional explicit file format (`\"dxf\"` or `\"solidcraft\"`).",
      "type": [
        "string",
        "null"
      ]
    },
    "layers": {
      "default": null,
      "description": "For DXF files: optional list of layer names to include when detecting enclosed areas.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "path": {
      "default": null,
      "description": "Path to a DXF or SolidCraft design/part file on disk. Give `path` or `text`.",
      "type": [
        "string",
        "null"
      ]
    },
    "text": {
      "default": null,
      "description": "Inline DXF or JSON design text. Give `text` or `path`.",
      "type": [
        "string",
        "null"
      ]
    },
    "units": {
      "default": null,
      "description": "For DXF files: unit mode (`\"file\"`, `\"mm\"`, `\"in\"`, or `\"cm\"`). Default: `\"file\"`.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "ProfileFileInspectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Result of \`frame.profile\_file.inspect\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` file_name ` | ` string ` | Yes |  |  |
| ` format ` | ` string ` | Yes |  |  |
| ` layers ` | ` array ` of ([` InspectedLayerInfo `](#output-json-schema-type-inspectedlayerinfo)) | Yes |  |  |
| ` sketches ` | ` array ` of ([` InspectedSketchInfo `](#output-json-schema-type-inspectedsketchinfo)) | Yes |  |  |
| ` detected_unit_mm ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` layers `

- ` Array item ` — [` InspectedLayerInfo `](#output-json-schema-type-inspectedlayerinfo)

### Structure: ` sketches `

- ` Array item ` — [` InspectedSketchInfo `](#output-json-schema-type-inspectedsketchinfo)

### Referenced types

#### Output JSON Schema type InspectedLayerInfo

` object `

One DXF layer summary returned by \`frame.profile\_file.inspect\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entities ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InspectedRegionInfo

` object `

One enclosed area returned by \`frame.profile\_file.inspect\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area ` | ` number ` | Yes |  | format: ` "double" ` |
| ` depth ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` height ` | ` number ` | Yes |  | format: ` "double" ` |
| ` holes ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` width ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InspectedSketchInfo

` object `

One sketch (or DXF Model Space) returned by \`frame.profile\_file.inspect\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` string ` | Yes |  |  |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` regions ` | ` array ` of ([` InspectedRegionInfo `](#output-json-schema-type-inspectedregioninfo)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "InspectedLayerInfo": {
      "description": "One DXF layer summary returned by `frame.profile_file.inspect`.",
      "properties": {
        "entities": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        }
      },
      "required": [
        "name",
        "entities"
      ],
      "type": "object"
    },
    "InspectedRegionInfo": {
      "description": "One enclosed area returned by `frame.profile_file.inspect`.",
      "properties": {
        "area": {
          "format": "double",
          "type": "number"
        },
        "depth": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "height": {
          "format": "double",
          "type": "number"
        },
        "holes": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "min": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "width": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "index",
        "area",
        "width",
        "height",
        "min",
        "max",
        "holes",
        "depth"
      ],
      "type": "object"
    },
    "InspectedSketchInfo": {
      "description": "One sketch (or DXF Model Space) returned by `frame.profile_file.inspect`.",
      "properties": {
        "component": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "regions": {
          "items": {
            "$ref": "#/$defs/InspectedRegionInfo"
          },
          "type": "array"
        }
      },
      "required": [
        "id",
        "name",
        "component",
        "regions"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Result of `frame.profile_file.inspect`.",
  "properties": {
    "detected_unit_mm": {
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "file_name": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "type": "string"
    },
    "layers": {
      "items": {
        "$ref": "#/$defs/InspectedLayerInfo"
      },
      "type": "array"
    },
    "sketches": {
      "items": {
        "$ref": "#/$defs/InspectedSketchInfo"
      },
      "type": "array"
    }
  },
  "required": [
    "file_name",
    "format",
    "layers",
    "sketches"
  ],
  "title": "ProfileFileInspectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path? | text?: a DXF drawing or SolidCraft design/part file (.dxf, .sc, .scprt, .scasm, .solidcraft, .json); file_name?: display name when giving text; format?: dxf|solidcraft; units?: file|mm|in|cm (DXF unit mode, default file); layers?: [layer names] (DXF layer filter). Returns file_name, format, detected_unit_mm, layers, and sketches with their selectable enclosed areas (index, area, width, height, min, max, holes, depth). Does not modify the design.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "frame.profile_file.inspect",
  "label": "Inspect Profile File",
  "panel": "",
  "params": "path? | text?: a DXF drawing or SolidCraft design/part file (.dxf, .sc, .scprt, .scasm, .solidcraft, .json); file_name?: display name when giving text; format?: dxf|solidcraft; units?: file|mm|in|cm (DXF unit mode, default file); layers?: [layer names] (DXF layer filter). Returns file_name, format, detected_unit_mm, layers, and sketches with their selectable enclosed areas (index, area, width, height, min, max, holes, depth). Does not modify the design.",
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
| 0.77.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
