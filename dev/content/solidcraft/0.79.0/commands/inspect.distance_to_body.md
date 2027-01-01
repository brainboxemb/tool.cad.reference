{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.distance_to_body",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.distance_to_body.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.distance_to_body.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.distance_to_body.json)

## Input JSON Schema

Measure signed distances from world-space points to a closed, exact body.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name (1–512 UTF-8 bytes), including a placed copy's name for an occurrence. | minLength: ` 1 `; maxLength: ` 512 ` |
| ` points ` | ` array ` of ([` Point3 `](#input-json-schema-type-point3)) | Yes | One to 256 world-space points in mm. Coordinates must be finite and below 1e9 in size. | minItems: ` 1 `; maxItems: ` 256 ` |


### Structure: ` points `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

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
  "description": "Measure signed distances from world-space points to a closed, exact body.",
  "properties": {
    "body": {
      "description": "The body's name (1–512 UTF-8 bytes), including a placed copy's name for an occurrence.",
      "maxLength": 512,
      "minLength": 1,
      "type": "string"
    },
    "points": {
      "description": "One to 256 world-space points in mm. Coordinates must be finite and below 1e9 in size.",
      "items": {
        "$ref": "#/$defs/Point3"
      },
      "maxItems": 256,
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "body",
    "points"
  ],
  "title": "DistanceToBodyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Exact distances to the body's trimmed faces, in input order.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's world-space name. |  |
| ` results ` | ` array ` of ([` BodyDistance `](#output-json-schema-type-bodydistance)) | Yes | One answer per input point. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` results `

- ` Array item ` — [` BodyDistance `](#output-json-schema-type-bodydistance)

### Referenced types

#### Output JSON Schema type BodyDistance

` object `

Signed distance to the material boundary and a point attaining it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` closest ` | ` array ` of (` number `) | Yes | Closest point on the trimmed surface, in world-space mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` distance_mm ` | ` number ` | Yes | Negative in material, positive outside (including cavities), zero on the boundary at modelling tolerance. | format: ` "double" ` |
| ` face ` | ` string ` | Yes | Persistent name from model.faces of a face containing the closest point. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BodyDistance": {
      "description": "Signed distance to the material boundary and a point attaining it.",
      "properties": {
        "closest": {
          "description": "Closest point on the trimmed surface, in world-space mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "distance_mm": {
          "description": "Negative in material, positive outside (including cavities), zero on the boundary at modelling tolerance.",
          "format": "double",
          "type": "number"
        },
        "face": {
          "description": "Persistent name from model.faces of a face containing the closest point.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "distance_mm",
        "closest",
        "face"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Exact distances to the body's trimmed faces, in input order.",
  "properties": {
    "body": {
      "description": "The body's world-space name.",
      "type": "string"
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
    "results": {
      "description": "One answer per input point.",
      "items": {
        "$ref": "#/$defs/BodyDistance"
      },
      "type": "array"
    }
  },
  "required": [
    "body",
    "results"
  ],
  "title": "DistanceToBodyResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: name of a closed exact body; points: 1–256 world-space [x,y,z] in mm → results in input order: {distance_mm (negative inside material, zero on the boundary at modelling tolerance, positive outside), closest (world-space point on the trimmed surface), face (persistent name from model.faces)}
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "inspect.distance_to_body",
  "label": "Distance to Body",
  "panel": "",
  "params": "body: name of a closed exact body; points: 1–256 world-space [x,y,z] in mm → results in input order: {distance_mm (negative inside material, zero on the boundary at modelling tolerance, positive outside), closest (world-space point on the trimmed surface), face (persistent name from model.faces)}",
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
