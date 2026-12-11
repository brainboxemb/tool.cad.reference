{
  "referenceBackend": "solidcraft",
  "referenceCategory": "pointcloud",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "pointcloud.edit",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/pointcloud.edit.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/pointcloud.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/pointcloud.edit.json)

## Input JSON Schema

Edit a point cloud: its name, whether it is drawn, the size of its points, how they are coloured and which of them are shown. A key left out keeps what the cloud has; the points themselves change only with \`units\`, which scales them, \`up\`, which turns them, and \`matrix\`, which moves them.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cloud ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The point cloud, by id or name. |  |
| ` color ` | [` CloudColor `](#input-json-schema-type-cloudcolor) \| ` null ` | No | The one colour of every point. Given on its own it colours the points with it; \`null\` means the file's colours. |  |
| ` color_by ` | [` CloudColorBy `](#input-json-schema-type-cloudcolorby) \| ` null ` | No | How the points are coloured. |  |
| ` color_range ` | [` CloudRange `](#input-json-schema-type-cloudrange) \| ` null ` | No | The range the colour ramp runs between. \`null\` works the range out. |  |
| ` filters ` | [` CloudFilters `](#input-json-schema-type-cloudfilters) | No | Which elements are shown: only what every filter keeps. \`null\` removes the cloud's filters. |  |
| ` height_range ` | [` CloudRange `](#input-json-schema-type-cloudrange) \| ` null ` | No | The same as \`color\_range\`, which is read first when both are given. |  |
| ` matrix ` | [` MoveMatrix `](#input-json-schema-type-movematrix) \| ` null ` | No | Where the cloud sits: a rigid row-major 3×4 or 4×4 matrix, as \`occurrence.move\` takes it. \`null\` leaves the placement as it is. |  |
| ` name ` | ` string \| null ` | No | Its new name. Another cloud may not already have it. | default: ` null ` |
| ` point_size ` | [` CloudPointSize `](#input-json-schema-type-cloudpointsize) \| ` null ` | No | The size of a point on screen, in pixels. |  |
| ` tolerance ` | [` MatrixTolerance `](#input-json-schema-type-matrixtolerance) \| ` null ` | No | With \`matrix\`: the largest accepted \|RᵀR − I\| per entry. Default: 1e-9. Read only with it. |  |
| ` units ` | [` CloudUnits `](#input-json-schema-type-cloudunits) \| ` null ` | No | The file's length unit: the points are scaled from the unit they were read as to this one. |  |
| ` up ` | [` CloudUp `](#input-json-schema-type-cloudup) \| ` null ` | No | The file's up axis: the points are turned from the axis they were read with to this one, in the cloud's own frame, so its placement is kept. |  |
| ` visible ` | ` boolean \| null ` | No | Whether it is drawn. | default: ` null ` |


### Structure: ` color `

- ` anyOf 1 ` — [` CloudColor `](#input-json-schema-type-cloudcolor)
- ` anyOf 2 ` — ` null `

### Structure: ` color_by `

- ` anyOf 1 ` — [` CloudColorBy `](#input-json-schema-type-cloudcolorby)
- ` anyOf 2 ` — ` null `

### Structure: ` color_range `

- ` anyOf 1 ` — [` CloudRange `](#input-json-schema-type-cloudrange)
- ` anyOf 2 ` — ` null `

### Structure: ` height_range `

- ` anyOf 1 ` — [` CloudRange `](#input-json-schema-type-cloudrange)
- ` anyOf 2 ` — ` null `

### Structure: ` matrix `

- ` anyOf 1 ` — [` MoveMatrix `](#input-json-schema-type-movematrix)
- ` anyOf 2 ` — ` null `

### Structure: ` point_size `

- ` anyOf 1 ` — [` CloudPointSize `](#input-json-schema-type-cloudpointsize)
- ` anyOf 2 ` — ` null `

### Structure: ` tolerance `

- ` anyOf 1 ` — [` MatrixTolerance `](#input-json-schema-type-matrixtolerance)
- ` anyOf 2 ` — ` null `

### Structure: ` units `

- ` anyOf 1 ` — [` CloudUnits `](#input-json-schema-type-cloudunits)
- ` anyOf 2 ` — ` null `

### Structure: ` up `

- ` anyOf 1 ` — [` CloudUp `](#input-json-schema-type-cloudup)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type CloudColor

` array ` of (` number `)

A colour as \[r, g, b\], each from 0 to 1. minItems: ` 3 `; maxItems: ` 3 `

- ` Array item ` — ` number `: minimum: ` 0 `; maximum: ` 1 `

#### Input JSON Schema type CloudColorBy

` string `

\`file\` (the file's colours), \`single\` (one colour), \`height\` (a ramp by height, blue low to red high) or a property's name (a ramp over its values, or a palette for whole numbers). Any other text is a property's name; the cloud must have it.


#### Input JSON Schema type CloudFilters

` array ` of ([` PointCloudFilter `](#input-json-schema-type-pointcloudfilter)) \| ` null `

At most 8 filters, each \{property, range: \[low, high\]\} (both ends included) or \{property, values: \[whole numbers\]\} for a property with named values, at most 256 of them. The cloud must have the property. \`null\` means no filters.

- ` anyOf 1 ` — ` array ` of ([` PointCloudFilter `](#input-json-schema-type-pointcloudfilter)): maxItems: ` 8 `
    - ` Array item ` — [` PointCloudFilter `](#input-json-schema-type-pointcloudfilter)
- ` anyOf 2 ` — ` null `

#### Input JSON Schema type CloudPointSize

` number `

A point's size on screen, in pixels. minimum: ` 0.5 `; maximum: ` 16.0 `


#### Input JSON Schema type CloudRange

` array ` of (` number `)

A range as \[low, high\], lowest first, each end a finite coordinate within 1e9. minItems: ` 2 `; maxItems: ` 2 `

- ` Array item ` — ` number `

#### Input JSON Schema type CloudUnits

` string `

The file's length unit. Matching ignores case. enum: ` ["mm", "cm", "m", "in", "ft"] `


#### Input JSON Schema type CloudUp

` "z" ` \| ` "y" `

The up axis of a point cloud file.

- ` oneOf 1 ` — ` "z" `: Z up, as the design is.
- ` oneOf 2 ` — ` "y" `: Y up, as many scanners and phone scanning apps write.

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type MatrixTolerance

` number `

A number above 0 and at most 0.001. maximum: ` 0.001 `; exclusiveMinimum: ` 0 `


#### Input JSON Schema type MoveMatrix

` array ` of (` number `) \| ` array ` of (` number `) \| ` array ` of (` array ` of (` number `))

A rigid move as a row-major 3x4 (12 numbers) or 4x4 (16 numbers) matrix, flat or as 3 or 4 rows of 4.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 12 `; maxItems: ` 12 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` array ` of (` number `): minItems: ` 16 `; maxItems: ` 16 `
    - ` Array item ` — ` number `
- ` anyOf 3 ` — ` array ` of (` array ` of (` number `)): minItems: ` 3 `; maxItems: ` 4 `
    - ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` number `

#### Input JSON Schema type PointCloudFilter

` object ` \| ` object `

A filter on one of a point cloud's properties.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` property ` | ` string ` | Yes | The property it filters. |  |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "CloudColor": {
      "description": "A colour as [r, g, b], each from 0 to 1.",
      "items": {
        "maximum": 1,
        "minimum": 0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "CloudColorBy": {
      "description": "`file` (the file's colours), `single` (one colour), `height` (a ramp by height, blue low to red high) or a property's name (a ramp over its values, or a palette for whole numbers). Any other text is a property's name; the cloud must have it.",
      "type": "string"
    },
    "CloudFilters": {
      "anyOf": [
        {
          "items": {
            "$ref": "#/$defs/PointCloudFilter"
          },
          "maxItems": 8,
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "description": "At most 8 filters, each {property, range: [low, high]} (both ends included) or {property, values: [whole numbers]} for a property with named values, at most 256 of them. The cloud must have the property. `null` means no filters."
    },
    "CloudPointSize": {
      "description": "A point's size on screen, in pixels.",
      "maximum": 16.0,
      "minimum": 0.5,
      "type": "number"
    },
    "CloudRange": {
      "description": "A range as [low, high], lowest first, each end a finite coordinate within 1e9.",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "CloudUnits": {
      "description": "The file's length unit. Matching ignores case.",
      "enum": [
        "mm",
        "cm",
        "m",
        "in",
        "ft"
      ],
      "type": "string"
    },
    "CloudUp": {
      "description": "The up axis of a point cloud file.",
      "oneOf": [
        {
          "const": "z",
          "description": "Z up, as the design is.",
          "type": "string"
        },
        {
          "const": "y",
          "description": "Y up, as many scanners and phone scanning apps write.",
          "type": "string"
        }
      ]
    },
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "MatrixTolerance": {
      "description": "A number above 0 and at most 0.001.",
      "exclusiveMinimum": 0,
      "maximum": 0.001,
      "type": "number"
    },
    "MoveMatrix": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 12,
          "minItems": 12,
          "type": "array"
        },
        {
          "items": {
            "type": "number"
          },
          "maxItems": 16,
          "minItems": 16,
          "type": "array"
        },
        {
          "items": {
            "items": {
              "type": "number"
            },
            "maxItems": 4,
            "minItems": 4,
            "type": "array"
          },
          "maxItems": 4,
          "minItems": 3,
          "type": "array"
        }
      ],
      "description": "A rigid move as a row-major 3x4 (12 numbers) or 4x4 (16 numbers) matrix, flat or as 3 or 4 rows of 4."
    },
    "PointCloudFilter": {
      "anyOf": [
        {
          "description": "Whose value lies in the range, both ends included.",
          "properties": {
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
        "property": {
          "description": "The property it filters.",
          "type": "string"
        }
      },
      "required": [
        "property"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Edit a point cloud: its name, whether it is drawn, the size of its points, how they are\ncoloured and which of them are shown. A key left out keeps what the cloud has; the points\nthemselves change only with `units`, which scales them, `up`, which turns them, and `matrix`,\nwhich moves them.",
  "properties": {
    "cloud": {
      "$ref": "#/$defs/IdOrName",
      "description": "The point cloud, by id or name."
    },
    "color": {
      "anyOf": [
        {
          "$ref": "#/$defs/CloudColor"
        },
        {
          "type": "null"
        }
      ],
      "description": "The one colour of every point. Given on its own it colours the points with it; `null`\nmeans the file's colours."
    },
    "color_by": {
      "anyOf": [
        {
          "$ref": "#/$defs/CloudColorBy"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the points are coloured."
    },
    "color_range": {
      "anyOf": [
        {
          "$ref": "#/$defs/CloudRange"
        },
        {
          "type": "null"
        }
      ],
      "description": "The range the colour ramp runs between. `null` works the range out."
    },
    "filters": {
      "$ref": "#/$defs/CloudFilters",
      "description": "Which elements are shown: only what every filter keeps. `null` removes the cloud's filters."
    },
    "height_range": {
      "anyOf": [
        {
          "$ref": "#/$defs/CloudRange"
        },
        {
          "type": "null"
        }
      ],
      "description": "The same as `color_range`, which is read first when both are given."
    },
    "matrix": {
      "anyOf": [
        {
          "$ref": "#/$defs/MoveMatrix"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where the cloud sits: a rigid row-major 3×4 or 4×4 matrix, as `occurrence.move` takes it.\n`null` leaves the placement as it is."
    },
    "name": {
      "default": null,
      "description": "Its new name. Another cloud may not already have it.",
      "type": [
        "string",
        "null"
      ]
    },
    "point_size": {
      "anyOf": [
        {
          "$ref": "#/$defs/CloudPointSize"
        },
        {
          "type": "null"
        }
      ],
      "description": "The size of a point on screen, in pixels."
    },
    "tolerance": {
      "anyOf": [
        {
          "$ref": "#/$defs/MatrixTolerance"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `matrix`: the largest accepted |RᵀR − I| per entry. Default: 1e-9. Read only with it."
    },
    "units": {
      "anyOf": [
        {
          "$ref": "#/$defs/CloudUnits"
        },
        {
          "type": "null"
        }
      ],
      "description": "The file's length unit: the points are scaled from the unit they were read as to this one."
    },
    "up": {
      "anyOf": [
        {
          "$ref": "#/$defs/CloudUp"
        },
        {
          "type": "null"
        }
      ],
      "description": "The file's up axis: the points are turned from the axis they were read with to this one,\nin the cloud's own frame, so its placement is kept."
    },
    "visible": {
      "default": null,
      "description": "Whether it is drawn.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "cloud"
  ],
  "title": "PointCloudEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`pointcloud.edit\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cloud ` | ` integer ` | Yes | The cloud that was edited, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `pointcloud.edit` returns.",
  "properties": {
    "cloud": {
      "description": "The cloud that was edited, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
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
    "cloud"
  ],
  "title": "PointCloudEditResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
cloud: id or name; name?; visible?; point_size?: pixels (0.5…16); color_by?: file|single|height or a property's name (the file's colours, the default; one colour; a ramp by height, blue low to red high; or by any property of the file, a ramp over its values or a palette for whole numbers); color?: [r, g, b] 0…1 (the single colour; given alone it sets color_by single, null sets color_by file); color_range?: [low, high] the ramp runs between (design Z in mm by height), or null for the automatic range (by height all but the lowest and highest 2 % of the points; by a property the values it takes over what the filters keep); height_range?: the same as color_range; units?: mm|cm|m|in|ft (the file's length unit: the points are scaled from the unit they came in as); up?: z|y (the file's up axis: the points are turned from the one they came in with, in the cloud's own frame, so its placement is kept); matrix?: [12 or 16 numbers] (where the cloud sits: a rigid row-major 3x4 or 4x4 matrix, as occurrence.move takes it); tolerance?; filters?: [{property, range: [low, high]} or {property, values: [whole numbers]} for a property with named values], or null (only what every filter keeps is shown) → cloud
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "pointcloud.edit",
  "label": "Edit Point Cloud",
  "panel": "",
  "params": "cloud: id or name; name?; visible?; point_size?: pixels (0.5…16); color_by?: file|single|height or a property's name (the file's colours, the default; one colour; a ramp by height, blue low to red high; or by any property of the file, a ramp over its values or a palette for whole numbers); color?: [r, g, b] 0…1 (the single colour; given alone it sets color_by single, null sets color_by file); color_range?: [low, high] the ramp runs between (design Z in mm by height), or null for the automatic range (by height all but the lowest and highest 2 % of the points; by a property the values it takes over what the filters keep); height_range?: the same as color_range; units?: mm|cm|m|in|ft (the file's length unit: the points are scaled from the unit they came in as); up?: z|y (the file's up axis: the points are turned from the one they came in with, in the cloud's own frame, so its placement is kept); matrix?: [12 or 16 numbers] (where the cloud sits: a rigid row-major 3x4 or 4x4 matrix, as occurrence.move takes it); tolerance?; filters?: [{property, range: [low, high]} or {property, values: [whole numbers]} for a property with named values], or null (only what every filter keeps is shown) → cloud",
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
| [0.57.0](../../0.57.0/commands/pointcloud.edit.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/pointcloud.edit.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/pointcloud.edit.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/pointcloud.edit.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/pointcloud.edit.md) | metadata changed | input: modified |
| [0.50.0](../../0.50.0/commands/pointcloud.edit.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/pointcloud.edit.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/pointcloud.edit.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/pointcloud.edit.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/pointcloud.edit.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/pointcloud.edit.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
