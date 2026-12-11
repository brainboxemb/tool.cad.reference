{
  "referenceBackend": "solidcraft",
  "referenceCategory": "pointcloud",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "pointcloud.insert",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/pointcloud.insert.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/pointcloud.insert.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/pointcloud.insert.json)

## Input JSON Schema

Insert a point cloud: the points of a \`.ply\`, \`.pcd\`, \`.e57\`, \`.xyz\`, \`.pts\` or \`.asc\` file join the design as a reference to model from. They are drawn as points and never become a body; a PLY's red, green and blue, a PCD's packed \`rgb\` or an E57 file's colours become the cloud's colours, the other properties of a PLY or PCD and an E57 file's intensity can colour and filter the points, every scan of an E57 file is read and moved by its pose, and a PLY's edge and face elements become segments and triangles.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | [` OpenPath `](#input-json-schema-type-openpath) | Yes | The file to read: a \`.ply\`, \`.pcd\`, \`.e57\`, \`.xyz\`, \`.pts\` or \`.asc\` file. Any other file is refused. |  |
| ` center ` | ` boolean \| null ` | No | \`true\` moves the cloud so the middle of its base sits at the origin. Default: false. | default: ` null ` |
| ` color ` | [` CloudColor `](#input-json-schema-type-cloudcolor) \| ` null ` | No | The one colour of every point. Given on its own it colours the points with it; \`null\` means the file's colours. |  |
| ` color_by ` | [` CloudColorBy `](#input-json-schema-type-cloudcolorby) \| ` null ` | No | How the points are coloured. Default: the file's colours. |  |
| ` color_range ` | [` CloudRange `](#input-json-schema-type-cloudrange) \| ` null ` | No | The range the colour ramp runs between. \`null\` works the range out. |  |
| ` filters ` | [` CloudFilters `](#input-json-schema-type-cloudfilters) | No | Which elements are shown: only what every filter keeps. \`null\` means no filters. |  |
| ` height_range ` | [` CloudRange `](#input-json-schema-type-cloudrange) \| ` null ` | No | The same as \`color\_range\`, which is read first when both are given. |  |
| ` max_points ` | [` MaxPoints `](#input-json-schema-type-maxpoints) \| ` null ` | No | The most points kept; a file with more is thinned evenly. Default: 5000000. |  |
| ` name ` | ` string \| null ` | No | The cloud's name in the design. Default: the file's name without its extension, with \` (2)\` and so on added when another cloud already has that name. | default: ` null ` |
| ` point_size ` | [` CloudPointSize `](#input-json-schema-type-cloudpointsize) \| ` null ` | No | The size of a point on screen, in pixels. Default: 2. |  |
| ` units ` | [` CloudUnits `](#input-json-schema-type-cloudunits) \| ` null ` | No | The file's length unit: the points are scaled from the unit they came in as to mm. Default: mm, and m for an E57 file (the format is always in metres). |  |
| ` up ` | [` CloudUp `](#input-json-schema-type-cloudup) \| ` null ` | No | The file's up axis: \`y\` turns the points a quarter turn about X so the file's Y is the design's Z, for a scan written with Y up. Default: z (the points as the file has them). |  |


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

### Structure: ` max_points `

- ` anyOf 1 ` — [` MaxPoints `](#input-json-schema-type-maxpoints)
- ` anyOf 2 ` — ` null `

### Structure: ` point_size `

- ` anyOf 1 ` — [` CloudPointSize `](#input-json-schema-type-cloudpointsize)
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

#### Input JSON Schema type MaxPoints

` integer `

Most points kept; a larger file is thinned evenly. minimum: ` 1 `; maximum: ` 20000000 `


#### Input JSON Schema type OpenPath

` string `

A file path: text with a character that is not white space, under 4096 bytes long (the schema's maxLength counts characters). minLength: ` 1 `; maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `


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
    "MaxPoints": {
      "description": "Most points kept; a larger file is thinned evenly.",
      "maximum": 20000000,
      "minimum": 1,
      "type": "integer"
    },
    "OpenPath": {
      "description": "A file path: text with a character that is not white space, under 4096 bytes long (the schema's maxLength counts characters).",
      "maxLength": 4095,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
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
  "description": "Insert a point cloud: the points of a `.ply`, `.pcd`, `.e57`, `.xyz`, `.pts` or `.asc` file\njoin the design as a reference to model from. They are drawn as points and never become a body;\na PLY's red, green and blue, a PCD's packed `rgb` or an E57 file's colours become the cloud's\ncolours, the other properties of a PLY or PCD and an E57 file's intensity can colour and filter\nthe points, every scan of an E57 file is read and moved by its pose, and a PLY's edge and face\nelements become segments and triangles.",
  "properties": {
    "center": {
      "default": null,
      "description": "`true` moves the cloud so the middle of its base sits at the origin. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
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
      "description": "How the points are coloured. Default: the file's colours."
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
      "description": "Which elements are shown: only what every filter keeps. `null` means no filters."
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
    "max_points": {
      "anyOf": [
        {
          "$ref": "#/$defs/MaxPoints"
        },
        {
          "type": "null"
        }
      ],
      "description": "The most points kept; a file with more is thinned evenly. Default: 5000000."
    },
    "name": {
      "default": null,
      "description": "The cloud's name in the design. Default: the file's name without its extension, with\n` (2)` and so on added when another cloud already has that name.",
      "type": [
        "string",
        "null"
      ]
    },
    "path": {
      "$ref": "#/$defs/OpenPath",
      "description": "The file to read: a `.ply`, `.pcd`, `.e57`, `.xyz`, `.pts` or `.asc` file. Any other file\nis refused."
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
      "description": "The size of a point on screen, in pixels. Default: 2."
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
      "description": "The file's length unit: the points are scaled from the unit they came in as to mm.\nDefault: mm, and m for an E57 file (the format is always in metres)."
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
      "description": "The file's up axis: `y` turns the points a quarter turn about X so the file's Y is the\ndesign's Z, for a scan written with Y up. Default: z (the points as the file has them)."
    }
  },
  "required": [
    "path"
  ],
  "title": "PointCloudInsertParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`pointcloud.insert\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bounds ` | ` array \| null ` | Yes | The box round the cloud in the design, \`\[\[x, y, z\], \[x, y, z\]\]\` in mm; null for no points. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` cloud ` | ` integer ` | Yes | The cloud's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name in the design. |  |
| ` points ` | ` integer ` | Yes | How many points it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` segments ` | ` integer ` | Yes | How many segments it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` source_points ` | ` integer ` | Yes | How many points the file had (more than \`points\` when the cloud was thinned coming in). | minimum: ` 0 `; format: ` "uint64" ` |
| ` triangles ` | ` integer ` | Yes | How many triangles it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` warnings ` | ` array ` of (` string `) | Yes | What could not be read from the file, or was thinned out of it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bounds `

- ` Array item ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `pointcloud.insert` returns.",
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
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "Its name in the design.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "points": {
      "description": "How many points it has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "segments": {
      "description": "How many segments it has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    "warnings": {
      "description": "What could not be read from the file, or was thinned out of it.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cloud",
    "name",
    "points",
    "segments",
    "triangles",
    "source_points",
    "bounds",
    "warnings"
  ],
  "title": "PointCloudInsertResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: .ply, .pcd, .e57, .xyz, .pts or .asc file (its points join the design as a point cloud: drawn as points, never a body; a PLY's red, green and blue, a PCD's packed rgb or an E57's colours are its colours, the other properties of a PLY or PCD and an E57's intensity can colour and filter it; every scan of an E57 file is read, each moved by its pose; a PLY's edge and face elements become segments and triangles, a segment with width and height properties drawn as a bead) → cloud, name, points, segments, triangles, source_points, bounds, warnings; name?; units?: mm|cm|m|in|ft (the file's length unit, default mm, m for an E57 file); up?: z|y (the file's up axis, default z; y turns the points a quarter turn about X so a scan written with Y up stands on the design's Z); max_points?: most points kept (default 5000000, at most 20000000; a larger file is thinned evenly); center?: bool (move the cloud so the middle of its base sits at the origin); point_size?: pixels (0.5…16, default 2); color_by?: file|single|height or a property's name (the file's colours, the default; one colour; a ramp by height, blue low to red high; or by any property of the file, a ramp over its values or a palette for whole numbers); color?: [r, g, b] 0…1 (the single colour; given alone it sets color_by single, null sets color_by file); color_range?: [low, high] the ramp runs between (design Z in mm by height), or null for the automatic range (by height all but the lowest and highest 2 % of the points; by a property the values it takes over what the filters keep); height_range?: the same as color_range; filters?: [{property, range: [low, high]} or {property, values: [whole numbers]} for a property with named values], or null (only what every filter keeps is shown)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "pointcloud.insert",
  "label": "Insert Point Cloud",
  "panel": "INSERT",
  "params": "path: .ply, .pcd, .e57, .xyz, .pts or .asc file (its points join the design as a point cloud: drawn as points, never a body; a PLY's red, green and blue, a PCD's packed rgb or an E57's colours are its colours, the other properties of a PLY or PCD and an E57's intensity can colour and filter it; every scan of an E57 file is read, each moved by its pose; a PLY's edge and face elements become segments and triangles, a segment with width and height properties drawn as a bead) → cloud, name, points, segments, triangles, source_points, bounds, warnings; name?; units?: mm|cm|m|in|ft (the file's length unit, default mm, m for an E57 file); up?: z|y (the file's up axis, default z; y turns the points a quarter turn about X so a scan written with Y up stands on the design's Z); max_points?: most points kept (default 5000000, at most 20000000; a larger file is thinned evenly); center?: bool (move the cloud so the middle of its base sits at the origin); point_size?: pixels (0.5…16, default 2); color_by?: file|single|height or a property's name (the file's colours, the default; one colour; a ramp by height, blue low to red high; or by any property of the file, a ramp over its values or a palette for whole numbers); color?: [r, g, b] 0…1 (the single colour; given alone it sets color_by single, null sets color_by file); color_range?: [low, high] the ramp runs between (design Z in mm by height), or null for the automatic range (by height all but the lowest and highest 2 % of the points; by a property the values it takes over what the filters keep); height_range?: the same as color_range; filters?: [{property, range: [low, high]} or {property, values: [whole numbers]} for a property with named values], or null (only what every filter keeps is shown)",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/pointcloud.insert.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/pointcloud.insert.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/pointcloud.insert.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/pointcloud.insert.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/pointcloud.insert.md) | metadata changed | input: modified |
| [0.50.0](../../0.50.0/commands/pointcloud.insert.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/pointcloud.insert.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/pointcloud.insert.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/pointcloud.insert.md) | metadata changed | input: modified |
| [0.43.0](../../0.43.0/commands/pointcloud.insert.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/pointcloud.insert.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
