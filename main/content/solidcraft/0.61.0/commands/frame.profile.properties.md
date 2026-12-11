{
  "referenceBackend": "solidcraft",
  "referenceCategory": "frame",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "frame.profile.properties",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/frame.profile.properties.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/frame.profile.properties.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/frame.profile.properties.json)

## Input JSON Schema

Work out a built-in profile's section: its area, centroid and second moments, about axes through the centroid, parallel to the profile's x and y.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` profile ` | [` ProfileParam `](#input-json-schema-type-profileparam) | Yes | The profile, as \`frame.profile.list\` describes the kinds. |  |
| ` density ` | [` Density `](#input-json-schema-type-density) \| ` null ` | No | The material's density, which adds \`mass\_per\_m\`. Default: none, and no \`mass\_per\_m\`. |  |


### Structure: ` density `

- ` anyOf 1 ` — [` Density `](#input-json-schema-type-density)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Density

` number `

A density in kg/m³: above 0 and at most 1e6. maximum: ` 1000000.0 `; exclusiveMinimum: ` 0 `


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

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Density": {
      "description": "A density in kg/m³: above 0 and at most 1e6.",
      "exclusiveMinimum": 0,
      "maximum": 1000000.0,
      "type": "number"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Work out a built-in profile's section: its area, centroid and second moments, about axes\nthrough the centroid, parallel to the profile's x and y.",
  "properties": {
    "density": {
      "anyOf": [
        {
          "$ref": "#/$defs/Density"
        },
        {
          "type": "null"
        }
      ],
      "description": "The material's density, which adds `mass_per_m`. Default: none, and no `mass_per_m`."
    },
    "profile": {
      "$ref": "#/$defs/ProfileParam",
      "description": "The profile, as `frame.profile.list` describes the kinds."
    }
  },
  "required": [
    "profile"
  ],
  "title": "ProfilePropertiesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`frame.profile.properties\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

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
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` size ` | ` string \| null ` | No | The standard size it is, by name, when it was given as one. |  |


### Structure: ` centroid `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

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

### Exact Output JSON Schema

```json
{
  "$defs": {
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `frame.profile.properties` returns.",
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
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
  "title": "ProfilePropertiesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
profile: {kind: bar|round_bar|rect_tube|round_tube|angle|channel|i_beam, …its dimensions: each a number in the design's units or a length expression over its parameters ("tube_wall", "2 in"); a channel's flange_slope is an angle (a number of degrees)} (frame.profile.list gives each kind's dimensions and an example; dimensions left out take defaults from the profile's size) | {size: a standard steel size by name, such as "RSC 203x89", "PFC 200x90x30", "RSA 50x50x5", "SHS 100x100x5", "RHS 200x100x6.3" or "CHS 42.4x3.2" (frame.profile.list lists them), alone: it brings its dimensions}; density?: kg/m³ (adds mass_per_m, kg/m). Returns profile (every default filled in), area (mm²), centroid [x,y] (mm, from the bounding box centre), ixx, iyy, ixy (mm⁴ about the centroid), width, height
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "frame.profile.properties",
  "label": "Profile Properties",
  "panel": "",
  "params": "profile: {kind: bar|round_bar|rect_tube|round_tube|angle|channel|i_beam, …its dimensions: each a number in the design's units or a length expression over its parameters (\"tube_wall\", \"2 in\"); a channel's flange_slope is an angle (a number of degrees)} (frame.profile.list gives each kind's dimensions and an example; dimensions left out take defaults from the profile's size) | {size: a standard steel size by name, such as \"RSC 203x89\", \"PFC 200x90x30\", \"RSA 50x50x5\", \"SHS 100x100x5\", \"RHS 200x100x6.3\" or \"CHS 42.4x3.2\" (frame.profile.list lists them), alone: it brings its dimensions}; density?: kg/m³ (adds mass_per_m, kg/m). Returns profile (every default filled in), area (mm²), centroid [x,y] (mm, from the bounding box centre), ixx, iyy, ixy (mm⁴ about the centroid), width, height",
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
| [0.57.0](../../0.57.0/commands/frame.profile.properties.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/frame.profile.properties.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/frame.profile.properties.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/frame.profile.properties.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/frame.profile.properties.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/frame.profile.properties.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/frame.profile.properties.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/frame.profile.properties.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/frame.profile.properties.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/frame.profile.properties.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/frame.profile.properties.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
