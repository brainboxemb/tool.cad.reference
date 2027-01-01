{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.classify_points",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.classify_points.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.classify_points.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.classify_points.json)

## Input JSON Schema

Classify world-space points against an exact body. In the interior of a face the gap may reach the sum of the body and face tolerances (0.00002 mm if each is 0.00001 mm). At a vertex the combined body and vertex tolerances apply separately along each axis.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name (1–512 UTF-8 bytes), including a placed copy's name for an occurrence. | minLength: ` 1 `; maxLength: ` 512 ` |
| ` points ` | ` array ` of ([` Point3 `](#input-json-schema-type-point3)) | Yes | One to 256 world-space points in mm. Coordinates must be finite and below 1e9 in size. | minItems: ` 1 `; maxItems: ` 256 ` |
| ` face ` | [` FaceRef `](#input-json-schema-type-faceref) | No | A face name from model.faces or a point on the face, in world coordinates. Default: the first face in model.faces order containing each boundary point. Selects the normal's face for every \`on\` point; inside/outside classes remain body-wide. |  |


### Structure: ` points `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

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
  "description": "Classify world-space points against an exact body. In the interior of a face the gap may\nreach the sum of the body and face tolerances (0.00002 mm if each is 0.00001 mm).\nAt a vertex the combined body and vertex tolerances apply separately along each axis.",
  "properties": {
    "body": {
      "description": "The body's name (1–512 UTF-8 bytes), including a placed copy's name for an occurrence.",
      "maxLength": 512,
      "minLength": 1,
      "type": "string"
    },
    "face": {
      "$ref": "#/$defs/FaceRef",
      "description": "A face name from model.faces or a point on the face, in world coordinates.\nDefault: the first face in model.faces order containing each boundary point.\nSelects the normal's face for every `on` point; inside/outside classes remain body-wide."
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
  "title": "ClassifyPointsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Exact point classes, in input order.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's world-space name. |  |
| ` results ` | ` array ` of ([` ClassifiedPoint `](#output-json-schema-type-classifiedpoint)) | Yes | One answer per input point. A cavity is outside the material. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` results `

- ` Array item ` — [` ClassifiedPoint `](#output-json-schema-type-classifiedpoint)

### Referenced types

#### Output JSON Schema type ClassifiedPoint

` object ` \| ` object ` \| ` object `

A point's relation to material, with the named face and outward unit normal on its boundary.

- ` oneOf 1 ` — ` object `: In the body's material.
    - ` class ` — ` "inside" ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 2 ` — ` object `: Outside the body or in a hole or cavity.
    - ` class ` — ` "outside" ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 3 ` — ` object `: On a face, edge or vertex. At a vertex the per-axis test can accept a point farther from the reported face than the combined body and face tolerances.
    - ` class ` — ` "on" ` (required in this object)
    - ` face ` — ` string ` (required in this object): Persistent face name, as model.faces lists it.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` normal ` — ` array ` of (` number `) (required in this object): Outward unit normal in world coordinates, away from material (into a hole). minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `

### Exact Output JSON Schema

```json
{
  "$defs": {
    "ClassifiedPoint": {
      "description": "A point's relation to material, with the named face and outward unit normal on its boundary.",
      "oneOf": [
        {
          "description": "In the body's material.",
          "properties": {
            "class": {
              "const": "inside",
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "class"
          ],
          "type": "object"
        },
        {
          "description": "Outside the body or in a hole or cavity.",
          "properties": {
            "class": {
              "const": "outside",
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "class"
          ],
          "type": "object"
        },
        {
          "description": "On a face, edge or vertex. At a vertex the per-axis test can accept a point farther\nfrom the reported face than the combined body and face tolerances.",
          "properties": {
            "class": {
              "const": "on",
              "type": "string"
            },
            "face": {
              "description": "Persistent face name, as model.faces lists it.",
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "normal": {
              "description": "Outward unit normal in world coordinates, away from material (into a hole).",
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
            "class",
            "face",
            "normal"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Exact point classes, in input order.",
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
      "description": "One answer per input point. A cavity is outside the material.",
      "items": {
        "$ref": "#/$defs/ClassifiedPoint"
      },
      "type": "array"
    }
  },
  "required": [
    "body",
    "results"
  ],
  "title": "ClassifyPointsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: name; points: 1–256 world-space [x,y,z] in mm; face?: face name or point on a face → results in input order: {class: inside|outside|on}. Boundary results include face (persistent name) and normal (outward unit vector). Exact trimmed geometry. In a face interior the gap may reach the sum of the body and face tolerances (0.00002 mm if each is 0.00001 mm). At a vertex the sum of the body and vertex tolerances applies per axis. At shared edges/vertices, face selects the normal, otherwise the first containing face in model.faces order. Mesh bodies refused
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "inspect.classify_points",
  "label": "Classify Points",
  "panel": "",
  "params": "body: name; points: 1–256 world-space [x,y,z] in mm; face?: face name or point on a face → results in input order: {class: inside|outside|on}. Boundary results include face (persistent name) and normal (outward unit vector). Exact trimmed geometry. In a face interior the gap may reach the sum of the body and face tolerances (0.00002 mm if each is 0.00001 mm). At a vertex the sum of the body and vertex tolerances applies per axis. At shared edges/vertices, face selects the normal, otherwise the first containing face in model.faces order. Mesh bodies refused",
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
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
