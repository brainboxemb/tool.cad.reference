{
  "referenceBackend": "solidcraft",
  "referenceCategory": "model",
  "referenceKind": "command",
  "referenceVersion": "0.42.0",
  "title": "model.faces",
  "type": "reference",
  "url": "/solidcraft/0.42.0/commands/model.faces.html"
}

[Registry JSON](../../../../solidcraft/0.42.0/commands/model.faces.json) · [Exact engine.describe JSON](../../../../solidcraft/0.42.0/describe/model.faces.json)

## Input JSON Schema

List a body's edges or faces, with what picks each one.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List a body's edges or faces, with what picks each one.",
  "properties": {
    "body": {
      "description": "The body, by name.",
      "type": "string"
    }
  },
  "required": [
    "body"
  ],
  "title": "BodyListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`model.faces\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` faces ` | ` array ` of ([` ModelFace `](#output-json-schema-type-modelface)) | Yes | Its faces, in the kernel's order. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` faces `

- ` Array item ` — [` ModelFace `](#output-json-schema-type-modelface)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FaceCylinder

` object `

A cylindrical face's axis and radius.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | The axis direction, a unit vector. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes | A point on the axis. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` radius ` | ` number ` | Yes | The radius (mm). | format: ` "double" ` |


#### Output JSON Schema type ModelFace

` object `

One face of a body.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area ` | ` number ` | Yes | Its area (mm²). | format: ` "double" ` |
| ` centroid ` | ` array ` of (` number `) | Yes | Its centroid, which isn't always on the face. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` exact ` | ` boolean ` | Yes | Whether the name follows the face's exact history; \`false\` when it was worked out from the geometry, which an edit earlier in the timeline can fool. |  |
| ` index ` | ` integer ` | Yes | Its index, which changes when the body is rebuilt differently. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string \| null ` | Yes | Its name: what \`face.delete\`, \`sheet.convert\`'s \`face\`, \`solid.shell\` and others take in place of a point. \`null\` when it has none. |  |
| ` plane_normal ` | ` array \| null ` | Yes | Its outward unit normal if it is planar, else \`null\`. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` point ` | ` array \| null ` | Yes | A point on the face that picks it; \`null\` when none was found. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` cylinder ` | [` FaceCylinder `](#output-json-schema-type-facecylinder) \| ` null ` | No | For a cylindrical face: its axis and radius. |  |
| ` sheet_face ` | ` string \| null ` | No | For a folded sheet's face: \`sheet:\<body\>:\<panel\>:\<side\>\`, where the panel is \`base\` or a flange's tag \`F\<feature\>.\<k\>\` and the side is \`top\`, \`bottom\`, \`rim.\<edge\>\`, \`bend.inner\` or \`bend.outer\`. It is taken wherever a face name is, and holds while sizes change and flanges come and go. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FaceCylinder": {
      "description": "A cylindrical face's axis and radius.",
      "properties": {
        "axis": {
          "description": "The axis direction, a unit vector.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "origin": {
          "description": "A point on the axis.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "radius": {
          "description": "The radius (mm).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "origin",
        "axis",
        "radius"
      ],
      "type": "object"
    },
    "ModelFace": {
      "description": "One face of a body.",
      "properties": {
        "area": {
          "description": "Its area (mm²).",
          "format": "double",
          "type": "number"
        },
        "centroid": {
          "description": "Its centroid, which isn't always on the face.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "cylinder": {
          "anyOf": [
            {
              "$ref": "#/$defs/FaceCylinder"
            },
            {
              "type": "null"
            }
          ],
          "description": "For a cylindrical face: its axis and radius."
        },
        "exact": {
          "description": "Whether the name follows the face's exact history; `false` when it was worked out from\nthe geometry, which an edit earlier in the timeline can fool.",
          "type": "boolean"
        },
        "index": {
          "description": "Its index, which changes when the body is rebuilt differently.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name: what `face.delete`, `sheet.convert`'s `face`, `solid.shell` and others take in\nplace of a point. `null` when it has none.",
          "type": [
            "string",
            "null"
          ]
        },
        "plane_normal": {
          "description": "Its outward unit normal if it is planar, else `null`.",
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
        "point": {
          "description": "A point on the face that picks it; `null` when none was found.",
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
        "sheet_face": {
          "description": "For a folded sheet's face: `sheet:<body>:<panel>:<side>`, where the panel is `base` or a\nflange's tag `F<feature>.<k>` and the side is `top`, `bottom`, `rim.<edge>`, `bend.inner`\nor `bend.outer`. It is taken wherever a face name is, and holds while sizes change and\nflanges come and go.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "index",
        "name",
        "exact",
        "area",
        "centroid",
        "plane_normal",
        "point"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `model.faces` returns.",
  "properties": {
    "body": {
      "description": "The body's name.",
      "type": "string"
    },
    "faces": {
      "description": "Its faces, in the kernel's order.",
      "items": {
        "$ref": "#/$defs/ModelFace"
      },
      "type": "array"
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
    "body",
    "faces"
  ],
  "title": "ModelFaces",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: name → per face: index, name (what face.delete, sheet.convert `face`, solid.shell … take in place of a point), exact, area, centroid (not always on the face), plane_normal, point (a point on the face that picks it), cylinder? ({origin, axis, radius} of a cylindrical face), sheet_face? (a folded sheet's face: `sheet:<body>:<panel>:<side>`, panel base or a flange's tag F<feature>.<k>, side top | bottom | rim.<edge> | bend.inner | bend.outer; taken wherever a face name is, and it holds while sizes change and flanges come and go)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "model.faces",
  "label": "List Faces",
  "panel": "",
  "params": "body: name → per face: index, name (what face.delete, sheet.convert `face`, solid.shell … take in place of a point), exact, area, centroid (not always on the face), plane_normal, point (a point on the face that picks it), cylinder? ({origin, axis, radius} of a cylindrical face), sheet_face? (a folded sheet's face: `sheet:<body>:<panel>:<side>`, panel base or a flange's tag F<feature>.<k>, side top | bottom | rim.<edge> | bend.inner | bend.outer; taken wherever a face name is, and it holds while sizes change and flanges come and go)",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/model.faces.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/model.faces.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/model.faces.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/model.faces.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/model.faces.md) | metadata changed | output: modified |
| [0.52.0](../../0.52.0/commands/model.faces.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/model.faces.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/model.faces.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/model.faces.md) | metadata changed | output: modified |
| [0.45.0](../../0.45.0/commands/model.faces.md) | metadata changed | output: modified |
| [0.43.0](../../0.43.0/commands/model.faces.md) | unchanged | unchanged |
| 0.42.0 (current) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
