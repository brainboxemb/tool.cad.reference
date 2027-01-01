{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "surface.tspline.weight_range",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/surface.tspline.weight_range.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/surface.tspline.weight_range.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/surface.tspline.weight_range.json)

## Input JSON Schema

Read the factors control points' weights of a T-spline Surface may be scaled by.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The T-spline Surface feature, by id or name. |  |
| ` points ` | ` array ` of ([` Point3 `](#input-json-schema-type-point3)) | Yes | The control points, each picked by a world point: the control point nearest it. | minItems: ` 1 `; maxItems: ` 16384 ` |


### Structure: ` points `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

### Referenced types

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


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
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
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
  "description": "Read the factors control points' weights of a T-spline Surface may be scaled by.",
  "properties": {
    "feature": {
      "$ref": "#/$defs/IdOrName",
      "description": "The T-spline Surface feature, by id or name."
    },
    "points": {
      "description": "The control points, each picked by a world point: the control point nearest it.",
      "items": {
        "$ref": "#/$defs/Point3"
      },
      "maxItems": 16384,
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "feature",
    "points"
  ],
  "title": "WeightRangeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The factors picked control points' weights may be scaled by (\`surface.tspline.weight\`'s \`by\`): every factor from \`min\` to \`max\` keeps every weight within 1/8 to 8, the hidden frame points' included, and the cage well formed. \`min\` is at most 1 and \`max\` at least 1.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` number ` | Yes | The largest factor. | format: ` "double" ` |
| ` min ` | ` number ` | Yes | The smallest factor. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The factors picked control points' weights may be scaled by (`surface.tspline.weight`'s `by`):\nevery factor from `min` to `max` keeps every weight within 1/8 to 8, the hidden frame points'\nincluded, and the cage well formed. `min` is at most 1 and `max` at least 1.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "max": {
      "description": "The largest factor.",
      "format": "double",
      "type": "number"
    },
    "min": {
      "description": "The smallest factor.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "min",
    "max"
  ],
  "title": "TsplineWeightRange",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name of a T-spline Surface; points: [[x,y,z]] world points, each picking the control point nearest it (not one an attached side locks). Returns {min, max}: the factors surface.tspline.weight's `by` may scale those points' weights by, every weight staying within 1/8 to 8 and the cage well formed (exact to rounding).
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline.weight_range",
  "label": "Read T-spline Weight Range",
  "panel": "",
  "params": "feature: id|name of a T-spline Surface; points: [[x,y,z]] world points, each picking the control point nearest it (not one an attached side locks). Returns {min, max}: the factors surface.tspline.weight's `by` may scale those points' weights by, every weight staying within 1/8 to 8 and the cage well formed (exact to rounding).",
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
