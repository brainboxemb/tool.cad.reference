{
  "referenceBackend": "solidcraft",
  "referenceCategory": "frame",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "frame.profile.insert",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/frame.profile.insert.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/frame.profile.insert.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/frame.profile.insert.json)

## Input JSON Schema

Draw a built-in profile into a sketch as lines and arcs, placed by its anchor and turned about it. A tube's inside is drawn too, so the wall is one profile. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` profile ` | [` ProfileParam `](#input-json-schema-type-profileparam) | Yes | The profile, as \`frame.profile.list\` describes the kinds. |  |
| ` anchor ` | [` AnchorParam `](#input-json-schema-type-anchorparam) \| ` null ` | No | The profile point that is placed on \`at\`. Default: origin. |  |
| ` angle ` | [` Radians `](#input-json-schema-type-radians) \| ` null ` | No | How far the profile turns about the anchor, in radians counter-clockwise (not degrees). Default: 0. |  |
| ` at ` | [` Point2 `](#input-json-schema-type-point2) \| ` null ` | No | Where the anchor goes, in sketch mm. Default: the origin. |  |
| ` fixed ` | ` boolean \| null ` | No | Lock the curves, so that solving the sketch keeps the shape. Default: true. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch to draw in, by id or name. Default: the sketch being edited. |  |


### Structure: ` anchor `

- ` anyOf 1 ` — [` AnchorParam `](#input-json-schema-type-anchorparam)
- ` anyOf 2 ` — ` null `

### Structure: ` angle `

- ` anyOf 1 ` — [` Radians `](#input-json-schema-type-radians)
- ` anyOf 2 ` — ` null `

### Structure: ` at `

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AnchorParam

` string `

The profile point that is placed: its origin (the default; a built-in profile's centre), \`center\` (its bounding box's centre), \`centroid\`, or a corner or edge middle of its bounding box. enum: ` ["origin", "center", "centroid", "top_left", "top", "top_right", "left", "right", "bottom_left", "bottom", "bottom_right"] `


#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type ProfileParam

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

A built-in profile: \{"kind": bar \| round\_bar \| rect\_tube \| round\_tube \| angle \| channel \| i\_beam, …its dimensions\}. Each dimension is a number in the design's units or a length expression over its parameters ("tube\_wall", "2 in"); a channel's \`flange\_slope\` is an angle, a number of degrees or an angle expression. \`frame.profile.list\` gives each kind's dimensions and an example. A dimension that is left out and isn't required takes a default worked out from the profile's size. Or a standard steel size by name, \{"size": "RSC 203x89"\}, alone: it brings its own dimensions (\`frame.profile.list\` lists the sizes).

- ` anyOf 1 ` — ` object `
    - ` corner_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` height ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` kind ` — ` enum ` (required in this object): enum: ` ["bar"] `
    - ` width ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
- ` anyOf 2 ` — ` object `
    - ` diameter ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` kind ` — ` enum ` (required in this object): enum: ` ["round_bar"] `
- ` anyOf 3 ` — ` object `
    - ` height ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` inner_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` kind ` — ` enum ` (required in this object): enum: ` ["rect_tube"] `
    - ` outer_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` wall ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` width ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
- ` anyOf 4 ` — ` object `
    - ` diameter ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` kind ` — ` enum ` (required in this object): enum: ` ["round_tube"] `
    - ` wall ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
- ` anyOf 5 ` — ` object `
    - ` height ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` kind ` — ` enum ` (required in this object): enum: ` ["angle"] `
    - ` root_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` thickness ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` toe_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` width ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
- ` anyOf 6 ` — ` object `
    - ` flange ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` flange_slope ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` height ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` kind ` — ` enum ` (required in this object): enum: ` ["channel"] `
    - ` root_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` toe_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` web ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` width ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
- ` anyOf 7 ` — ` object `
    - ` flange ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` height ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` kind ` — ` enum ` (required in this object): enum: ` ["i_beam"] `
    - ` root_radius ` — ` number ` \| ` string `
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` web ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
    - ` width ` — ` number ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` number `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
- ` anyOf 8 ` — ` object `
    - ` kind ` — ` enum `: enum: ` ["bar", "round_bar", "rect_tube", "round_tube", "angle", "channel", "i_beam"] `
    - ` size ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 64 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Radians

` number `

An angle in radians, counter-clockwise: a number of at most 1e6 in size. minimum: ` -1000000.0 `; maximum: ` 1000000.0 `


#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AnchorParam": {
      "description": "The profile point that is placed: its origin (the default; a built-in profile's centre), `center` (its bounding box's centre), `centroid`, or a corner or edge middle of its bounding box.",
      "enum": [
        "origin",
        "center",
        "centroid",
        "top_left",
        "top",
        "top_right",
        "left",
        "right",
        "bottom_left",
        "bottom",
        "bottom_right"
      ],
      "type": "string"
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
    "ProfileParam": {
      "anyOf": [
        {
          "additionalProperties": false,
          "properties": {
            "corner_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "height": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "kind": {
              "enum": [
                "bar"
              ]
            },
            "width": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "kind",
            "width",
            "height"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "diameter": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "kind": {
              "enum": [
                "round_bar"
              ]
            }
          },
          "required": [
            "kind",
            "diameter"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "height": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "inner_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "kind": {
              "enum": [
                "rect_tube"
              ]
            },
            "outer_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "wall": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "width": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "kind",
            "width",
            "height",
            "wall"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "diameter": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "kind": {
              "enum": [
                "round_tube"
              ]
            },
            "wall": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "kind",
            "diameter",
            "wall"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "height": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "kind": {
              "enum": [
                "angle"
              ]
            },
            "root_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "thickness": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "toe_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "width": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "kind",
            "width",
            "height",
            "thickness"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "flange": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "flange_slope": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "height": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "kind": {
              "enum": [
                "channel"
              ]
            },
            "root_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "toe_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "web": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "width": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "kind",
            "height",
            "width",
            "web",
            "flange"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "flange": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "height": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "kind": {
              "enum": [
                "i_beam"
              ]
            },
            "root_radius": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "web": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            },
            "width": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "kind",
            "height",
            "width",
            "web",
            "flange"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "enum": [
                "bar",
                "round_bar",
                "rect_tube",
                "round_tube",
                "angle",
                "channel",
                "i_beam"
              ]
            },
            "size": {
              "maxLength": 64,
              "minLength": 1,
              "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
              "type": "string"
            }
          },
          "required": [
            "size"
          ],
          "type": "object"
        }
      ],
      "description": "A built-in profile: {\"kind\": bar | round_bar | rect_tube | round_tube | angle | channel | i_beam, …its dimensions}. Each dimension is a number in the design's units or a length expression over its parameters (\"tube_wall\", \"2 in\"); a channel's `flange_slope` is an angle, a number of degrees or an angle expression. `frame.profile.list` gives each kind's dimensions and an example. A dimension that is left out and isn't required takes a default worked out from the profile's size. Or a standard steel size by name, {\"size\": \"RSC 203x89\"}, alone: it brings its own dimensions (`frame.profile.list` lists the sizes)."
    },
    "Radians": {
      "description": "An angle in radians, counter-clockwise: a number of at most 1e6 in size.",
      "maximum": 1000000.0,
      "minimum": -1000000.0,
      "type": "number"
    },
    "SketchTarget": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "The sketch: its feature id or its name (default: the one being edited)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draw a built-in profile into a sketch as lines and arcs, placed by its anchor and turned about\nit. A tube's inside is drawn too, so the wall is one profile. One undo step.",
  "properties": {
    "anchor": {
      "anyOf": [
        {
          "$ref": "#/$defs/AnchorParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "The profile point that is placed on `at`. Default: origin."
    },
    "angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/Radians"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far the profile turns about the anchor, in radians counter-clockwise (not degrees).\nDefault: 0."
    },
    "at": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where the anchor goes, in sketch mm. Default: the origin."
    },
    "fixed": {
      "default": null,
      "description": "Lock the curves, so that solving the sketch keeps the shape. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "profile": {
      "$ref": "#/$defs/ProfileParam",
      "description": "The profile, as `frame.profile.list` describes the kinds."
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch to draw in, by id or name. Default: the sketch being edited."
    }
  },
  "required": [
    "profile"
  ],
  "title": "ProfileInsertParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`frame.profile.insert\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` created ` | [` CreatedIds `](#output-json-schema-type-createdids) | Yes | What the insertion added to the sketch. |  |
| ` section ` | [` ProfileSection `](#output-json-schema-type-profilesection) | Yes | The inserted profile's section, as \`frame.profile.properties\` reports it. |  |
| ` sketch ` | [` SketchSolve `](#output-json-schema-type-sketchsolve) \| ` null ` | Yes | The sketch's solve, or null when it was not solved again. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchSolve `](#output-json-schema-type-sketchsolve)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type CreatedIds

` object `

The ids of what a sketch edit added, stable and never reused.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | The constraints added, dimensions apart. |  |
| ` curves ` | ` array ` of (` string `) | Yes | The curves added. |  |
| ` dimensions ` | ` array ` of (` string `) | Yes | The dimensions added. |  |
| ` points ` | ` array ` of (` string `) | Yes | The points added. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` wires ` | ` array ` of (` string `) | No | The wires added. Left out when there are none. |  |


#### Output JSON Schema type ProfileOut

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

A built-in profile: \{"kind", …its dimensions\}, each in mm but a channel's \`flange\_slope\`, in degrees.

- ` anyOf 1 ` — ` object `
    - ` corner_radius ` — ` number `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` height ` — ` number ` (required in this object)
    - ` kind ` — ` enum ` (required in this object): enum: ` ["bar"] `
    - ` width ` — ` number ` (required in this object)
- ` anyOf 2 ` — ` object `
    - ` diameter ` — ` number ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` enum ` (required in this object): enum: ` ["round_bar"] `
- ` anyOf 3 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` height ` — ` number ` (required in this object)
    - ` inner_radius ` — ` number `
    - ` kind ` — ` enum ` (required in this object): enum: ` ["rect_tube"] `
    - ` outer_radius ` — ` number `
    - ` wall ` — ` number ` (required in this object)
    - ` width ` — ` number ` (required in this object)
- ` anyOf 4 ` — ` object `
    - ` diameter ` — ` number ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` enum ` (required in this object): enum: ` ["round_tube"] `
    - ` wall ` — ` number ` (required in this object)
- ` anyOf 5 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` height ` — ` number ` (required in this object)
    - ` kind ` — ` enum ` (required in this object): enum: ` ["angle"] `
    - ` root_radius ` — ` number `
    - ` thickness ` — ` number ` (required in this object)
    - ` toe_radius ` — ` number `
    - ` width ` — ` number ` (required in this object)
- ` anyOf 6 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` flange ` — ` number ` (required in this object)
    - ` flange_slope ` — ` number `
    - ` height ` — ` number ` (required in this object)
    - ` kind ` — ` enum ` (required in this object): enum: ` ["channel"] `
    - ` root_radius ` — ` number `
    - ` toe_radius ` — ` number `
    - ` web ` — ` number ` (required in this object)
    - ` width ` — ` number ` (required in this object)
- ` anyOf 7 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` flange ` — ` number ` (required in this object)
    - ` height ` — ` number ` (required in this object)
    - ` kind ` — ` enum ` (required in this object): enum: ` ["i_beam"] `
    - ` root_radius ` — ` number `
    - ` web ` — ` number ` (required in this object)
    - ` width ` — ` number ` (required in this object)

#### Output JSON Schema type ProfileSection

` object `

A profile's section, as \`frame.profile.properties\` and \`frame.profile.insert\` report it. Lengths are in mm, areas in mm² and second moments in mm⁴.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area ` | ` number ` | Yes | The section's area, mm². | format: ` "double" ` |
| ` centroid ` | ` array ` of (` number `) | Yes | The centroid \[x, y\], mm, in the profile's own plane (x across, y up) from the centre of its bounding box. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` height ` | ` number ` | Yes | The bounding box's height, mm. | format: ` "double" ` |
| ` ixx ` | ` number ` | Yes | ∫ y² dA about the centroid: bending about the x axis, mm⁴. | format: ` "double" ` |
| ` ixy ` | ` number ` | Yes | ∫ x·y dA about the centroid, mm⁴. | format: ` "double" ` |
| ` iyy ` | ` number ` | Yes | ∫ x² dA about the centroid: bending about the y axis, mm⁴. | format: ` "double" ` |
| ` profile ` | [` ProfileOut `](#output-json-schema-type-profileout) | Yes | The profile with every default filled in. |  |
| ` width ` | ` number ` | Yes | The bounding box's width, mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` mass_per_m ` | ` number \| null ` | No | With a \`density\`: the mass of a metre of the profile, kg/m. | format: ` "double" ` |
| ` size ` | ` string \| null ` | No | The standard size it is, by name, when it was given as one. |  |


#### Output JSON Schema type SketchSolve

` object `

The sketch's solve after an edit.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | The degrees of freedom left, a sketch's drawn 3D curves' included (#10608). | minimum: ` 0 `; format: ` "uint" ` |
| ` solved ` | ` boolean ` | Yes | Whether the constraints solved, keeping the sketch's orientation. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` planar_dof ` | ` integer \| null ` | No | For a sketch with drawn 3D curves, or with infinite lines whose points slide along them: the planar sketch's own degrees of freedom, each such point's slide counted (#28843). | minimum: ` 0 `; format: ` "uint" ` |
| ` wires_solved ` | ` boolean \| null ` | No | For a sketch with drawn 3D curves: whether its 3D constraints hold. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CreatedIds": {
      "description": "The ids of what a sketch edit added, stable and never reused.",
      "properties": {
        "constraints": {
          "description": "The constraints added, dimensions apart.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "The curves added.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "The dimensions added.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "points": {
          "description": "The points added.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The wires added. Left out when there are none.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    },
    "ProfileOut": {
      "anyOf": [
        {
          "additionalProperties": false,
          "properties": {
            "corner_radius": {
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "height": {
              "type": "number"
            },
            "kind": {
              "enum": [
                "bar"
              ]
            },
            "width": {
              "type": "number"
            }
          },
          "required": [
            "kind",
            "width",
            "height"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "diameter": {
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "enum": [
                "round_bar"
              ]
            }
          },
          "required": [
            "kind",
            "diameter"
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
            "height": {
              "type": "number"
            },
            "inner_radius": {
              "type": "number"
            },
            "kind": {
              "enum": [
                "rect_tube"
              ]
            },
            "outer_radius": {
              "type": "number"
            },
            "wall": {
              "type": "number"
            },
            "width": {
              "type": "number"
            }
          },
          "required": [
            "kind",
            "width",
            "height",
            "wall"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "diameter": {
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "enum": [
                "round_tube"
              ]
            },
            "wall": {
              "type": "number"
            }
          },
          "required": [
            "kind",
            "diameter",
            "wall"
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
            "height": {
              "type": "number"
            },
            "kind": {
              "enum": [
                "angle"
              ]
            },
            "root_radius": {
              "type": "number"
            },
            "thickness": {
              "type": "number"
            },
            "toe_radius": {
              "type": "number"
            },
            "width": {
              "type": "number"
            }
          },
          "required": [
            "kind",
            "width",
            "height",
            "thickness"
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
            "flange": {
              "type": "number"
            },
            "flange_slope": {
              "type": "number"
            },
            "height": {
              "type": "number"
            },
            "kind": {
              "enum": [
                "channel"
              ]
            },
            "root_radius": {
              "type": "number"
            },
            "toe_radius": {
              "type": "number"
            },
            "web": {
              "type": "number"
            },
            "width": {
              "type": "number"
            }
          },
          "required": [
            "kind",
            "height",
            "width",
            "web",
            "flange"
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
            "flange": {
              "type": "number"
            },
            "height": {
              "type": "number"
            },
            "kind": {
              "enum": [
                "i_beam"
              ]
            },
            "root_radius": {
              "type": "number"
            },
            "web": {
              "type": "number"
            },
            "width": {
              "type": "number"
            }
          },
          "required": [
            "kind",
            "height",
            "width",
            "web",
            "flange"
          ],
          "type": "object"
        }
      ],
      "description": "A built-in profile: {\"kind\", …its dimensions}, each in mm but a channel's `flange_slope`, in degrees."
    },
    "ProfileSection": {
      "description": "A profile's section, as `frame.profile.properties` and `frame.profile.insert` report it.\nLengths are in mm, areas in mm² and second moments in mm⁴.",
      "properties": {
        "area": {
          "description": "The section's area, mm².",
          "format": "double",
          "type": "number"
        },
        "centroid": {
          "description": "The centroid [x, y], mm, in the profile's own plane (x across, y up) from the centre of its\nbounding box.",
          "items": {
            "format": "double",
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
        "height": {
          "description": "The bounding box's height, mm.",
          "format": "double",
          "type": "number"
        },
        "ixx": {
          "description": "∫ y² dA about the centroid: bending about the x axis, mm⁴.",
          "format": "double",
          "type": "number"
        },
        "ixy": {
          "description": "∫ x·y dA about the centroid, mm⁴.",
          "format": "double",
          "type": "number"
        },
        "iyy": {
          "description": "∫ x² dA about the centroid: bending about the y axis, mm⁴.",
          "format": "double",
          "type": "number"
        },
        "mass_per_m": {
          "description": "With a `density`: the mass of a metre of the profile, kg/m.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "profile": {
          "$ref": "#/$defs/ProfileOut",
          "description": "The profile with every default filled in."
        },
        "size": {
          "description": "The standard size it is, by name, when it was given as one.",
          "type": [
            "string",
            "null"
          ]
        },
        "width": {
          "description": "The bounding box's width, mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "profile",
        "area",
        "centroid",
        "ixx",
        "iyy",
        "ixy",
        "width",
        "height"
      ],
      "type": "object"
    },
    "SketchSolve": {
      "description": "The sketch's solve after an edit.",
      "properties": {
        "dof": {
          "description": "The degrees of freedom left, a sketch's drawn 3D curves' included (#10608).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "planar_dof": {
          "description": "For a sketch with drawn 3D curves, or with infinite lines whose points slide along\nthem: the planar sketch's own degrees of freedom, each such point's slide counted (#28843).",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "solved": {
          "description": "Whether the constraints solved, keeping the sketch's orientation.",
          "type": "boolean"
        },
        "wires_solved": {
          "description": "For a sketch with drawn 3D curves: whether its 3D constraints hold.",
          "type": [
            "boolean",
            "null"
          ]
        }
      },
      "required": [
        "solved",
        "dof"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `frame.profile.insert` returns.",
  "properties": {
    "created": {
      "$ref": "#/$defs/CreatedIds",
      "description": "What the insertion added to the sketch."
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
    "section": {
      "$ref": "#/$defs/ProfileSection",
      "description": "The inserted profile's section, as `frame.profile.properties` reports it."
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchSolve"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch's solve, or null when it was not solved again."
    }
  },
  "required": [
    "created",
    "section",
    "sketch"
  ],
  "title": "ProfileInsertResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
profile: {kind: bar|round_bar|rect_tube|round_tube|angle|channel|i_beam, …its dimensions: each a number in the design's units or a length expression over its parameters ("tube_wall", "2 in"); a channel's flange_slope is an angle (a number of degrees)} (frame.profile.list gives each kind's dimensions and an example; dimensions left out take defaults from the profile's size) | {size: a standard steel size by name, such as "RSC 203x89", "PFC 200x90x30", "RSA 50x50x5", "UA 100x50x8", "SHS 100x100x5", "RHS 200x100x6.3", "CHS 42.4x3.2", "IPE 200", "HEA 200" (or "HE 200 A") or "UPN 200" (frame.profile.list lists them), alone: it brings its dimensions}; at?: [x,y] (sketch mm, default the origin); anchor?: origin|center|centroid|top_left|top|top_right|left|right|bottom_left|bottom|bottom_right (the profile point placed on `at`: its origin, the default and a built-in profile's centre, its bounding box's centre, its centroid, or a corner or edge middle of its bounding box); angle?: radians, counter-clockwise; fixed?: bool (default true: the curves are locked, so solving the sketch keeps the shape); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns the section as frame.profile.properties does. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "import",
  "id": "frame.profile.insert",
  "label": "Insert Profile",
  "panel": "",
  "params": "profile: {kind: bar|round_bar|rect_tube|round_tube|angle|channel|i_beam, …its dimensions: each a number in the design's units or a length expression over its parameters (\"tube_wall\", \"2 in\"); a channel's flange_slope is an angle (a number of degrees)} (frame.profile.list gives each kind's dimensions and an example; dimensions left out take defaults from the profile's size) | {size: a standard steel size by name, such as \"RSC 203x89\", \"PFC 200x90x30\", \"RSA 50x50x5\", \"UA 100x50x8\", \"SHS 100x100x5\", \"RHS 200x100x6.3\", \"CHS 42.4x3.2\", \"IPE 200\", \"HEA 200\" (or \"HE 200 A\") or \"UPN 200\" (frame.profile.list lists them), alone: it brings its dimensions}; at?: [x,y] (sketch mm, default the origin); anchor?: origin|center|centroid|top_left|top|top_right|left|right|bottom_left|bottom|bottom_right (the profile point placed on `at`: its origin, the default and a built-in profile's centre, its bounding box's centre, its centroid, or a corner or edge middle of its bounding box); angle?: radians, counter-clockwise; fixed?: bool (default true: the curves are locked, so solving the sketch keeps the shape); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns the section as frame.profile.properties does. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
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
| 0.79.0 (current) | metadata changed | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
