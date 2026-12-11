{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sheet",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sheet.measure_body",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sheet.measure_body.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sheet.measure_body.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sheet.measure_body.json)

## Input JSON Schema

Measure a body as sheet metal (#6748), as Recognize reads it. Reads only.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body to measure. |  |
| ` face ` | [` FaceRef `](#input-json-schema-type-faceref) \| ` null ` | No | A face whose side is the sheet's surface. Default: the body's largest face's side. |  |


### Structure: ` face `

- ` anyOf 1 ` — [` FaceRef `](#input-json-schema-type-faceref)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FaceRef

[` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` string `

A face: a point in mm on it (\[x, y, z\], \{"x", "y", "z"\} or \{"point": \[x, y, z\]\}), or its name as model.faces lists it (at most 512 bytes of UTF-8).

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` object `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 3 ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `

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
    "FaceRef": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "properties": {
            "point": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "point"
          ],
          "type": "object"
        },
        {
          "maxLength": 512,
          "minLength": 1,
          "type": "string"
        }
      ],
      "description": "A face: a point in mm on it ([x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}), or its name as model.faces lists it (at most 512 bytes of UTF-8)."
    },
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
  "description": "Measure a body as sheet metal (#6748), as Recognize reads it. Reads only.",
  "properties": {
    "body": {
      "description": "The body to measure.",
      "type": "string"
    },
    "face": {
      "anyOf": [
        {
          "$ref": "#/$defs/FaceRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "A face whose side is the sheet's surface. Default: the body's largest face's side."
    }
  },
  "required": [
    "body"
  ],
  "title": "MeasureBodyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A body measured as sheet metal (#6748): its own thickness, the inside radius of each bend modelled with its radius, and a point on a face of its surface side.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bend_radii_mm ` | ` array ` of (` number `) | Yes |  |  |
| ` surface ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` thickness_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` bend_radii_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` surface `

- ` Array item ` — ` number `: format: ` "double" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A body measured as sheet metal (#6748): its own thickness, the inside radius of each bend\nmodelled with its radius, and a point on a face of its surface side.",
  "properties": {
    "bend_radii_mm": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "surface": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "thickness_mm": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "thickness_mm",
    "bend_radii_mm",
    "surface"
  ],
  "title": "SheetBodyMeasure",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body; face? (as sheet.recognize) → thickness_mm (the body's own), bend_radii_mm (the inside radius of each bend modelled with its radius) and surface (a point on a face of the side that is the sheet's surface); a body of no one even thickness is refused, naming its thicknesses
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "sheet.measure_body",
  "label": "Measure Sheet Metal Body",
  "panel": "",
  "params": "body; face? (as sheet.recognize) → thickness_mm (the body's own), bend_radii_mm (the inside radius of each bend modelled with its radius) and surface (a point on a face of the side that is the sheet's surface); a body of no one even thickness is refused, naming its thicknesses",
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
| [0.57.0](../../0.57.0/commands/sheet.measure_body.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sheet.measure_body.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sheet.measure_body.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sheet.measure_body.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sheet.measure_body.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sheet.measure_body.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sheet.measure_body.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sheet.measure_body.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sheet.measure_body.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
