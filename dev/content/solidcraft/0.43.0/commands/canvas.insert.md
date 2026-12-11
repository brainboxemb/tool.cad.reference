{
  "referenceBackend": "solidcraft",
  "referenceCategory": "canvas",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "canvas.insert",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/canvas.insert.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/canvas.insert.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/canvas.insert.json)

## Input JSON Schema

Place an image on a plane as a reference to trace, kept in the design. Give the image as \`path\` or as base64 \`data\`; only PNG and JPEG are taken, up to 16 MiB. The image goes into the active component. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` number \| null ` | No | Its rotation on the plane, in degrees (a number of 1e9 or more is ignored). Default: 0. | default: ` null `; format: ` "double" ` |
| ` at ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | A point \[x, y, z\] in mm, projected onto the plane, for the centre when \`center\` is not given. Default: the picked point when \`plane\` is a picked face, else the plane's origin. |  |
| ` center ` | [` Point2 `](#input-json-schema-type-point2) \| ` null ` | No | Where the image's centre is, on the plane, in mm. Default: \`at\`; else the picked point when \`plane\` is a picked face; else the plane's origin. |  |
| ` data ` | ` string \| null ` | No | The image itself, a PNG or JPEG, as base64. Wins over \`path\`. | default: ` null ` |
| ` flip ` | ` boolean \| null ` | No | Mirror it left to right. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | Its name. Default: "Canvas" and the first number no canvas's name has. | default: ` null ` |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Move the plane this far along its normal (mm or a length expression). |  |
| ` opacity ` | ` number \| null ` | No | Its opacity, 0 (clear) to 1 (opaque); a value outside is clamped (a number of 1e9 or more is ignored, as if left out). Default: 0.5. | default: ` null `; format: ` "double" ` |
| ` path ` | ` string \| null ` | No | A PNG or JPEG file to read (not blank, under 4096 characters). Used when \`data\` is not given. | default: ` null ` |
| ` plane ` | [` CanvasPlane `](#input-json-schema-type-canvasplane) | No | The plane the image lies on. Default: XY. A picked face is read as \`sketch.create\` reads one. |  |
| ` width ` | [` CanvasWidth `](#input-json-schema-type-canvaswidth) \| ` null ` | No | The image's width on the plane, in mm (above 0, below 1e7); its height follows the image. Default: 100. |  |


### Structure: ` at `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` center `

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` width `

- ` anyOf 1 ` — [` CanvasWidth `](#input-json-schema-type-canvaswidth)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type CanvasPlane

` string ` \| ` integer ` \| ` object ` \| ` object `

A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, a picked planar face \{"face": \[x, y, z\], "body"?, "index"?, "path"?, "fixed"?\}, or an explicit plane \{"origin"?, "x\_dir", "y\_dir"\}: two directions \[x, y, z\] that aren't parallel and an origin in mm, numbers only (default: the origin).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 3 ` — ` object `
    - ` body ` — ` string `: Goes with \`index\`: give both or neither. minLength: ` 1 `
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
    - ` fixed ` — ` boolean `
    - ` index ` — ` integer `: Goes with \`body\`: give both or neither. minimum: ` 0 `
    - ` path ` — ` array ` of (` integer `): maxItems: ` 64 `
        - ` Array item ` — ` integer `: minimum: ` 1 `
- ` anyOf 4 ` — ` object `
    - ` origin ` — [` Point3 `](#input-json-schema-type-point3) \| ` null `
        - ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
        - ` anyOf 2 ` — ` null `
    - ` x_dir ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
    - ` y_dir ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)

#### Input JSON Schema type CanvasWidth

` number `

A width in mm: more than 0.000001 and below 10 000 000. exclusiveMinimum: ` 1e-06 `; exclusiveMaximum: ` 10000000.0 `


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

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
    "CanvasPlane": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        {
          "properties": {
            "body": {
              "description": "Goes with `index`: give both or neither.",
              "minLength": 1,
              "type": "string"
            },
            "face": {
              "$ref": "#/$defs/Point3"
            },
            "fixed": {
              "type": "boolean"
            },
            "index": {
              "description": "Goes with `body`: give both or neither.",
              "minimum": 0,
              "type": "integer"
            },
            "path": {
              "items": {
                "minimum": 1,
                "type": "integer"
              },
              "maxItems": 64,
              "type": "array"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        },
        {
          "not": {
            "required": [
              "face"
            ]
          },
          "properties": {
            "origin": {
              "anyOf": [
                {
                  "$ref": "#/$defs/Point3"
                },
                {
                  "type": "null"
                }
              ]
            },
            "x_dir": {
              "$ref": "#/$defs/Point3"
            },
            "y_dir": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "x_dir",
            "y_dir"
          ],
          "type": "object"
        }
      ],
      "description": "A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, a picked planar face {\"face\": [x, y, z], \"body\"?, \"index\"?, \"path\"?, \"fixed\"?}, or an explicit plane {\"origin\"?, \"x_dir\", \"y_dir\"}: two directions [x, y, z] that aren't parallel and an origin in mm, numbers only (default: the origin)."
    },
    "CanvasWidth": {
      "description": "A width in mm: more than 0.000001 and below 10 000 000.",
      "exclusiveMaximum": 10000000.0,
      "exclusiveMinimum": 1e-06,
      "type": "number"
    },
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
    },
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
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
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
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
  "anyOf": [
    {
      "required": [
        "data"
      ]
    },
    {
      "required": [
        "path"
      ]
    }
  ],
  "description": "Place an image on a plane as a reference to trace, kept in the design. Give the image as\n`path` or as base64 `data`; only PNG and JPEG are taken, up to 16 MiB. The image goes into the\nactive component. One undo step.",
  "properties": {
    "angle": {
      "default": null,
      "description": "Its rotation on the plane, in degrees (a number of 1e9 or more is ignored). Default: 0.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "at": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point [x, y, z] in mm, projected onto the plane, for the centre when `center` is not\ngiven. Default: the picked point when `plane` is a picked face, else the plane's origin."
    },
    "center": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where the image's centre is, on the plane, in mm. Default: `at`; else the picked point when\n`plane` is a picked face; else the plane's origin."
    },
    "data": {
      "default": null,
      "description": "The image itself, a PNG or JPEG, as base64. Wins over `path`.",
      "type": [
        "string",
        "null"
      ]
    },
    "flip": {
      "default": null,
      "description": "Mirror it left to right. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "Its name. Default: \"Canvas\" and the first number no canvas's name has.",
      "type": [
        "string",
        "null"
      ]
    },
    "offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Move the plane this far along its normal (mm or a length expression)."
    },
    "opacity": {
      "default": null,
      "description": "Its opacity, 0 (clear) to 1 (opaque); a value outside is clamped (a number of 1e9 or more is ignored, as if left out). Default: 0.5.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "path": {
      "default": null,
      "description": "A PNG or JPEG file to read (not blank, under 4096 characters). Used when `data` is not\ngiven.",
      "type": [
        "string",
        "null"
      ]
    },
    "plane": {
      "$ref": "#/$defs/CanvasPlane",
      "description": "The plane the image lies on. Default: XY. A picked face is read as `sketch.create` reads\none."
    },
    "width": {
      "anyOf": [
        {
          "$ref": "#/$defs/CanvasWidth"
        },
        {
          "type": "null"
        }
      ],
      "description": "The image's width on the plane, in mm (above 0, below 1e7); its height follows the\nimage. Default: 100."
    }
  },
  "title": "CanvasInsertParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`canvas.insert\` and \`canvas.decal\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` canvas ` | ` integer ` | Yes | The new canvas's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` pixels ` | ` array ` of (` integer `) | Yes | The image's size in pixels, \[width, height\]. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` pixels `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint32" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `canvas.insert` and `canvas.decal` return.",
  "properties": {
    "canvas": {
      "description": "The new canvas's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "Its name.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "pixels": {
      "description": "The image's size in pixels, [width, height].",
      "items": {
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "canvas",
    "name",
    "pixels"
  ],
  "title": "CanvasPlaced",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path | data (base64 PNG or JPEG); plane?: XY|XZ|YZ|{face: [x,y,z]}|… (default XY); center?: [x,y] on the plane, or at?: [x,y,z]; width?: mm (default 100); angle?: deg; opacity?: 0…1 (default 0.5); flip?; name?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "canvas",
  "id": "canvas.insert",
  "label": "Canvas",
  "panel": "INSERT",
  "params": "path | data (base64 PNG or JPEG); plane?: XY|XZ|YZ|{face: [x,y,z]}|… (default XY); center?: [x,y] on the plane, or at?: [x,y,z]; width?: mm (default 100); angle?: deg; opacity?: 0…1 (default 0.5); flip?; name?",
  "shortcut": null,
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/canvas.insert.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/canvas.insert.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/canvas.insert.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/canvas.insert.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/canvas.insert.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/canvas.insert.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/canvas.insert.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/canvas.insert.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/canvas.insert.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/canvas.insert.md) | metadata changed | input: modified, output: modified |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/canvas.insert.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
