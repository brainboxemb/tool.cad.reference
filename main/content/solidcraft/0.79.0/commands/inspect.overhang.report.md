{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.overhang.report",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.overhang.report.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.overhang.report.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.overhang.report.json)

Measure Overhangs

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` number \| null ` | No | Overhang limit in degrees from vertical, 0…90 inclusive. Default 45. | minimum: ` 0.0 `; maximum: ` 90.0 `; format: ` "double" ` |
| ` angle_tolerance_deg ` | ` number \| null ` | No | Additional angle a region may reach above the limit before being measured. Default 0. | minimum: ` 0.0 `; maximum: ` 90.0 `; format: ` "double" ` |
| ` body ` | ` string \| null ` | No | Placed body name. Omit to measure all visible bodies together on one build plate. |  |
| ` direction ` | [` AxisDir `](#input-json-schema-type-axisdir) | No | Build axis or nonzero build direction. Default +Z. |  |


### Referenced types

#### Input JSON Schema type AxisDir

` string ` \| [` Direction3 `](#input-json-schema-type-direction3)

An axis: X, Y or Z (any case), or a direction \[x, y, z\] that isn't zero.

- ` anyOf 1 ` — ` string `: pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `
- ` anyOf 2 ` — [` Direction3 `](#input-json-schema-type-direction3)

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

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
    "AxisDir": {
      "anyOf": [
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "$ref": "#/$defs/Direction3"
        }
      ],
      "description": "An axis: X, Y or Z (any case), or a direction [x, y, z] that isn't zero."
    },
    "Direction3": {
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
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "angle": {
      "description": "Overhang limit in degrees from vertical, 0…90 inclusive. Default 45.",
      "format": "double",
      "maximum": 90.0,
      "minimum": 0.0,
      "type": [
        "number",
        "null"
      ]
    },
    "angle_tolerance_deg": {
      "description": "Additional angle a region may reach above the limit before being measured. Default 0.",
      "format": "double",
      "maximum": 90.0,
      "minimum": 0.0,
      "type": [
        "number",
        "null"
      ]
    },
    "body": {
      "description": "Placed body name. Omit to measure all visible bodies together on one build plate.",
      "type": [
        "string",
        "null"
      ]
    },
    "direction": {
      "$ref": "#/$defs/AxisDir",
      "description": "Build axis or nonzero build direction. Default +Z."
    }
  },
  "title": "OverhangReportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The overhanging regions of the measured bodies, estimated from their trimmed B-rep faces.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_deg ` | ` number ` | Yes |  | format: ` "double" ` |
| ` angle_tolerance_deg ` | ` number ` | Yes |  | format: ` "double" ` |
| ` complete ` | ` boolean ` | Yes | Whether all requested geometry was checked. |  |
| ` direction ` | ` array ` of (` number `) | Yes | The unit build direction in world coordinates. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` effective_angle_deg ` | ` number ` | Yes | The limit plus the tolerance, capped at 90°. A face exactly at this angle passes. | format: ` "double" ` |
| ` face_count ` | ` integer ` | Yes | Number of measured faces with a positive overhanging area. | minimum: ` 0 `; format: ` "uint" ` |
| ` faces ` | ` array ` of ([` OverhangFace `](#output-json-schema-type-overhangface)) | Yes |  |  |
| ` lowest_point_mm ` | ` array \| null ` | Yes | Estimated lowest point along the build direction, in world mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` plate_level_mm ` | ` number \| null ` | Yes | The lowest body point projected along the build direction from the world origin. | format: ` "double" ` |
| ` steepest_angle_deg ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` steepest_point_mm ` | ` array \| null ` | Yes | Estimated point of the steepest overhang, in world mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` total_area_mm2 ` | ` number ` | Yes | Sum of the measured face areas. When incomplete, it describes only the measured faces. | format: ` "double" ` |
| ` unchecked ` | ` array ` of ([` UncheckedOverhang `](#output-json-schema-type-uncheckedoverhang)) | Yes | Bodies or faces that could not be measured, with the reason. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` direction `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` faces `

- ` Array item ` — [` OverhangFace `](#output-json-schema-type-overhangface)

### Structure: ` lowest_point_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` steepest_point_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` unchecked `

- ` Array item ` — [` UncheckedOverhang `](#output-json-schema-type-uncheckedoverhang)

### Referenced types

#### Output JSON Schema type OverhangFace

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number ` | Yes | Area of this face past the angle limit, in mm². | format: ` "double" ` |
| ` body ` | ` string ` | Yes | The placed body name. |  |
| ` face ` | ` integer ` | Yes | Zero-based B-rep face index of this revision, as in \`model.faces\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` lowest_point_mm ` | ` array ` of (` number `) | Yes | Estimated lowest point along the build direction, in world mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` steepest_angle_deg ` | ` number ` | Yes | The steepest angle measured on this overhang in degrees from vertical. | format: ` "double" ` |
| ` steepest_point_mm ` | ` array ` of (` number `) | Yes | Estimated point of the steepest overhang, in world mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type UncheckedOverhang

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` face ` | ` integer \| null ` | Yes | The face index, or null if the whole body could not be measured. | minimum: ` 0 `; format: ` "uint" ` |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "OverhangFace": {
      "properties": {
        "area_mm2": {
          "description": "Area of this face past the angle limit, in mm².",
          "format": "double",
          "type": "number"
        },
        "body": {
          "description": "The placed body name.",
          "type": "string"
        },
        "face": {
          "description": "Zero-based B-rep face index of this revision, as in `model.faces`.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "lowest_point_mm": {
          "description": "Estimated lowest point along the build direction, in world mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "steepest_angle_deg": {
          "description": "The steepest angle measured on this overhang in degrees from vertical.",
          "format": "double",
          "type": "number"
        },
        "steepest_point_mm": {
          "description": "Estimated point of the steepest overhang, in world mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "body",
        "face",
        "area_mm2",
        "steepest_angle_deg",
        "steepest_point_mm",
        "lowest_point_mm"
      ],
      "type": "object"
    },
    "UncheckedOverhang": {
      "properties": {
        "body": {
          "type": "string"
        },
        "face": {
          "description": "The face index, or null if the whole body could not be measured.",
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
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "body",
        "face",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The overhanging regions of the measured bodies, estimated from their trimmed B-rep faces.",
  "properties": {
    "angle_deg": {
      "format": "double",
      "type": "number"
    },
    "angle_tolerance_deg": {
      "format": "double",
      "type": "number"
    },
    "complete": {
      "description": "Whether all requested geometry was checked.",
      "type": "boolean"
    },
    "direction": {
      "description": "The unit build direction in world coordinates.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "effective_angle_deg": {
      "description": "The limit plus the tolerance, capped at 90°. A face exactly at this angle passes.",
      "format": "double",
      "type": "number"
    },
    "face_count": {
      "description": "Number of measured faces with a positive overhanging area.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "faces": {
      "items": {
        "$ref": "#/$defs/OverhangFace"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "lowest_point_mm": {
      "description": "Estimated lowest point along the build direction, in world mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "plate_level_mm": {
      "description": "The lowest body point projected along the build direction from the world origin.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "steepest_angle_deg": {
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "steepest_point_mm": {
      "description": "Estimated point of the steepest overhang, in world mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "total_area_mm2": {
      "description": "Sum of the measured face areas. When incomplete, it describes only the measured faces.",
      "format": "double",
      "type": "number"
    },
    "unchecked": {
      "description": "Bodies or faces that could not be measured, with the reason.",
      "items": {
        "$ref": "#/$defs/UncheckedOverhang"
      },
      "type": "array"
    }
  },
  "required": [
    "direction",
    "angle_deg",
    "angle_tolerance_deg",
    "effective_angle_deg",
    "plate_level_mm",
    "total_area_mm2",
    "face_count",
    "steepest_angle_deg",
    "steepest_point_mm",
    "lowest_point_mm",
    "faces",
    "unchecked",
    "complete"
  ],
  "title": "OverhangReport",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?: a placed body name (default visible bodies); direction?: X, Y, Z or [x,y,z] (default +Z); angle?: degrees from vertical (default 45); angle_tolerance_deg?: degrees added to the limit (default 0, capped with the limit at 90). Measures overhangs above the lowest point of the chosen scope, as numerical estimates from trimmed B-rep faces. Returns the area, steepest angle and its location, and lowest location for each measured face; totals cover the measured faces. Check complete and unchecked to find geometry the report could not measure.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "inspect.overhang.report",
  "label": "Measure Overhangs",
  "panel": "",
  "params": "body?: a placed body name (default visible bodies); direction?: X, Y, Z or [x,y,z] (default +Z); angle?: degrees from vertical (default 45); angle_tolerance_deg?: degrees added to the limit (default 0, capped with the limit at 90). Measures overhangs above the lowest point of the chosen scope, as numerical estimates from trimmed B-rep faces. Returns the area, steepest angle and its location, and lowest location for each measured face; totals cover the measured faces. Check complete and unchecked to find geometry the report could not measure.",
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
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
