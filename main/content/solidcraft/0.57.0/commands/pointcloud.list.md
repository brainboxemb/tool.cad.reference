{
  "referenceBackend": "solidcraft",
  "referenceCategory": "pointcloud",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "pointcloud.list",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/pointcloud.list.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/pointcloud.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/pointcloud.list.json)

## Input JSON Schema

\`pointcloud.list\` takes no parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`pointcloud.list` takes no parameters.",
  "title": "PointCloudListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`pointcloud.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clouds ` | ` array ` of ([` PointCloudInfo `](#output-json-schema-type-pointcloudinfo)) | Yes | Every point cloud in the design. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` clouds `

- ` Array item ` — [` PointCloudInfo `](#output-json-schema-type-pointcloudinfo)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type PointCloudFilter

` object ` \| ` object `

A filter on one of a point cloud's properties.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` property ` | ` string ` | Yes | The property it filters. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PointCloudInfo

` object `

One point cloud, as the design keeps it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bounds ` | ` array \| null ` | Yes | The box round the cloud in the design, \`\[\[x, y, z\], \[x, y, z\]\]\` in mm; null for no points. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` cloud ` | ` integer ` | Yes | The cloud's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` color ` | ` array \| null ` | Yes | The one colour of every point, with \`color\_by: single\`; null means the plain one. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` color_by ` | ` string ` | Yes | How the points are coloured: \`file\`, \`single\`, \`height\` or a property's name. |  |
| ` color_range ` | ` array \| null ` | Yes | The colour ramp's range now, exact over what the filters keep; null when it is not a ramp. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` colored ` | ` boolean ` | Yes | Whether the file carries a colour of each point. |  |
| ` file ` | ` string ` | Yes | The file it was read from (its name only). |  |
| ` filters ` | ` array ` of ([` PointCloudFilter `](#output-json-schema-type-pointcloudfilter)) | Yes | The filters on its properties: only what every filter keeps is shown. |  |
| ` height_auto ` | ` boolean ` | Yes | Whether the ramp's range is worked out from the points. |  |
| ` height_range ` | ` array \| null ` | Yes | The ramp's own range, or the automatic one by height; null when it is worked out. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` matrix ` | ` array ` of (` number `) | Yes | Where the cloud sits: a rigid row-major 3×4 matrix, 12 numbers, row by row. |  |
| ` name ` | ` string ` | Yes | Its name in the design. |  |
| ` point_size ` | ` number ` | Yes | Size of a point on screen (pixels). | format: ` "double" ` |
| ` points ` | ` integer ` | Yes | How many points it has now. | minimum: ` 0 `; format: ` "uint" ` |
| ` properties ` | ` array ` of ([` PointCloudProperty `](#output-json-schema-type-pointcloudproperty)) | Yes | The properties the file carries, the point coordinates first. |  |
| ` segments ` | ` integer ` | Yes | How many segments it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` source ` | ` string ` | Yes | The path \`pointcloud.reload\` reads it again from; empty when the file was not kept. |  |
| ` source_points ` | ` integer ` | Yes | How many points the file had (more than \`points\` when the cloud was thinned coming in). | minimum: ` 0 `; format: ` "uint64" ` |
| ` triangles ` | ` integer ` | Yes | How many triangles it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` units ` | ` string ` | Yes | The file's length unit: \`mm\`, \`cm\`, \`m\`, \`in\` or \`ft\`. |  |
| ` up ` | ` string ` | Yes | The file's up axis the points were turned from: \`z\` or \`y\`. |  |
| ` visible ` | ` boolean ` | Yes | Whether it is drawn. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PointCloudProperty

` object `

One property a point cloud's file carries.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` integer ` | ` boolean ` | Yes | Whether its values are whole numbers, which a colour ramp takes as a palette. |  |
| ` name ` | ` string ` | Yes | Its name; \`x\`, \`y\` and \`z\` are the coordinates of each point in the design. |  |
| ` names ` | ` array \| null ` | Yes | The names of whole-number values, \`\[number, name\]\`, as the file gives them; null when it gives none. |  |
| ` span ` | ` array \| null ` | Yes | Its smallest and largest value, the coordinates in the design; null when it has no values. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "PointCloudFilter": {
      "anyOf": [
        {
          "description": "Whose value lies in the range, both ends included.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "range": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            }
          },
          "required": [
            "range"
          ],
          "type": "object"
        },
        {
          "description": "Which are one of these whole numbers, for a property with named values.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "values": {
              "items": {
                "format": "int32",
                "type": "integer"
              },
              "type": "array"
            }
          },
          "required": [
            "values"
          ],
          "type": "object"
        }
      ],
      "description": "A filter on one of a point cloud's properties.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "property": {
          "description": "The property it filters.",
          "type": "string"
        }
      },
      "required": [
        "property"
      ],
      "type": "object"
    },
    "PointCloudInfo": {
      "description": "One point cloud, as the design keeps it.",
      "properties": {
        "bounds": {
          "description": "The box round the cloud in the design, `[[x, y, z], [x, y, z]]` in mm; null for no points.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "cloud": {
          "description": "The cloud's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "color": {
          "description": "The one colour of every point, with `color_by: single`; null means the plain one.",
          "items": {
            "format": "float",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "color_by": {
          "description": "How the points are coloured: `file`, `single`, `height` or a property's name.",
          "type": "string"
        },
        "color_range": {
          "description": "The colour ramp's range now, exact over what the filters keep; null when it is not a ramp.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "colored": {
          "description": "Whether the file carries a colour of each point.",
          "type": "boolean"
        },
        "file": {
          "description": "The file it was read from (its name only).",
          "type": "string"
        },
        "filters": {
          "description": "The filters on its properties: only what every filter keeps is shown.",
          "items": {
            "$ref": "#/$defs/PointCloudFilter"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "height_auto": {
          "description": "Whether the ramp's range is worked out from the points.",
          "type": "boolean"
        },
        "height_range": {
          "description": "The ramp's own range, or the automatic one by height; null when it is worked out.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "matrix": {
          "description": "Where the cloud sits: a rigid row-major 3×4 matrix, 12 numbers, row by row.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        },
        "name": {
          "description": "Its name in the design.",
          "type": "string"
        },
        "point_size": {
          "description": "Size of a point on screen (pixels).",
          "format": "double",
          "type": "number"
        },
        "points": {
          "description": "How many points it has now.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "properties": {
          "description": "The properties the file carries, the point coordinates first.",
          "items": {
            "$ref": "#/$defs/PointCloudProperty"
          },
          "type": "array"
        },
        "segments": {
          "description": "How many segments it has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "source": {
          "description": "The path `pointcloud.reload` reads it again from; empty when the file was not kept.",
          "type": "string"
        },
        "source_points": {
          "description": "How many points the file had (more than `points` when the cloud was thinned coming in).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "triangles": {
          "description": "How many triangles it has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "units": {
          "description": "The file's length unit: `mm`, `cm`, `m`, `in` or `ft`.",
          "type": "string"
        },
        "up": {
          "description": "The file's up axis the points were turned from: `z` or `y`.",
          "type": "string"
        },
        "visible": {
          "description": "Whether it is drawn.",
          "type": "boolean"
        }
      },
      "required": [
        "cloud",
        "name",
        "file",
        "source",
        "points",
        "segments",
        "triangles",
        "source_points",
        "units",
        "up",
        "visible",
        "point_size",
        "color_by",
        "color",
        "colored",
        "properties",
        "filters",
        "color_range",
        "height_range",
        "height_auto",
        "bounds",
        "matrix"
      ],
      "type": "object"
    },
    "PointCloudProperty": {
      "description": "One property a point cloud's file carries.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "integer": {
          "description": "Whether its values are whole numbers, which a colour ramp takes as a palette.",
          "type": "boolean"
        },
        "name": {
          "description": "Its name; `x`, `y` and `z` are the coordinates of each point in the design.",
          "type": "string"
        },
        "names": {
          "description": "The names of whole-number values, `[number, name]`, as the file gives them; null when it\ngives none.",
          "items": {
            "maxItems": 2,
            "minItems": 2,
            "prefixItems": [
              {
                "format": "int32",
                "type": "integer"
              },
              {
                "type": "string"
              }
            ],
            "type": "array"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "span": {
          "description": "Its smallest and largest value, the coordinates in the design; null when it has no values.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "name",
        "integer",
        "span",
        "names"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `pointcloud.list` returns.",
  "properties": {
    "clouds": {
      "description": "Every point cloud in the design.",
      "items": {
        "$ref": "#/$defs/PointCloudInfo"
      },
      "type": "array"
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
    }
  },
  "required": [
    "clouds"
  ],
  "title": "PointCloudListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ clouds: [{cloud, name, file, source (the file's path, read again by pointcloud.reload), points, segments, triangles, source_points, units, up, visible, point_size, color_by (file, single, height or a property's name), color, colored, properties: [{name, integer, span, names}], filters, color_range (the ramp's now, exact over what the filters keep), height_range (the ramp's own range or the automatic one by height), height_auto, bounds: [[x,y,z], [x,y,z]] in the design, matrix}]
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "pointcloud.list",
  "label": "Point Clouds",
  "panel": "",
  "params": "→ clouds: [{cloud, name, file, source (the file's path, read again by pointcloud.reload), points, segments, triangles, source_points, units, up, visible, point_size, color_by (file, single, height or a property's name), color, colored, properties: [{name, integer, span, names}], filters, color_range (the ramp's now, exact over what the filters keep), height_range (the ramp's own range or the automatic one by height), height_auto, bounds: [[x,y,z], [x,y,z]] in the design, matrix}]",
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
| [0.61.0](../../0.61.0/commands/pointcloud.list.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/pointcloud.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/pointcloud.list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/pointcloud.list.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/pointcloud.list.md) | metadata changed | output: modified |
| [0.50.0](../../0.50.0/commands/pointcloud.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/pointcloud.list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/pointcloud.list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/pointcloud.list.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/pointcloud.list.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/pointcloud.list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
