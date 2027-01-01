{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.snapshot",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.view.snapshot.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.view.snapshot.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.view.snapshot.json)

## Input JSON Schema

What \`drawing.view.snapshot\` takes: the view's settings, the page it fits on, and where its centre goes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` chord_mm ` | [` ViewChord `](#input-json-schema-type-viewchord) | No |  |  |
| ` decimals ` | ` integer ` | No | The decimals of the labels, 0 to 6 (2 when not given). | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |
| ` hide ` | ` array ` of (` array ` of (` integer `)) | No | Occurrence paths left out of this view, with everything under them (none when not given). | default: ` [] ` |
| ` hide_bodies ` | ` array ` of ([` HiddenBodyParam `](#input-json-schema-type-hiddenbodyparam)) | No | Bodies of its parts left out of this view, each on its own (none when not given). | default: ` [] ` |
| ` max_error_mm ` | ` number ` | No | The accuracy the lines must certify, in paper millimetres: a check, never a setting. When not given, the reply says what they achieved. | format: ` "double" ` |
| ` measure ` | ` array ` of ([` MeasureParam `](#input-json-schema-type-measureparam)) | No | Values to read on the view, as it shows them, with their labels: at most 100. |  |
| ` position_mm ` | [` Point2 `](#input-json-schema-type-point2) | No | Where the view's centre goes on the sheet, in paper millimetres from its lower-left corner (the sheet's centre when not given). |  |
| ` reference_hides_model ` | ` boolean ` | No | Whether reference parts hide the model's lines behind them (false when not given). | default: ` false ` |
| ` reference_shown_percent ` | ` number ` | No | How far the view's boundary grows from the model's box towards the box that also holds its reference parts, each side on its own: 0 to 100 (0 when not given). | default: ` 0.0 `; format: ` "double" ` |
| ` reference_style ` | [` VisualStyle `](#input-json-schema-type-visualstyle) | No |  |  |
| ` scale ` | [` DrawingScale `](#input-json-schema-type-drawingscale) | No |  |  |
| ` scene ` | ` boolean ` | No | Whether the reply carries the view's lines as a paper scene of the sheet (\`scene\`), the strokes the sheet writers draw (false when not given). | default: ` false ` |
| ` sheet ` | [` SnapshotSheet `](#input-json-schema-type-snapshotsheet) | No |  | default: ` {"dpi": 300.0, "orientation": "landscape", "size": {"standard": "a3"}} ` |
| ` shows ` | [` Shows `](#input-json-schema-type-shows) | No | Which bodies it draws: \`all\` (the default), or \`design\`, only those the design shows. |  |
| ` source ` | [` SourceParam `](#input-json-schema-type-sourceparam) | No | The occurrence subtrees the view draws (every body the design places when not given). |  |
| ` tangent_edges ` | [` TangentEdges `](#input-json-schema-type-tangentedges) | No |  |  |
| ` units ` | ` string ` | No | The length unit of the labels, \`mm\`, \`cm\`, \`m\`, \`in\` or \`ft\` (the design's when not given). |  |
| ` view ` | [` DrawingView `](#input-json-schema-type-drawingview) | No |  |  |
| ` visual_style ` | [` VisualStyle `](#input-json-schema-type-visualstyle) | No |  |  |


### Structure: ` hide `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` hide_bodies `

- ` Array item ` — [` HiddenBodyParam `](#input-json-schema-type-hiddenbodyparam)

### Structure: ` measure `

- ` Array item ` — [` MeasureParam `](#input-json-schema-type-measureparam)

### Referenced types

#### Input JSON Schema type AlongParam

` string `

Which way a linear measurement reads. enum: ` ["x", "y"] `


#### Input JSON Schema type AngleFromParam

[` ViewLineParam `](#input-json-schema-type-viewlineparam) \| ` array ` of ([` Point3 `](#input-json-schema-type-point3))

The line an angle is read from: the view's own, or a line through two model points.

- ` anyOf 1 ` — [` ViewLineParam `](#input-json-schema-type-viewlineparam)
- ` anyOf 2 ` — ` array ` of ([` Point3 `](#input-json-schema-type-point3)): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

#### Input JSON Schema type DrawingDimensionEdge

` array ` of (` number `) \| ` object `

An edge: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingScale

` string `

The scale as paper:model text, such as "1:2" or "5:1", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block. pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


#### Input JSON Schema type DrawingView

` string ` \| ` object ` \| ` object `

Which way the view looks: a named view (front when not given; iso is iso\_front\_right), or \{direction, up, origin?\}: the line of sight, the way up the paper (not along the direction) and the point the view's plane passes through (the world origin when not given); or \{saved\}: the way the design's named view of that name looks now, without its zoom or perspective.

- ` anyOf 1 ` — ` string `: enum: ` ["front", "back", "top", "bottom", "left", "right", "iso_front_right", "iso_front_left", "iso_back_right", "iso_back_left", "iso"] `
- ` anyOf 2 ` — ` object `
    - ` direction ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` origin ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` up ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
- ` anyOf 3 ` — ` object `
    - ` saved ` — ` string ` (required in this object)

#### Input JSON Schema type HiddenBodyParam

` object `

One body of a part a view leaves out (#22107): the occurrences that place it, from the design's root (\`\[\]\`, the default, for the design's own bodies), and its definition's body name, as \`drawing.view.inspect\` lists the bodies a view draws.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` path ` | ` array ` of (` integer `) | No |  | default: ` [] ` |


#### Input JSON Schema type MeasureParam

` object ` \| ` object ` \| ` object ` \| ` object `

A value to read on a view, from model points in the design's frame.

- ` oneOf 1 ` — ` object `: How far apart two points are along the view's x or y.
    - ` linear ` — ` object ` (required in this object)
        - ` along ` — [` AlongParam `](#input-json-schema-type-alongparam) (required in this object)
        - ` from ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
        - ` to ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` oneOf 2 ` — ` object `: How far apart two points are as the view shows them.
    - ` aligned ` — ` object ` (required in this object)
        - ` from ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
        - ` to ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` oneOf 3 ` — ` object `: The angle of the line \`edge\` runs, from its first point, as the view shows it.
    - ` angle ` — ` object ` (required in this object)
        - ` edge ` — ` array ` of ([` Point3 `](#input-json-schema-type-point3)) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — [` Point3 `](#input-json-schema-type-point3)
        - ` from ` — [` AngleFromParam `](#input-json-schema-type-anglefromparam) (required in this object)
- ` oneOf 4 ` — ` object `: A circle's or an arc's radius: the view must see it face on.
    - ` radius ` — ` object ` (required in this object)
        - ` edge ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)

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

#### Input JSON Schema type Shows

` string `

Which bodies the view draws: all (the default, whatever the browser shows) or design (only those the design shows: the browser's eyes on bodies, placements, folders and groups). enum: ` ["all", "design"] `


#### Input JSON Schema type SnapshotSheet

` object `

The page the view fits and centres on (A3 landscape at 300 dpi when not given).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dpi ` | ` number ` | No |  | minimum: ` 25.0 `; maximum: ` 2400.0 ` |
| ` orientation ` | ` string ` | No |  | enum: ` ["landscape", "portrait"] ` |
| ` size ` | ` object ` \| ` object ` | No |  |  |


#### Input JSON Schema type SourceParam

` object `

What a view draws: occurrence paths from the design's root, each the subtree it places, with \`\[\]\` for the design's own bodies.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrences ` | ` array ` of (` array ` of (` integer `)) | Yes |  |  |


#### Input JSON Schema type TangentEdges

` string `

Edges where faces meet smoothly: hide (the default) or show. enum: ` ["hide", "show"] `


#### Input JSON Schema type ViewChord

` number `

The chord, in paper millimetres, of the meshes a view's lines are sampled from (0.01 when not given): a sampling setting, never an accuracy promise. minimum: ` 0.001 `; maximum: ` 1.0 `


#### Input JSON Schema type ViewLineParam

` string `

One of the view's own lines. enum: ` ["horizontal", "vertical"] `


#### Input JSON Schema type VisualStyle

` string `

How the model draws: visible (the default), visible\_hidden, shaded, shaded\_visible, shaded\_visible\_hidden or unlit\_visible (assigned colours without lighting, with visible edges). enum: ` ["visible", "visible_hidden", "shaded", "shaded_visible", "shaded_visible_hidden", "unlit_visible"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "AlongParam": {
      "description": "Which way a linear measurement reads.",
      "enum": [
        "x",
        "y"
      ],
      "type": "string"
    },
    "AngleFromParam": {
      "anyOf": [
        {
          "$ref": "#/$defs/ViewLineParam"
        },
        {
          "items": {
            "$ref": "#/$defs/Point3"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ],
      "description": "The line an angle is read from: the view's own, or a line through two model points."
    },
    "DrawingDimensionEdge": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "object"
        }
      ],
      "description": "An edge: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top."
    },
    "DrawingScale": {
      "description": "The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "DrawingView": {
      "anyOf": [
        {
          "enum": [
            "front",
            "back",
            "top",
            "bottom",
            "left",
            "right",
            "iso_front_right",
            "iso_front_left",
            "iso_back_right",
            "iso_back_left",
            "iso"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "direction": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "origin": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "up": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "direction",
            "up"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "saved": {
              "type": "string"
            }
          },
          "required": [
            "saved"
          ],
          "type": "object"
        }
      ],
      "description": "Which way the view looks: a named view (front when not given; iso is iso_front_right), or {direction, up, origin?}: the line of sight, the way up the paper (not along the direction) and the point the view's plane passes through (the world origin when not given); or {saved}: the way the design's named view of that name looks now, without its zoom or perspective."
    },
    "HiddenBodyParam": {
      "additionalProperties": false,
      "description": "One body of a part a view leaves out (#22107): the occurrences that place it, from the design's root\n(`[]`, the default, for the design's own bodies), and its definition's body name, as\n`drawing.view.inspect` lists the bodies a view draws.",
      "properties": {
        "body": {
          "type": "string"
        },
        "path": {
          "default": [],
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "body"
      ],
      "type": "object"
    },
    "MeasureParam": {
      "description": "A value to read on a view, from model points in the design's frame.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "How far apart two points are along the view's x or y.",
          "properties": {
            "linear": {
              "additionalProperties": false,
              "properties": {
                "along": {
                  "$ref": "#/$defs/AlongParam"
                },
                "from": {
                  "$ref": "#/$defs/Point3"
                },
                "to": {
                  "$ref": "#/$defs/Point3"
                }
              },
              "required": [
                "along",
                "from",
                "to"
              ],
              "type": "object"
            }
          },
          "required": [
            "linear"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "How far apart two points are as the view shows them.",
          "properties": {
            "aligned": {
              "additionalProperties": false,
              "properties": {
                "from": {
                  "$ref": "#/$defs/Point3"
                },
                "to": {
                  "$ref": "#/$defs/Point3"
                }
              },
              "required": [
                "from",
                "to"
              ],
              "type": "object"
            }
          },
          "required": [
            "aligned"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The angle of the line `edge` runs, from its first point, as the view shows it.",
          "properties": {
            "angle": {
              "additionalProperties": false,
              "properties": {
                "edge": {
                  "items": {
                    "$ref": "#/$defs/Point3"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "from": {
                  "$ref": "#/$defs/AngleFromParam"
                }
              },
              "required": [
                "edge",
                "from"
              ],
              "type": "object"
            }
          },
          "required": [
            "angle"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A circle's or an arc's radius: the view must see it face on.",
          "properties": {
            "radius": {
              "additionalProperties": false,
              "properties": {
                "edge": {
                  "$ref": "#/$defs/DrawingDimensionEdge"
                }
              },
              "required": [
                "edge"
              ],
              "type": "object"
            }
          },
          "required": [
            "radius"
          ],
          "type": "object"
        }
      ]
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
    },
    "Shows": {
      "description": "Which bodies the view draws: all (the default, whatever the browser shows) or design (only those the design shows: the browser's eyes on bodies, placements, folders and groups).",
      "enum": [
        "all",
        "design"
      ],
      "type": "string"
    },
    "SnapshotSheet": {
      "additionalProperties": false,
      "description": "The page the view fits and centres on (A3 landscape at 300 dpi when not given).",
      "properties": {
        "dpi": {
          "maximum": 2400.0,
          "minimum": 25.0,
          "type": "number"
        },
        "orientation": {
          "enum": [
            "landscape",
            "portrait"
          ],
          "type": "string"
        },
        "size": {
          "anyOf": [
            {
              "additionalProperties": false,
              "properties": {
                "standard": {
                  "enum": [
                    "a0",
                    "a1",
                    "a2",
                    "a3",
                    "a4",
                    "a5",
                    "letter",
                    "legal",
                    "ansi_a",
                    "ansi_b",
                    "ansi_c",
                    "ansi_d",
                    "ansi_e",
                    "ansi_f",
                    "arch_a",
                    "arch_b",
                    "arch_c",
                    "arch_d",
                    "arch_e",
                    "arch_e1",
                    "a0x2",
                    "a0x3",
                    "a1x3",
                    "a1x4",
                    "a2x3",
                    "a2x4",
                    "a2x5",
                    "a3x3",
                    "a3x4",
                    "a3x5",
                    "a3x6",
                    "a3x7",
                    "a4x3",
                    "a4x4",
                    "a4x5",
                    "a4x6",
                    "a4x7",
                    "a4x8",
                    "a4x9"
                  ],
                  "type": "string"
                }
              },
              "required": [
                "standard"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "custom": {
                  "additionalProperties": false,
                  "properties": {
                    "sides_mm": {
                      "items": {
                        "exclusiveMinimum": 0,
                        "type": "number"
                      },
                      "maxItems": 2,
                      "minItems": 2,
                      "type": "array"
                    }
                  },
                  "required": [
                    "sides_mm"
                  ],
                  "type": "object"
                }
              },
              "required": [
                "custom"
              ],
              "type": "object"
            }
          ]
        }
      },
      "type": "object"
    },
    "SourceParam": {
      "additionalProperties": false,
      "description": "What a view draws: occurrence paths from the design's root, each the subtree it places, with\n`[]` for the design's own bodies.",
      "properties": {
        "occurrences": {
          "items": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "type": "array"
        }
      },
      "required": [
        "occurrences"
      ],
      "type": "object"
    },
    "TangentEdges": {
      "description": "Edges where faces meet smoothly: hide (the default) or show.",
      "enum": [
        "hide",
        "show"
      ],
      "type": "string"
    },
    "ViewChord": {
      "description": "The chord, in paper millimetres, of the meshes a view's lines are sampled from (0.01 when not given): a sampling setting, never an accuracy promise.",
      "maximum": 1.0,
      "minimum": 0.001,
      "type": "number"
    },
    "ViewLineParam": {
      "description": "One of the view's own lines.",
      "enum": [
        "horizontal",
        "vertical"
      ],
      "type": "string"
    },
    "VisualStyle": {
      "description": "How the model draws: visible (the default), visible_hidden, shaded, shaded_visible, shaded_visible_hidden or unlit_visible (assigned colours without lighting, with visible edges).",
      "enum": [
        "visible",
        "visible_hidden",
        "shaded",
        "shaded_visible",
        "shaded_visible_hidden",
        "unlit_visible"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.view.snapshot` takes: the view's settings, the page it fits on, and where its\ncentre goes.",
  "properties": {
    "chord_mm": {
      "$ref": "#/$defs/ViewChord"
    },
    "decimals": {
      "description": "The decimals of the labels, 0 to 6 (2 when not given).",
      "format": "uint8",
      "maximum": 255,
      "minimum": 0,
      "type": "integer"
    },
    "hide": {
      "default": [],
      "description": "Occurrence paths left out of this view, with everything under them (none when not given).",
      "items": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": "array"
    },
    "hide_bodies": {
      "default": [],
      "description": "Bodies of its parts left out of this view, each on its own (none when not given).",
      "items": {
        "$ref": "#/$defs/HiddenBodyParam"
      },
      "type": "array"
    },
    "max_error_mm": {
      "description": "The accuracy the lines must certify, in paper millimetres: a check, never a setting. When\nnot given, the reply says what they achieved.",
      "format": "double",
      "type": "number"
    },
    "measure": {
      "description": "Values to read on the view, as it shows them, with their labels: at most 100.",
      "items": {
        "$ref": "#/$defs/MeasureParam"
      },
      "type": "array"
    },
    "position_mm": {
      "$ref": "#/$defs/Point2",
      "description": "Where the view's centre goes on the sheet, in paper millimetres from its lower-left\ncorner (the sheet's centre when not given)."
    },
    "reference_hides_model": {
      "default": false,
      "description": "Whether reference parts hide the model's lines behind them (false when not given).",
      "type": "boolean"
    },
    "reference_shown_percent": {
      "default": 0.0,
      "description": "How far the view's boundary grows from the model's box towards the box that also holds its\nreference parts, each side on its own: 0 to 100 (0 when not given).",
      "format": "double",
      "type": "number"
    },
    "reference_style": {
      "$ref": "#/$defs/VisualStyle"
    },
    "scale": {
      "$ref": "#/$defs/DrawingScale"
    },
    "scene": {
      "default": false,
      "description": "Whether the reply carries the view's lines as a paper scene of the sheet (`scene`), the\nstrokes the sheet writers draw (false when not given).",
      "type": "boolean"
    },
    "sheet": {
      "$ref": "#/$defs/SnapshotSheet",
      "default": {
        "dpi": 300.0,
        "orientation": "landscape",
        "size": {
          "standard": "a3"
        }
      }
    },
    "shows": {
      "$ref": "#/$defs/Shows",
      "description": "Which bodies it draws: `all` (the default), or `design`, only those the design shows."
    },
    "source": {
      "$ref": "#/$defs/SourceParam",
      "description": "The occurrence subtrees the view draws (every body the design places when not given)."
    },
    "tangent_edges": {
      "$ref": "#/$defs/TangentEdges"
    },
    "units": {
      "description": "The length unit of the labels, `mm`, `cm`, `m`, `in` or `ft` (the design's when not given).",
      "type": "string"
    },
    "view": {
      "$ref": "#/$defs/DrawingView"
    },
    "visual_style": {
      "$ref": "#/$defs/VisualStyle"
    }
  },
  "title": "SnapshotParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.view.snapshot\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` boundary_mm ` | [` BoxResult `](#output-json-schema-type-boxresult) | Yes | The view's box on the sheet: \`position\_mm\` at its centre, the extents at the scale. |  |
| ` extents ` | [` ExtentsResult `](#output-json-schema-type-extentsresult) | Yes |  |  |
| ` lines ` | ` array ` of ([` LineResult `](#output-json-schema-type-lineresult)) | Yes | Each placed source's lines, in placement order, then edges before silhouettes. |  |
| ` position_mm ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` reference_style ` | ` string ` | Yes |  |  |
| ` scale ` | [` ScaleResult `](#output-json-schema-type-scaleresult) | Yes |  |  |
| ` sheet ` | [` SnapshotSheet `](#output-json-schema-type-snapshotsheet) | Yes | The sheet the view is placed on, its defaults filled in. |  |
| ` source ` | [` SourceResult `](#output-json-schema-type-sourceresult) | Yes |  |  |
| ` stats ` | [` LinesStatsResult `](#output-json-schema-type-linesstatsresult) | Yes |  |  |
| ` status ` | [` LinesStatusResult `](#output-json-schema-type-linesstatusresult) | Yes |  |  |
| ` threads ` | ` array ` of ([` ThreadResult `](#output-json-schema-type-threadresult)) | Yes | Each cosmetic thread's lines, in placement order: drawn by ISO 6410's convention where the view drew the thread's crest, and seen where that crest is seen. |  |
| ` view ` | [` ViewResult `](#output-json-schema-type-viewresult) | Yes |  |  |
| ` visual_style ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` measurements ` | ` array ` of ([` MeasurementResult `](#output-json-schema-type-measurementresult)) | No | What \`measure\` asked for, in its order. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` picture ` | [` PictureResult `](#output-json-schema-type-pictureresult) \| ` null ` | No | The view's picture, when something in it is shaded. |  |
| ` scene ` | [` ViewPaperScene `](#output-json-schema-type-viewpaperscene) \| ` null ` | No | With \`scene: true\`: the lines as a paper scene of the sheet. |  |


### Structure: ` lines `

- ` Array item ` — [` LineResult `](#output-json-schema-type-lineresult)

### Structure: ` measurements `

- ` Array item ` — [` MeasurementResult `](#output-json-schema-type-measurementresult)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` picture `

- ` anyOf 1 ` — [` PictureResult `](#output-json-schema-type-pictureresult)
- ` anyOf 2 ` — ` null `

### Structure: ` position_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` scene `

- ` anyOf 1 ` — [` ViewPaperScene `](#output-json-schema-type-viewpaperscene)
- ` anyOf 2 ` — ` null `

### Structure: ` threads `

- ` Array item ` — [` ThreadResult `](#output-json-schema-type-threadresult)

### Referenced types

#### Output JSON Schema type BoxResult

` object `

A box on the sheet, in paper millimetres.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CurveAccuracy

` object ` \| ` object ` \| ` object `



- ` anyOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "analytic" ` (required in this object)
- ` anyOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "bounded" ` (required in this object)
    - ` max_deviation_mm ` — ` number ` (required in this object): minimum: ` 0 `
- ` anyOf 3 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "sampled" ` (required in this object)
    - ` max_sample_deviation_mm ` — ` number ` (required in this object): minimum: ` 0 `

#### Output JSON Schema type ExtentsResult

` object `

A view's extents on its own plane, in model millimetres.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error_mm ` | ` number ` | Yes | How far the display mesh may lie inside a curved face: the largest display tolerance. For cut faces, how far a free-form edge may lie outside the box. | format: ` "double" ` |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` provenance ` | ` string ` | Yes | \`display\_mesh\`, \`flat\_pattern\` or \`cut\_faces\`; with a placeholder, why: \`past\_walk\_limit\`, \`no\_bodies\`, \`not\_placed\`, \`nothing\_chosen\`, \`no\_flat\`, \`cut\_away\`, \`not\_cut\`, \`no\_cut\_faces\` or \`tessellation\_failed\`. |  |
| ` status ` | ` string ` | Yes | \`approximate\`: measured on the display mesh, or on cut faces with a free-form edge; \`exact\`: a flat pattern view's flat, or cut faces; \`placeholder\`: nothing to measure, so the box is the placeholder's. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LineResult

` object `

One source's lines in a view: a placed body's edge or silhouette.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | Its body's name in its definition. |  |
| ` occurrence ` | ` array ` of (` integer `) | Yes | The occurrences that place its body, from the design's root. |  |
| ` pieces ` | ` array ` of ([` PieceResult `](#output-json-schema-type-pieceresult)) | Yes |  |  |
| ` reference ` | ` boolean ` | Yes | Whether the body is a reference part: an occurrence on its path counts as reference. |  |
| ` source ` | [` LineSourceResult `](#output-json-schema-type-linesourceresult) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LineSourceResult

` object ` \| ` object `

What drew a line: an edge of the body (as \`model.edges\` numbers them), or a silhouette across one of its faces.

- ` oneOf 1 ` — ` object `
    - ` edge ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "edge" ` (required in this object)
    - ` tangent ` — ` boolean ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` face ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "silhouette" ` (required in this object)

#### Output JSON Schema type LinesStatsResult

` object `

What working out the lines cost, as the view DXF reports it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` occlusion_ms ` | ` number ` | Yes |  | format: ` "double" ` |
| ` prepare_ms ` | ` number ` | Yes |  | format: ` "double" ` |
| ` projection_ms ` | ` number ` | Yes |  | format: ` "double" ` |
| ` segments ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` shared_meshes ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` triangles ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LinesStatusResult

` object `

What a view's lines are and how they were made.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` chord_mm ` | ` number ` | Yes | The chord asked for on paper, and of the meshes in model millimetres. | format: ` "double" ` |
| ` covered_pieces ` | ` integer ` | Yes | Pieces drawn where another source lay too. | minimum: ` 0 `; format: ` "uint" ` |
| ` lines ` | ` string ` | Yes | \`exact\` when no piece is sampled (analytic, or within a proven bound), else \`approximate\`. |  |
| ` model_chord_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` provenance ` | ` string ` | Yes | \`hidden\_lines\` (every body drawn from its exact curves and surfaces), \`mesh\_projection\` (every body from its mesh) or \`hidden\_lines\_and\_mesh\_projection\`. |  |
| ` uncertain_pieces ` | ` integer ` | Yes | Exact pieces whose visibility couldn't be told, drawn as visible (none from the meshes). | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MeasurementResult

` object `

A value read on a view.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` foreshortened ` | ` boolean ` | Yes | A measured line isn't parallel to the view's plane, so the model's value differs. |  |
| ` kind ` | ` string ` | Yes | \`linear\`, \`aligned\`, \`angle\` or \`radius\`. |  |
| ` label ` | ` string ` | Yes |  |  |
| ` meaning ` | ` string ` | Yes | Always \`projected\`: as the view shows it. |  |
| ` status ` | ` string ` | Yes | \`exact\`, or \`approximate\` for an edge found again only by its pieces. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` paper_mm ` | ` number \| null ` | No | That length on paper, at the view's scale. | format: ` "double" ` |
| ` value_mm ` | ` number \| null ` | No | A length, in model millimetres. | format: ` "double" ` |
| ` value_rad ` | ` number \| null ` | No | An angle, in radians. | format: ` "double" ` |


#### Output JSON Schema type PaperSegment

` object ` \| ` object `



- ` anyOf 1 ` — ` object `
    - ` a ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` b ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "line" ` (required in this object)
- ` anyOf 2 ` — ` object `
    - ` center ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` radius ` — ` number ` (required in this object)
    - ` start ` — ` number ` (required in this object)
    - ` sweep ` — ` number ` (required in this object)
    - ` type ` — ` "arc" ` (required in this object)

#### Output JSON Schema type PictureResult

` object `

A view's picture: the pixel grid of its boundary at the sheet's dpi, rounded outward.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dpi ` | ` number ` | Yes |  | format: ` "double" ` |
| ` pixels ` | ` array ` of (` integer `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` rect_mm ` | [` BoxResult `](#output-json-schema-type-boxresult) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PieceResult

` object `

A run of a line at one visibility, on the sheet.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` accuracy ` | [` CurveAccuracy `](#output-json-schema-type-curveaccuracy) | Yes |  |  |
| ` path ` | ` array ` of ([` PaperSegment `](#output-json-schema-type-papersegment)) | Yes |  |  |
| ` visibility ` | ` string ` | Yes | \`visible\` or \`hidden\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ScaleResult

` object `

The scale the view was drawn at.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` factor ` | ` number ` | Yes |  | format: ` "double" ` |
| ` fitted ` | ` boolean ` | Yes | Whether the scale was worked out to fit the sheet rather than given. |  |
| ` text ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SnapshotSheet

` object `

The page the view fits and centres on (A3 landscape at 300 dpi when not given).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dpi ` | ` number ` | No |  | minimum: ` 25.0 `; maximum: ` 2400.0 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` orientation ` | ` string ` | No |  | enum: ` ["landscape", "portrait"] ` |
| ` size ` | ` object ` \| ` object ` | No |  |  |


#### Output JSON Schema type SourceResult

` object `

What the view was drawn from.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` timeline_at_end ` | ` boolean ` | Yes | Whether the timeline marker is at the end; otherwise the view shows the rolled-back model. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ThreadPieceResult

` object `

A run of a thread line at one visibility, in paper millimetres.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` array ` of ([` PaperSegment `](#output-json-schema-type-papersegment)) | Yes |  |  |
| ` stroke ` | ` string ` | Yes | \`root\`: the root diameter's line, drawn thin (a three-quarter arc seen end on); \`limit\`: the line across where the thread stops inside its face. |  |
| ` visibility ` | ` string ` | Yes | \`visible\` or \`hidden\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ThreadResult

` object `

One cosmetic thread's lines in a view.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | Its body's name in its definition. |  |
| ` occurrence ` | ` array ` of (` integer `) | Yes | The occurrences that place its body, from the design's root. |  |
| ` pieces ` | ` array ` of ([` ThreadPieceResult `](#output-json-schema-type-threadpieceresult)) | Yes |  |  |
| ` reference ` | ` boolean ` | Yes | Whether the body is a reference part. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ViewPaperScene

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` groups ` | ` array ` of (` object `) | Yes |  |  |
| ` size_mm ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ViewResult

` object `

The view's basis as resolved: its name when it has one, the line of sight and the paper axes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` direction ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` x ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` y ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` named ` | ` string \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BoxResult": {
      "description": "A box on the sheet, in paper millimetres.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "min": {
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
        "min",
        "max"
      ],
      "type": "object"
    },
    "CurveAccuracy": {
      "anyOf": [
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "analytic"
            }
          },
          "required": [
            "kind"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "bounded"
            },
            "max_deviation_mm": {
              "minimum": 0,
              "type": "number"
            }
          },
          "required": [
            "kind",
            "max_deviation_mm"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "sampled"
            },
            "max_sample_deviation_mm": {
              "minimum": 0,
              "type": "number"
            }
          },
          "required": [
            "kind",
            "max_sample_deviation_mm"
          ],
          "type": "object"
        }
      ]
    },
    "ExtentsResult": {
      "description": "A view's extents on its own plane, in model millimetres.",
      "properties": {
        "error_mm": {
          "description": "How far the display mesh may lie inside a curved face: the largest display tolerance. For cut\nfaces, how far a free-form edge may lie outside the box.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "min": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "provenance": {
          "description": "`display_mesh`, `flat_pattern` or `cut_faces`; with a placeholder, why: `past_walk_limit`,\n`no_bodies`, `not_placed`, `nothing_chosen`, `no_flat`, `cut_away`, `not_cut`, `no_cut_faces`\nor `tessellation_failed`.",
          "type": "string"
        },
        "status": {
          "description": "`approximate`: measured on the display mesh, or on cut faces with a free-form edge; `exact`: a\nflat pattern view's flat, or cut faces; `placeholder`: nothing to measure, so the box is the\nplaceholder's.",
          "type": "string"
        }
      },
      "required": [
        "min",
        "max",
        "error_mm",
        "status",
        "provenance"
      ],
      "type": "object"
    },
    "LineResult": {
      "description": "One source's lines in a view: a placed body's edge or silhouette.",
      "properties": {
        "body": {
          "description": "Its body's name in its definition.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrences that place its body, from the design's root.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "pieces": {
          "items": {
            "$ref": "#/$defs/PieceResult"
          },
          "type": "array"
        },
        "reference": {
          "description": "Whether the body is a reference part: an occurrence on its path counts as reference.",
          "type": "boolean"
        },
        "source": {
          "$ref": "#/$defs/LineSourceResult"
        }
      },
      "required": [
        "occurrence",
        "body",
        "reference",
        "source",
        "pieces"
      ],
      "type": "object"
    },
    "LineSourceResult": {
      "description": "What drew a line: an edge of the body (as `model.edges` numbers them), or a silhouette across\none of its faces.",
      "oneOf": [
        {
          "properties": {
            "edge": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "edge",
              "type": "string"
            },
            "tangent": {
              "type": "boolean"
            }
          },
          "required": [
            "kind",
            "edge",
            "tangent"
          ],
          "type": "object"
        },
        {
          "properties": {
            "face": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "silhouette",
              "type": "string"
            }
          },
          "required": [
            "kind",
            "face"
          ],
          "type": "object"
        }
      ]
    },
    "LinesStatsResult": {
      "description": "What working out the lines cost, as the view DXF reports it.",
      "properties": {
        "bodies": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occlusion_ms": {
          "format": "double",
          "type": "number"
        },
        "prepare_ms": {
          "format": "double",
          "type": "number"
        },
        "projection_ms": {
          "format": "double",
          "type": "number"
        },
        "segments": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "shared_meshes": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "triangles": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "bodies",
        "shared_meshes",
        "triangles",
        "segments",
        "prepare_ms",
        "projection_ms",
        "occlusion_ms"
      ],
      "type": "object"
    },
    "LinesStatusResult": {
      "description": "What a view's lines are and how they were made.",
      "properties": {
        "chord_mm": {
          "description": "The chord asked for on paper, and of the meshes in model millimetres.",
          "format": "double",
          "type": "number"
        },
        "covered_pieces": {
          "description": "Pieces drawn where another source lay too.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "lines": {
          "description": "`exact` when no piece is sampled (analytic, or within a proven bound), else `approximate`.",
          "type": "string"
        },
        "model_chord_mm": {
          "format": "double",
          "type": "number"
        },
        "provenance": {
          "description": "`hidden_lines` (every body drawn from its exact curves and surfaces), `mesh_projection` (every\nbody from its mesh) or `hidden_lines_and_mesh_projection`.",
          "type": "string"
        },
        "uncertain_pieces": {
          "description": "Exact pieces whose visibility couldn't be told, drawn as visible (none from the meshes).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "lines",
        "provenance",
        "chord_mm",
        "model_chord_mm",
        "uncertain_pieces",
        "covered_pieces"
      ],
      "type": "object"
    },
    "MeasurementResult": {
      "description": "A value read on a view.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "foreshortened": {
          "description": "A measured line isn't parallel to the view's plane, so the model's value differs.",
          "type": "boolean"
        },
        "kind": {
          "description": "`linear`, `aligned`, `angle` or `radius`.",
          "type": "string"
        },
        "label": {
          "type": "string"
        },
        "meaning": {
          "description": "Always `projected`: as the view shows it.",
          "type": "string"
        },
        "paper_mm": {
          "description": "That length on paper, at the view's scale.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "status": {
          "description": "`exact`, or `approximate` for an edge found again only by its pieces.",
          "type": "string"
        },
        "value_mm": {
          "description": "A length, in model millimetres.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "value_rad": {
          "description": "An angle, in radians.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "kind",
        "label",
        "meaning",
        "foreshortened",
        "status"
      ],
      "type": "object"
    },
    "PaperSegment": {
      "anyOf": [
        {
          "additionalProperties": false,
          "properties": {
            "a": {
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "b": {
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "line"
            }
          },
          "required": [
            "type",
            "a",
            "b"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "center": {
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "radius": {
              "type": "number"
            },
            "start": {
              "type": "number"
            },
            "sweep": {
              "type": "number"
            },
            "type": {
              "const": "arc"
            }
          },
          "required": [
            "type",
            "center",
            "radius",
            "start",
            "sweep"
          ],
          "type": "object"
        }
      ]
    },
    "PictureResult": {
      "description": "A view's picture: the pixel grid of its boundary at the sheet's dpi, rounded outward.",
      "properties": {
        "dpi": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "pixels": {
          "items": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "rect_mm": {
          "$ref": "#/$defs/BoxResult"
        }
      },
      "required": [
        "pixels",
        "dpi",
        "rect_mm"
      ],
      "type": "object"
    },
    "PieceResult": {
      "description": "A run of a line at one visibility, on the sheet.",
      "properties": {
        "accuracy": {
          "$ref": "#/$defs/CurveAccuracy"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "items": {
            "$ref": "#/$defs/PaperSegment"
          },
          "type": "array"
        },
        "visibility": {
          "description": "`visible` or `hidden`.",
          "type": "string"
        }
      },
      "required": [
        "visibility",
        "path",
        "accuracy"
      ],
      "type": "object"
    },
    "ScaleResult": {
      "description": "The scale the view was drawn at.",
      "properties": {
        "factor": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fitted": {
          "description": "Whether the scale was worked out to fit the sheet rather than given.",
          "type": "boolean"
        },
        "text": {
          "type": "string"
        }
      },
      "required": [
        "text",
        "factor",
        "fitted"
      ],
      "type": "object"
    },
    "SnapshotSheet": {
      "additionalProperties": false,
      "description": "The page the view fits and centres on (A3 landscape at 300 dpi when not given).",
      "properties": {
        "dpi": {
          "maximum": 2400.0,
          "minimum": 25.0,
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "orientation": {
          "enum": [
            "landscape",
            "portrait"
          ],
          "type": "string"
        },
        "size": {
          "anyOf": [
            {
              "additionalProperties": false,
              "properties": {
                "standard": {
                  "enum": [
                    "a0",
                    "a1",
                    "a2",
                    "a3",
                    "a4",
                    "a5",
                    "letter",
                    "legal",
                    "ansi_a",
                    "ansi_b",
                    "ansi_c",
                    "ansi_d",
                    "ansi_e",
                    "ansi_f",
                    "arch_a",
                    "arch_b",
                    "arch_c",
                    "arch_d",
                    "arch_e",
                    "arch_e1",
                    "a0x2",
                    "a0x3",
                    "a1x3",
                    "a1x4",
                    "a2x3",
                    "a2x4",
                    "a2x5",
                    "a3x3",
                    "a3x4",
                    "a3x5",
                    "a3x6",
                    "a3x7",
                    "a4x3",
                    "a4x4",
                    "a4x5",
                    "a4x6",
                    "a4x7",
                    "a4x8",
                    "a4x9"
                  ],
                  "type": "string"
                }
              },
              "required": [
                "standard"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "custom": {
                  "additionalProperties": false,
                  "properties": {
                    "sides_mm": {
                      "items": {
                        "exclusiveMinimum": 0,
                        "type": "number"
                      },
                      "maxItems": 2,
                      "minItems": 2,
                      "type": "array"
                    }
                  },
                  "required": [
                    "sides_mm"
                  ],
                  "type": "object"
                }
              },
              "required": [
                "custom"
              ],
              "type": "object"
            }
          ]
        }
      },
      "type": "object"
    },
    "SourceResult": {
      "description": "What the view was drawn from.",
      "properties": {
        "bodies": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "timeline_at_end": {
          "description": "Whether the timeline marker is at the end; otherwise the view shows the rolled-back model.",
          "type": "boolean"
        }
      },
      "required": [
        "bodies",
        "timeline_at_end"
      ],
      "type": "object"
    },
    "ThreadPieceResult": {
      "description": "A run of a thread line at one visibility, in paper millimetres.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "items": {
            "$ref": "#/$defs/PaperSegment"
          },
          "type": "array"
        },
        "stroke": {
          "description": "`root`: the root diameter's line, drawn thin (a three-quarter arc seen end on); `limit`: the\nline across where the thread stops inside its face.",
          "type": "string"
        },
        "visibility": {
          "description": "`visible` or `hidden`.",
          "type": "string"
        }
      },
      "required": [
        "stroke",
        "visibility",
        "path"
      ],
      "type": "object"
    },
    "ThreadResult": {
      "description": "One cosmetic thread's lines in a view.",
      "properties": {
        "body": {
          "description": "Its body's name in its definition.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrences that place its body, from the design's root.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "pieces": {
          "items": {
            "$ref": "#/$defs/ThreadPieceResult"
          },
          "type": "array"
        },
        "reference": {
          "description": "Whether the body is a reference part.",
          "type": "boolean"
        }
      },
      "required": [
        "occurrence",
        "body",
        "reference",
        "pieces"
      ],
      "type": "object"
    },
    "ViewPaperScene": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "groups": {
          "items": {
            "additionalProperties": false,
            "properties": {
              "items": {
                "items": {
                  "additionalProperties": false,
                  "properties": {
                    "closed": {
                      "type": "boolean"
                    },
                    "kind": {
                      "const": "stroke"
                    },
                    "path": {
                      "items": {
                        "$ref": "#/$defs/PaperSegment"
                      },
                      "type": "array"
                    },
                    "pattern": {
                      "additionalProperties": false,
                      "properties": {
                        "lengths_mm": {
                          "items": {
                            "exclusiveMinimum": 0,
                            "maximum": 1000.0,
                            "type": "number"
                          },
                          "maxItems": 12,
                          "minItems": 2,
                          "type": "array"
                        },
                        "phase_mm": {
                          "minimum": 0,
                          "type": "number"
                        }
                      },
                      "required": [
                        "lengths_mm",
                        "phase_mm"
                      ],
                      "type": "object"
                    },
                    "width_mm": {
                      "exclusiveMinimum": 0,
                      "type": "number"
                    }
                  },
                  "required": [
                    "kind",
                    "path",
                    "closed",
                    "width_mm"
                  ],
                  "type": "object"
                },
                "type": "array"
              },
              "kind": {
                "enum": [
                  "view"
                ]
              },
              "object": {
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "object",
              "kind",
              "items"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "size_mm": {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "size_mm",
        "groups"
      ],
      "type": "object"
    },
    "ViewResult": {
      "description": "The view's basis as resolved: its name when it has one, the line of sight and the paper axes.",
      "properties": {
        "direction": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "named": {
          "type": [
            "string",
            "null"
          ]
        },
        "origin": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "x": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "y": {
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
        "direction",
        "x",
        "y",
        "origin"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.view.snapshot` returns.",
  "properties": {
    "boundary_mm": {
      "$ref": "#/$defs/BoxResult",
      "description": "The view's box on the sheet: `position_mm` at its centre, the extents at the scale."
    },
    "extents": {
      "$ref": "#/$defs/ExtentsResult"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "lines": {
      "description": "Each placed source's lines, in placement order, then edges before silhouettes.",
      "items": {
        "$ref": "#/$defs/LineResult"
      },
      "type": "array"
    },
    "measurements": {
      "description": "What `measure` asked for, in its order.",
      "items": {
        "$ref": "#/$defs/MeasurementResult"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "picture": {
      "anyOf": [
        {
          "$ref": "#/$defs/PictureResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "The view's picture, when something in it is shaded."
    },
    "position_mm": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "reference_style": {
      "type": "string"
    },
    "scale": {
      "$ref": "#/$defs/ScaleResult"
    },
    "scene": {
      "anyOf": [
        {
          "$ref": "#/$defs/ViewPaperScene"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `scene: true`: the lines as a paper scene of the sheet."
    },
    "sheet": {
      "$ref": "#/$defs/SnapshotSheet",
      "description": "The sheet the view is placed on, its defaults filled in."
    },
    "source": {
      "$ref": "#/$defs/SourceResult"
    },
    "stats": {
      "$ref": "#/$defs/LinesStatsResult"
    },
    "status": {
      "$ref": "#/$defs/LinesStatusResult"
    },
    "threads": {
      "description": "Each cosmetic thread's lines, in placement order: drawn by ISO 6410's convention where the\nview drew the thread's crest, and seen where that crest is seen.",
      "items": {
        "$ref": "#/$defs/ThreadResult"
      },
      "type": "array"
    },
    "view": {
      "$ref": "#/$defs/ViewResult"
    },
    "visual_style": {
      "type": "string"
    }
  },
  "required": [
    "view",
    "scale",
    "position_mm",
    "sheet",
    "visual_style",
    "reference_style",
    "extents",
    "boundary_mm",
    "lines",
    "threads",
    "status",
    "stats",
    "source"
  ],
  "title": "SnapshotResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view?: front (default), back, top, bottom, left, right, iso (= iso_front_right), iso_front_left, iso_back_right, iso_back_left, {direction, up, origin?}, or {saved: name}, the way the design's named view of that name (view.list) looks now, without its zoom or perspective; scale?: "paper:model" such as "1:2" (default: the largest preset scale at which it keeps the room two rows of dimensions take to the sheet's drawing border); position_mm?: [x, y] for the view's centre on the sheet (default the sheet's centre); sheet?: {size: {standard: a3} or {custom: {sides_mm: [w, h]}}, orientation?: landscape|portrait, dpi?: 25..2400} (default A3 landscape, 300 dpi); visual_style?, reference_style?: visible (default), visible_hidden, shaded, shaded_visible or unlit_visible (assigned colours without lighting, with visible edges); snapshots do not support shaded_visible_hidden; reference_hides_model?: false; reference_shown_percent?: 0..100, how far the box grows from the model's towards holding its reference parts, each side on its own (0, the default: the model's box; 100: holds them all); tangent_edges?: hide (default) or show; chord_mm?: 0.001..1 paper mm the lines are sampled at (default 0.01); max_error_mm?: the accuracy the lines must certify on paper (refused while a piece is sampled, as the mesh's are, or bounded past it); scene?: true adds the lines as a paper scene of the sheet, hidden lines dashed under the visible ones; source?: {occurrences: [[ids…]]}, the occurrence subtrees drawn ([] the design's own bodies; default every body); hide?: [[ids…]], subtrees left out; hide_bodies?: [{path: [ids…] (default [], the design's own bodies), body: its definition's body name}], single bodies of a part left out, each one the design places there; shows?: all (default: every body, whatever the browser shows) or design (only the bodies the design shows: the browser's eyes on bodies, placements, folders and groups, isolation included); at most 1000 paths in each and 4096 ids in all. measure?: up to 100 values to read on the view, each {linear: {along: x|y, from, to}}, {aligned: {from, to}} (model points), {angle: {edge: [a, b], from: horizontal|vertical|[c, d]}} or {radius: {edge}} (an edge as drawing.dimension.add takes it, which the view must see face on), with units?: mm|cm|m|in|ft (default the design's) and decimals?: 0..6 (default 2) for their labels; the reply then has measurements: [{kind, value_mm and paper_mm, or value_rad, label, meaning: projected, foreshortened, status: exact|approximate}]. Every body the design places, whatever the browser shows, unless shows: design. Returns {view, scale: {text, factor, fitted}, position_mm, sheet, extents (model mm on the view's plane), boundary_mm (on the sheet), lines: [{occurrence, body, reference, source: {kind: edge, edge, tangent} or {kind: silhouette, face}, pieces: [{visibility, path: [paper mm lines, and arcs for circles facing the view], accuracy}]}], status: {lines: exact|approximate, provenance: hidden_lines|mesh_projection|hidden_lines_and_mesh_projection, chord_mm, model_chord_mm, uncertain_pieces, covered_pieces}, stats, scene (with scene: true: {size_mm, groups: [{object: 0, kind: view, items: [{kind: stroke, path, closed, width_mm}]}]}), picture? ({pixels: [w, h], dpi, rect_mm} when something is shaded: the boundary's pixel grid at sheet.dpi or 1200, the lower, which dpi gives), source}. Read-only: saves nothing.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "drawing.view.snapshot",
  "label": "Drawing View Snapshot",
  "panel": "",
  "params": "view?: front (default), back, top, bottom, left, right, iso (= iso_front_right), iso_front_left, iso_back_right, iso_back_left, {direction, up, origin?}, or {saved: name}, the way the design's named view of that name (view.list) looks now, without its zoom or perspective; scale?: \"paper:model\" such as \"1:2\" (default: the largest preset scale at which it keeps the room two rows of dimensions take to the sheet's drawing border); position_mm?: [x, y] for the view's centre on the sheet (default the sheet's centre); sheet?: {size: {standard: a3} or {custom: {sides_mm: [w, h]}}, orientation?: landscape|portrait, dpi?: 25..2400} (default A3 landscape, 300 dpi); visual_style?, reference_style?: visible (default), visible_hidden, shaded, shaded_visible or unlit_visible (assigned colours without lighting, with visible edges); snapshots do not support shaded_visible_hidden; reference_hides_model?: false; reference_shown_percent?: 0..100, how far the box grows from the model's towards holding its reference parts, each side on its own (0, the default: the model's box; 100: holds them all); tangent_edges?: hide (default) or show; chord_mm?: 0.001..1 paper mm the lines are sampled at (default 0.01); max_error_mm?: the accuracy the lines must certify on paper (refused while a piece is sampled, as the mesh's are, or bounded past it); scene?: true adds the lines as a paper scene of the sheet, hidden lines dashed under the visible ones; source?: {occurrences: [[ids…]]}, the occurrence subtrees drawn ([] the design's own bodies; default every body); hide?: [[ids…]], subtrees left out; hide_bodies?: [{path: [ids…] (default [], the design's own bodies), body: its definition's body name}], single bodies of a part left out, each one the design places there; shows?: all (default: every body, whatever the browser shows) or design (only the bodies the design shows: the browser's eyes on bodies, placements, folders and groups, isolation included); at most 1000 paths in each and 4096 ids in all. measure?: up to 100 values to read on the view, each {linear: {along: x|y, from, to}}, {aligned: {from, to}} (model points), {angle: {edge: [a, b], from: horizontal|vertical|[c, d]}} or {radius: {edge}} (an edge as drawing.dimension.add takes it, which the view must see face on), with units?: mm|cm|m|in|ft (default the design's) and decimals?: 0..6 (default 2) for their labels; the reply then has measurements: [{kind, value_mm and paper_mm, or value_rad, label, meaning: projected, foreshortened, status: exact|approximate}]. Every body the design places, whatever the browser shows, unless shows: design. Returns {view, scale: {text, factor, fitted}, position_mm, sheet, extents (model mm on the view's plane), boundary_mm (on the sheet), lines: [{occurrence, body, reference, source: {kind: edge, edge, tangent} or {kind: silhouette, face}, pieces: [{visibility, path: [paper mm lines, and arcs for circles facing the view], accuracy}]}], status: {lines: exact|approximate, provenance: hidden_lines|mesh_projection|hidden_lines_and_mesh_projection, chord_mm, model_chord_mm, uncertain_pieces, covered_pieces}, stats, scene (with scene: true: {size_mm, groups: [{object: 0, kind: view, items: [{kind: stroke, path, closed, width_mm}]}]}), picture? ({pixels: [w, h], dpi, rect_mm} when something is shaded: the boundary's pixel grid at sheet.dpi or 1200, the lower, which dpi gives), source}. Read-only: saves nothing.",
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | input: modified, output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
