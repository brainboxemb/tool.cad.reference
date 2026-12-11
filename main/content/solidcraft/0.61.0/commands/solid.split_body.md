{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "solid.split_body",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/solid.split_body.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/solid.split_body.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/solid.split_body.json)

## Input JSON Schema

Cut a body into pieces along a plane, a face of another body (its surface extended), or sketch curves (along the sketch's normal). Each piece becomes a body. A surface body split with \`tool\_sheet\` \`body\` is cut into its connected regions, each a surface body.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body to split, by name. |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` curves ` | ` array \| null ` | No | With \`sketch\`: more curve ids, joined end to end with \`line\` (when given) into one chain that splits the body as the sheet it sweeps, as for a single curve. | default: ` null ` |
| ` extend ` | ` boolean \| null ` | No | With \`sketch\`: true (the default) continues an open chain's ends along their tangents past the body; false cuts with the curves exactly as drawn, refused where they do not cut the body through. | default: ` null ` |
| ` line ` | ` string \| null ` | No | With \`sketch\`: a curve's id. A straight line splits the body by the plane through it along the sketch's normal; any other curve (an arc, a spline) by the sheet it sweeps along the normal through the body, its open ends continued along their tangents past the body. The split follows the curve when the sketch changes. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` plane ` | [` Plane `](#input-json-schema-type-plane) \| ` null ` | No | The plane to split across. Read when none of \`tool\`, \`sketch\`, \`line\` and \`curves\` is given; then it is required. |  |
| ` sketch ` | [` SketchFeatureId `](#input-json-schema-type-sketchfeatureid) \| ` null ` | No | With \`line\` or \`curves\`: the sketch, by feature id (not its name), whose curves split the body. |  |
| ` tool ` | [` ToolFace `](#input-json-schema-type-toolface) \| ` null ` | No | A face of a body to split along, its surface extended. Read when none of \`sketch\`, \`line\` and \`curves\` is given. |  |
| ` tool_bodies ` | ` array \| null ` | No | With \`tool\_sheet\` \`body\`: more surface bodies, by name, that cut with the tool's body, each whole and exactly as it is. Each cuts the pieces it crosses through and must cut one. | default: ` null ` |
| ` tool_faces ` | ` array \| null ` | No | With \`tool\_sheet\` \`faces\`: a point on each other face of the tool body that cuts. |  |
| ` tool_plane ` | ` boolean \| null ` | No | With \`tool\`: use only the face's infinite plane, which follows the face. The face must remain planar. Default: false, use its extended surface and its sheet. | default: ` null ` |
| ` tool_sheet ` | [` ToolSheet `](#input-json-schema-type-toolsheet) \| ` null ` | No | With \`tool\`: what of the tool body cuts. \`extended\` (the default): the face's surface extended. \`faces\`: the \`tool\` face and the faces at \`tool\_faces\`, exactly as they are, not extended. \`body\`: every face of the tool's surface body, exactly as it is; it also splits a surface body, into the regions the tool bodies cut it into. |  |
| ` whole_curves ` | ` boolean \| null ` | No | With \`sketch\`: true (the default) cuts with each run of spans of one spline or ellipse as one face, so each side holds one face where the curve cut it; false a face per span, as splits saved before it keep. | default: ` null ` |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` plane `

- ` anyOf 1 ` — [` Plane `](#input-json-schema-type-plane)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchFeatureId `](#input-json-schema-type-sketchfeatureid)
- ` anyOf 2 ` — ` null `

### Structure: ` tool `

- ` anyOf 1 ` — [` ToolFace `](#input-json-schema-type-toolface)
- ` anyOf 2 ` — ` null `

### Structure: ` tool_bodies `

- ` Array item ` — ` string `

### Structure: ` tool_faces `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

### Structure: ` tool_sheet `

- ` anyOf 1 ` — [` ToolSheet `](#input-json-schema-type-toolsheet)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Plane

` string ` \| ` integer ` \| ` not specified ` \| ` not specified `

A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, or an explicit plane \{"origin"?, "x\_dir", "y\_dir"\} or \{"origin"?, "normal"\}: directions \[x, y, z\] (two that aren't parallel, or a normal that isn't zero; the two directions win over normal when both are points) and an origin in mm, each coordinate a number or a length expression (default: the origin).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 3 ` — ` not specified ` \| ` not specified `
    - ` origin ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3)
    - ` anyOf 1 ` — ` not specified `
        - ` x_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
        - ` y_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` anyOf 2 ` — ` not specified `
        - ` normal ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type PointExpr3

` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` object `

A point: \[x, y, z\] or \{"x", "y", "z"\}, each a number in mm or a length expression.

- ` anyOf 1 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` object `
    - ` x ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` y ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` z ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)

#### Input JSON Schema type SketchFeatureId

` integer `

A sketch's feature id. minimum: ` 0 `; maximum: ` 18446744073709551615 `


#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type ToolFace

` object `

A face of a body, its surface extended: the body's name and a point in mm on the face.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) | Yes |  |  |


#### Input JSON Schema type ToolSheet

` "extended" ` \| ` "faces" ` \| ` "body" `

What of Split Body's tool body cuts (\`tool\_sheet\`).

- ` oneOf 1 ` — ` "extended" `: The tool face's surface, extended.
- ` oneOf 2 ` — ` "faces" `: The picked faces, exactly as they are.
- ` oneOf 3 ` — ` "body" `: Every face of the tool's surface body, exactly as it is.

### Exact Input JSON Schema

```json
{
  "$defs": {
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
    "Plane": {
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
          "anyOf": [
            {
              "properties": {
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
              ]
            },
            {
              "properties": {
                "normal": {
                  "$ref": "#/$defs/Direction3"
                }
              },
              "required": [
                "normal"
              ]
            }
          ],
          "properties": {
            "origin": {
              "$ref": "#/$defs/PointExpr3"
            }
          },
          "type": "object"
        }
      ],
      "description": "A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, or an explicit plane {\"origin\"?, \"x_dir\", \"y_dir\"} or {\"origin\"?, \"normal\"}: directions [x, y, z] (two that aren't parallel, or a normal that isn't zero; the two directions win over normal when both are points) and an origin in mm, each coordinate a number or a length expression (default: the origin)."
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
    "PointExpr3": {
      "anyOf": [
        {
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "$ref": "#/$defs/LengthExpr"
            },
            "y": {
              "$ref": "#/$defs/LengthExpr"
            },
            "z": {
              "$ref": "#/$defs/LengthExpr"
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
      "description": "A point: [x, y, z] or {\"x\", \"y\", \"z\"}, each a number in mm or a length expression."
    },
    "SketchFeatureId": {
      "description": "A sketch's feature id.",
      "maximum": 18446744073709551615,
      "minimum": 0,
      "type": "integer"
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    },
    "ToolFace": {
      "description": "A face of a body, its surface extended: the body's name and a point in mm on the face.",
      "properties": {
        "body": {
          "type": "string"
        },
        "point": {
          "$ref": "#/$defs/Point3"
        }
      },
      "required": [
        "body",
        "point"
      ],
      "type": "object"
    },
    "ToolSheet": {
      "description": "What of Split Body's tool body cuts (`tool_sheet`).",
      "oneOf": [
        {
          "const": "extended",
          "description": "The tool face's surface, extended.",
          "type": "string"
        },
        {
          "const": "faces",
          "description": "The picked faces, exactly as they are.",
          "type": "string"
        },
        {
          "const": "body",
          "description": "Every face of the tool's surface body, exactly as it is.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Cut a body into pieces along a plane, a face of another body (its surface extended), or sketch\ncurves (along the sketch's normal). Each piece becomes a body. A surface body split with\n`tool_sheet` `body` is cut into its connected regions, each a surface body.",
  "properties": {
    "body": {
      "description": "The body to split, by name.",
      "type": "string"
    },
    "body_name": {
      "default": null,
      "description": "The new body's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "body_names": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Names for the new bodies, in order."
    },
    "curves": {
      "default": null,
      "description": "With `sketch`: more curve ids, joined end to end with `line` (when given) into one chain\nthat splits the body as the sheet it sweeps, as for a single curve.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "extend": {
      "default": null,
      "description": "With `sketch`: true (the default) continues an open chain's ends along their tangents past\nthe body; false cuts with the curves exactly as drawn, refused where they do not cut the\nbody through.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "line": {
      "default": null,
      "description": "With `sketch`: a curve's id. A straight line splits the body by the plane through it along\nthe sketch's normal; any other curve (an arc, a spline) by the sheet it sweeps along the\nnormal through the body, its open ends continued along their tangents past the body. The\nsplit follows the curve when the sketch changes.",
      "type": [
        "string",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "participants": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies taking part, each an existing body or `*`; what that changes depends on the\nfeature."
    },
    "plane": {
      "anyOf": [
        {
          "$ref": "#/$defs/Plane"
        },
        {
          "type": "null"
        }
      ],
      "description": "The plane to split across. Read when none of `tool`, `sketch`, `line` and `curves` is given;\nthen it is required."
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchFeatureId"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `line` or `curves`: the sketch, by feature id (not its name), whose curves split the\nbody."
    },
    "tool": {
      "anyOf": [
        {
          "$ref": "#/$defs/ToolFace"
        },
        {
          "type": "null"
        }
      ],
      "description": "A face of a body to split along, its surface extended. Read when none of `sketch`, `line`\nand `curves` is given."
    },
    "tool_bodies": {
      "default": null,
      "description": "With `tool_sheet` `body`: more surface bodies, by name, that cut with the tool's body,\neach whole and exactly as it is. Each cuts the pieces it crosses through and must cut one.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "tool_faces": {
      "description": "With `tool_sheet` `faces`: a point on each other face of the tool body that cuts.",
      "items": {
        "$ref": "#/$defs/Point3"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "tool_plane": {
      "default": null,
      "description": "With `tool`: use only the face's infinite plane, which follows the face. The face must\nremain planar. Default: false, use its extended surface and its sheet.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "tool_sheet": {
      "anyOf": [
        {
          "$ref": "#/$defs/ToolSheet"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `tool`: what of the tool body cuts. `extended` (the default): the face's surface\nextended. `faces`: the `tool` face and the faces at `tool_faces`, exactly as they are, not\nextended. `body`: every face of the tool's surface body, exactly as it is; it also splits\na surface body, into the regions the tool bodies cut it into."
    },
    "whole_curves": {
      "default": null,
      "description": "With `sketch`: true (the default) cuts with each run of spans of one spline or ellipse as\none face, so each side holds one face where the curve cut it; false a face per span, as\nsplits saved before it keep.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "body"
  ],
  "title": "SplitBodyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What a feature command returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` changed_bodies `

- ` Array item ` — ` string `

### Structure: ` created_bodies `

- ` Array item ` — ` string `

### Structure: ` notice `

- ` anyOf 1 ` — [` FeatureNotice `](#output-json-schema-type-featurenotice)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NoticeAction

` object `

A command a notice offers to run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes | The command's id. |  |
| ` label ` | ` string ` | Yes | The action's label. |  |
| ` params ` | ` not specified ` | Yes | Its parameters. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FeatureNotice": {
      "description": "Something a feature's result tells the user without stopping them, with an action to take.",
      "properties": {
        "action": {
          "$ref": "#/$defs/NoticeAction",
          "description": "The command that changes the feature as the notice offers."
        },
        "contact": {
          "description": "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "description": "The text to show.",
          "type": "string"
        }
      },
      "required": [
        "message",
        "contact",
        "action"
      ],
      "type": "object"
    },
    "NoticeAction": {
      "description": "A command a notice offers to run.",
      "properties": {
        "command": {
          "description": "The command's id.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "label": {
          "description": "The action's label.",
          "type": "string"
        },
        "params": {
          "description": "Its parameters."
        }
      },
      "required": [
        "label",
        "command",
        "params"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What a feature command returns.",
  "properties": {
    "bodies": {
      "description": "Every body after the feature.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "changed_bodies": {
      "description": "Bodies that were there before and now have other geometry.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "component": {
      "description": "The component a feature made with `operation: new_component`. Left out otherwise.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "created_bodies": {
      "description": "The bodies the feature made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "feature": {
      "description": "The new feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "ms": {
      "description": "How long the feature took to evaluate, in milliseconds.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "description": "The new feature's name.",
      "type": "string"
    },
    "note": {
      "description": "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302).",
      "type": [
        "string",
        "null"
      ]
    },
    "notice": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureNotice"
        },
        {
          "type": "null"
        }
      ],
      "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "removed_bodies": {
      "description": "Bodies that are gone.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warning": {
      "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "name",
    "bodies",
    "created_bodies",
    "changed_bodies",
    "removed_bodies",
    "warning",
    "ms"
  ],
  "title": "FeatureResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: name; plane: XY|XZ|YZ|plane name|{origin, normal} — or tool: {body, point} (a face of a body, its surface extended), tool_plane?: bool (default false; true uses only that face's infinite plane and follows the face) — or sketch: id, line?: curve id, curves?: [curve ids] (sketch curves joined end to end into one chain, swept along the sketch's normal through the body, open ends continued along their tangents past it; one straight line splits as its plane), extend?: bool (default true; false cuts with the curves as drawn, refused where they do not cut through), whole_curves?: bool (default true: each run of spans of one spline or ellipse cuts as one face; false: a face per span, as splits saved before it keep)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "split_body",
  "id": "solid.split_body",
  "label": "Split Body",
  "panel": "MODIFY",
  "params": "body: name; plane: XY|XZ|YZ|plane name|{origin, normal} — or tool: {body, point} (a face of a body, its surface extended), tool_plane?: bool (default false; true uses only that face's infinite plane and follows the face) — or sketch: id, line?: curve id, curves?: [curve ids] (sketch curves joined end to end into one chain, swept along the sketch's normal through the body, open ends continued along their tangents past it; one straight line splits as its plane), extend?: bool (default true; false cuts with the curves as drawn, refused where they do not cut through), whole_curves?: bool (default true: each run of spans of one spline or ellipse cuts as one face; false: a face per span, as splits saved before it keep)",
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
| 0.61.0 (current) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/solid.split_body.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/solid.split_body.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/solid.split_body.md) | unchanged | input: modified |
| [0.53.0](../../0.53.0/commands/solid.split_body.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/solid.split_body.md) | metadata changed | input: modified |
| [0.50.0](../../0.50.0/commands/solid.split_body.md) | unchanged | input: modified |
| [0.49.0](../../0.49.0/commands/solid.split_body.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.split_body.md) | unchanged | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/solid.split_body.md) | metadata changed | input: modified |
| [0.43.0](../../0.43.0/commands/solid.split_body.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/solid.split_body.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
