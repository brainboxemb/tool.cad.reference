{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.redefine",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.redefine.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.redefine.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.redefine.json)

## Input JSON Schema

Move a sketch to another plane, keeping its geometry and its dimension names: an origin or construction plane, an explicit plane, or a planar face of the model. A face it follows is refused where the sketch's own geometry would depend on later features. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` plane ` | [` CanvasPlane `](#input-json-schema-type-canvasplane) | Yes | The new plane, as \`sketch.create\` takes it. A picked face is read as it reads one. |  |
| ` sketch ` | [` SketchKey `](#input-json-schema-type-sketchkey) | Yes | The sketch to move, by feature id or name. |  |
| ` author_path ` | [` AuthorPath `](#input-json-schema-type-authorpath) | No | The placement the sketch is authored in, as occurrence ids from the outermost down. Default: the sketch's saved one, else the active occurrence, else the component's only placement; a component sketch in a design with several placements needs it. |  |
| ` flip ` | [` SketchFlip `](#input-json-schema-type-sketchflip) \| ` null ` | No | Not on a face: \`true\`, \`"x"\` or \`"y"\` turns the new plane half way about that in-plane axis (as \`sketch.create\`'s \`flip\`), \`false\` keeps the new plane's own side. Default: when the new plane faces the other way, it is turned so the sketch keeps facing the way it did and stays upright (the reply's \`flip\` says about which axis). | default: ` null ` |
| ` frame ` | [` PlaneFrame `](#input-json-schema-type-planeframe) \| ` null ` | No | For an explicit plane \`\{origin, x\_dir, y\_dir\}\`: whether it is in the world's or the component's own coordinates. Default: world. A named plane or a face takes none. | default: ` null ` |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Move the plane this far along its normal (mm or a length expression). Default: 0. |  |


### Structure: ` flip `

- ` anyOf 1 ` — [` SketchFlip `](#input-json-schema-type-sketchflip)
- ` anyOf 2 ` — ` null `

### Structure: ` frame `

- ` anyOf 1 ` — [` PlaneFrame `](#input-json-schema-type-planeframe)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AuthorPath

` array ` of (` integer `)

Occurrence ids, outermost first: at most 64 whole numbers above 0. maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 1 `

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
    - ` x_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` y_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type FlipAxis

` string `

The in-plane axis a half turn is about. enum: ` ["x", "y"] `


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type PlaneFrame

` string `

The coordinates an explicit plane \`\{origin, x\_dir, y\_dir\}\` is given in: \`world\` or \`component\`, the component's own. (No doc on the variants: they would make the schema a \`oneOf\` of constants instead of a plain \`enum\`.); enum: ` ["world", "component"] `


#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SketchFlip

` boolean ` \| [` FlipAxis `](#input-json-schema-type-flipaxis)

A sketch plane's half turn: \`true\` or either in-plane axis.

- ` anyOf 1 ` — ` boolean `
- ` anyOf 2 ` — [` FlipAxis `](#input-json-schema-type-flipaxis)

#### Input JSON Schema type SketchKey

` number \| string `

A sketch's feature id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "AuthorPath": {
      "description": "Occurrence ids, outermost first: at most 64 whole numbers above 0.",
      "items": {
        "minimum": 1,
        "type": "integer"
      },
      "maxItems": 64,
      "type": "array"
    },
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
              "$ref": "#/$defs/Direction3"
            },
            "y_dir": {
              "$ref": "#/$defs/Direction3"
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
    },
    "FlipAxis": {
      "description": "The in-plane axis a half turn is about.",
      "enum": [
        "x",
        "y"
      ],
      "type": "string"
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
    "PlaneFrame": {
      "description": "The coordinates an explicit plane `{origin, x_dir, y_dir}` is given in: `world` or\n`component`, the component's own. (No doc on the variants: they would make the schema a\n`oneOf` of constants instead of a plain `enum`.)",
      "enum": [
        "world",
        "component"
      ],
      "type": "string"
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
    },
    "SketchFlip": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "$ref": "#/$defs/FlipAxis"
        }
      ],
      "description": "A sketch plane's half turn: `true` or either in-plane axis."
    },
    "SketchKey": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move a sketch to another plane, keeping its geometry and its dimension names: an origin or\nconstruction plane, an explicit plane, or a planar face of the model. A face it follows is\nrefused where the sketch's own geometry would depend on later features. One undo step.",
  "properties": {
    "author_path": {
      "$ref": "#/$defs/AuthorPath",
      "description": "The placement the sketch is authored in, as occurrence ids from the outermost down. Default: the\nsketch's saved one, else the active occurrence, else the component's only placement; a\ncomponent sketch in a design with several placements needs it."
    },
    "flip": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchFlip"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Not on a face: `true`, `\"x\"` or `\"y\"` turns the new plane half way about that in-plane axis\n(as `sketch.create`'s `flip`), `false` keeps the new plane's own side. Default: when the new\nplane faces the other way, it is turned so the sketch keeps facing the way it did and stays\nupright (the reply's `flip` says about which axis)."
    },
    "frame": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlaneFrame"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "For an explicit plane `{origin, x_dir, y_dir}`: whether it is in the world's or the\ncomponent's own coordinates. Default: world. A named plane or a face takes none."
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
      "description": "Move the plane this far along its normal (mm or a length expression). Default: 0."
    },
    "plane": {
      "$ref": "#/$defs/CanvasPlane",
      "description": "The new plane, as `sketch.create` takes it. A picked face is read as it reads one."
    },
    "sketch": {
      "$ref": "#/$defs/SketchKey",
      "description": "The sketch to move, by feature id or name."
    }
  },
  "required": [
    "sketch",
    "plane"
  ],
  "title": "RedefineSketchParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.redefine\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` attachment ` | [` RedefineAttachment `](#output-json-schema-type-redefineattachment) \| ` null ` | Yes | How it is attached now. |  |
| ` sketch ` | ` integer ` | Yes | The sketch's feature id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` created ` | ` not specified ` | No | What the session reports for every sketch command: the ids of the points, curves, constraints and dimensions the sketch gained, \`\{points, curves, constraints, dimensions\}\`. The handler leaves it out; the session adds it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` flip ` | [` FlipAxis `](#output-json-schema-type-flipaxis) \| ` null ` | No | When the new plane was turned half way: the in-plane axis it was turned about. |  |
| ` frame ` | [` PlaneFrame `](#output-json-schema-type-planeframe) \| ` null ` | No | For an explicit plane: the coordinates it was read in. |  |
| ` note ` | ` string \| null ` | No | For a world plane put into a component that is moved or turned: how it was stored. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` attachment `

- ` anyOf 1 ` — [` RedefineAttachment `](#output-json-schema-type-redefineattachment)
- ` anyOf 2 ` — ` null `

### Structure: ` flip `

- ` anyOf 1 ` — [` FlipAxis `](#output-json-schema-type-flipaxis)
- ` anyOf 2 ` — ` null `

### Structure: ` frame `

- ` anyOf 1 ` — [` PlaneFrame `](#output-json-schema-type-planeframe)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FlipAxis

` string `

The in-plane axis a half turn is about. enum: ` ["x", "y"] `


#### Output JSON Schema type PlaneFrame

` string `

The coordinates an explicit plane \`\{origin, x\_dir, y\_dir\}\` is given in: \`world\` or \`component\`, the component's own. (No doc on the variants: they would make the schema a \`oneOf\` of constants instead of a plain \`enum\`.); enum: ` ["world", "component"] `


#### Output JSON Schema type RedefineAttachment

` string `

How a redefined sketch is attached to its plane: \`exact\_face\` (to a face of a body, which it follows) or \`fixed\` (where it is: an origin, construction or explicit plane). enum: ` ["exact_face", "fixed"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FlipAxis": {
      "description": "The in-plane axis a half turn is about.",
      "enum": [
        "x",
        "y"
      ],
      "type": "string"
    },
    "PlaneFrame": {
      "description": "The coordinates an explicit plane `{origin, x_dir, y_dir}` is given in: `world` or\n`component`, the component's own. (No doc on the variants: they would make the schema a\n`oneOf` of constants instead of a plain `enum`.)",
      "enum": [
        "world",
        "component"
      ],
      "type": "string"
    },
    "RedefineAttachment": {
      "description": "How a redefined sketch is attached to its plane: `exact_face` (to a face of a body, which it\nfollows) or `fixed` (where it is: an origin, construction or explicit plane).",
      "enum": [
        "exact_face",
        "fixed"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.redefine` returns.",
  "properties": {
    "attachment": {
      "anyOf": [
        {
          "$ref": "#/$defs/RedefineAttachment"
        },
        {
          "type": "null"
        }
      ],
      "description": "How it is attached now."
    },
    "created": {
      "description": "What the session reports for every sketch command: the ids of the points, curves,\nconstraints and dimensions the sketch gained, `{points, curves, constraints, dimensions}`.\nThe handler leaves it out; the session adds it."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "flip": {
      "anyOf": [
        {
          "$ref": "#/$defs/FlipAxis"
        },
        {
          "type": "null"
        }
      ],
      "description": "When the new plane was turned half way: the in-plane axis it was turned about."
    },
    "frame": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlaneFrame"
        },
        {
          "type": "null"
        }
      ],
      "description": "For an explicit plane: the coordinates it was read in."
    },
    "note": {
      "description": "For a world plane put into a component that is moved or turned: how it was stored.",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch's feature id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "sketch",
    "attachment"
  ],
  "title": "RedefineSketchResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch: id or name; plane: as sketch.create; flip?: bool | "x" | "y" as sketch.create (not on a face; default: when the new plane faces the other way, it is turned so the sketch keeps facing the way it did and stays upright, and the reply's `flip` says about which axis; false keeps the new plane's own side); frame?: as sketch.create; author_path?: exact owner occurrence ids; explicitly rebinds or freezes the plane while preserving geometry and dimension names; a construction plane later in the timeline that the sketch can't use where it is moves the sketch to just after that plane in the same step (note says so), refused with why when the plane uses the sketch or the move breaks a feature
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "plane",
  "id": "sketch.redefine",
  "label": "Redefine Sketch Plane",
  "panel": "",
  "params": "sketch: id or name; plane: as sketch.create; flip?: bool | \"x\" | \"y\" as sketch.create (not on a face; default: when the new plane faces the other way, it is turned so the sketch keeps facing the way it did and stays upright, and the reply's `flip` says about which axis; false keeps the new plane's own side); frame?: as sketch.create; author_path?: exact owner occurrence ids; explicitly rebinds or freezes the plane while preserving geometry and dimension names; a construction plane later in the timeline that the sketch can't use where it is moves the sketch to just after that plane in the same step (note says so), refused with why when the plane uses the sketch or the move breaks a feature",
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
| [0.57.0](../../0.57.0/commands/sketch.redefine.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.redefine.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.redefine.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.redefine.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/sketch.redefine.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.redefine.md) | metadata changed | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.redefine.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.redefine.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.redefine.md) | metadata changed | input: modified, output: modified |
| [0.43.0](../../0.43.0/commands/sketch.redefine.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.redefine.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
