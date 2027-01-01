{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "solid.tab_slot",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/solid.tab_slot.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/solid.tab_slot.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/solid.tab_slot.json)

## Input JSON Schema

Tabs on the tab plates' edges where they meet the slot plates, and matching slots cut through the slot plates, for laser-cut or routed boxes and frames. Every tab plate is tried against every slot plate; a pair that cannot be cut is skipped and named in the reply. A sheet metal or mesh body is refused as a pick. A plate that is sheet metal when the feature is built (an earlier feature made it so) has its pairs skipped as waiting for the sheet metal route, not built yet (\`sheet\_route\_not\_built\`); one that is a mesh body then has its pairs skipped as \`not\_solid\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bit_diameter ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The router bit's diameter, more than 0: each relief is a round of this size. Needed with a \`relief\`, refused without one. A slot the bit is wider than is left out (\`bit\_too\_wide\`), as is one whose corner reliefs meet along a wall (\`reliefs\_meet\`). |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` clearance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The room at each end of a tab in its slot, along the edge, 0 or more. Default: 0.1 mm. |  |
| ` count ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | Tabs per stretch, a whole number 1 to 100. Not with \`spacing\`. Default: as many as fit. |  |
| ` end_distance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | From a stretch's end to the nearest tab, 0 or more. Default: the tab width. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` next_plate_key ` | ` integer \| null ` | No | The lowest key a new plate may get. The feature stores it, and Edit Feature sends it back, so an edit never hands out a removed plate's key again. Default: 1. | default: ` null `; minimum: ` 0 `; format: ` "uint32" ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` protrusion ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How far a tab stands out past the slot plate's far face. Default: 0. |  |
| ` relief ` | [` TabSlotReliefParam `](#input-json-schema-type-tabslotreliefparam) \| ` null ` | No | The router relief at the joint's inside corners: the slots' four corners and, with \`relief\_tab\_roots\`, each tab's two roots on the tab plate. Default: none (a laser joint). |  |
| ` relief_side ` | [` DogboneSideParam `](#input-json-schema-type-dogbonesideparam) \| ` null ` | No | T-bone relief only: which wall at each corner a relief bites. Default: longer. |  |
| ` relief_tab_roots ` | ` boolean \| null ` | No | Also relieve each tab's two roots on the tab plate. Only with a \`relief\`. Default: true. | default: ` null ` |
| ` seed ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | Seed of the tab width variation, a whole number from 0. The same seed gives the same widths. Default: 1000. |  |
| ` slot_plate_features ` | [` FeatureRefList `](#input-json-schema-type-featurereflist) \| ` null ` | No | Upstream features whose live created bodies are resolved as slot plates alongside \`slot\_plates\`, tracked across rebuilds as their body counts change. |  |
| ` slot_plates ` | ` array ` of ([` PlateParam `](#input-json-schema-type-plateparam)) | No | The plates that get slots, 1 to 64, each once. May be omitted when \`slot\_plate\_features\` is given. |  |
| ` spacing ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Center to center between tabs, more than 0. Not with \`count\`. |  |
| ` tab_plate_features ` | [` FeatureRefList `](#input-json-schema-type-featurereflist) \| ` null ` | No | Upstream features whose live created bodies are resolved as tab plates alongside \`tab\_plates\`, tracked across rebuilds as their body counts change. |  |
| ` tab_plates ` | ` array ` of ([` PlateParam `](#input-json-schema-type-plateparam)) | No | The plates that get tabs, 1 to 64, each once and not a slot plate. May be omitted when \`tab\_plate\_features\` is given. |  |
| ` tab_width ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | A tab's width, more than 0. Default: three times the tab plate's thickness. |  |
| ` thickness_clearance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The room each side of a tab's faces in its slot, across the tab plate's thickness, 0 or more. Default: the clearance. |  |
| ` tip_chamfer ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Chamfer the two outer corners of each tab's free end by this much, so the tabs enter the slots easily. Default: 0 (off). The slot is not chamfered. Refused at half the tab width or more, and at the tab's length or more. |  |
| ` width_jitter ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Vary each tab's width by up to this much either way, 0 or more. Default: 0 (off). A tab is never under a tenth of the tab width and the layout keeps its end distances and spaces; the slots follow the tabs, so both plates carry the same layout. |  |


### Structure: ` bit_diameter `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` clearance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` count `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` end_distance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` protrusion `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` relief `

- ` anyOf 1 ` — [` TabSlotReliefParam `](#input-json-schema-type-tabslotreliefparam)
- ` anyOf 2 ` — ` null `

### Structure: ` relief_side `

- ` anyOf 1 ` — [` DogboneSideParam `](#input-json-schema-type-dogbonesideparam)
- ` anyOf 2 ` — ` null `

### Structure: ` seed `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` slot_plate_features `

- ` anyOf 1 ` — [` FeatureRefList `](#input-json-schema-type-featurereflist)
- ` anyOf 2 ` — ` null `

### Structure: ` slot_plates `

- ` Array item ` — [` PlateParam `](#input-json-schema-type-plateparam)

### Structure: ` spacing `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` tab_plate_features `

- ` anyOf 1 ` — [` FeatureRefList `](#input-json-schema-type-featurereflist)
- ` anyOf 2 ` — ` null `

### Structure: ` tab_plates `

- ` Array item ` — [` PlateParam `](#input-json-schema-type-plateparam)

### Structure: ` tab_width `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` thickness_clearance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` tip_chamfer `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` width_jitter `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type DogboneSideParam

` string `

T-bone style only: which wall at each corner a relief bites, longer (the default; alias long) or shorter (alias short). Matching ignores case. enum: ` ["longer", "long", "shorter", "short"] `


#### Input JSON Schema type FeatureRefList

` integer \| string ` \| ` array ` of (` integer \| string `)

Upstream feature(s), by id or name, whose live created bodies are dynamically selected.

- ` anyOf 1 ` — ` integer \| string `: A feature by id (a whole number) or by name. minimum: ` 0 `
- ` anyOf 2 ` — ` array ` of (` integer \| string `): minItems: ` 0 `; maxItems: ` 10000 `
    - ` Array item ` — ` integer \| string `: A feature by id (a whole number) or by name. minimum: ` 0 `

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type NumberExpr

` number ` \| ` string `

A number with no unit, or an expression such as "k / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type PlateParam

` string ` \| ` object `

A plate: a body by name, or the body and a point that chooses between several contact planes of a pair.

- ` anyOf 1 ` — ` string `: The body's name.
- ` anyOf 2 ` — ` object `: The body, and a point near the contact plane to use.
    - ` body ` — ` string ` (required in this object)
    - ` key ` — ` integer \| null `: The plate's key, a whole number from 1 that names its tabs or slots and is kept on an edit. Default: the next free key. default: ` null `; minimum: ` 1 `; format: ` "uint32" `
    - ` near ` — [` Point3 `](#input-json-schema-type-point3) \| ` null `
        - ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
        - ` anyOf 2 ` — ` null `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type TabSlotReliefParam

` string `

The router relief cut at the joint's inside corners, so a router bit's round leaves room for the square tab: none (the default), a laser joint as before; dogbone, a round across each corner (Dogbone's normal style); or tbone (alias t\_bone), a round into one wall of each corner (\`relief\_side\`). Needs \`bit\_diameter\`. Matching ignores case. enum: ` ["none", "dogbone", "tbone", "t_bone"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DogboneSideParam": {
      "description": "T-bone style only: which wall at each corner a relief bites, longer (the default; alias long) or shorter (alias short). Matching ignores case.",
      "enum": [
        "longer",
        "long",
        "shorter",
        "short"
      ],
      "type": "string"
    },
    "FeatureRefList": {
      "anyOf": [
        {
          "description": "A feature by id (a whole number) or by name.",
          "minimum": 0,
          "type": [
            "integer",
            "string"
          ]
        },
        {
          "items": {
            "description": "A feature by id (a whole number) or by name.",
            "minimum": 0,
            "type": [
              "integer",
              "string"
            ]
          },
          "maxItems": 10000,
          "minItems": 0,
          "type": "array"
        }
      ],
      "description": "Upstream feature(s), by id or name, whose live created bodies are dynamically selected."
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
    "NumberExpr": {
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
      "description": "A number with no unit, or an expression such as \"k / 2\"."
    },
    "PlateParam": {
      "anyOf": [
        {
          "description": "The body's name.",
          "type": "string"
        },
        {
          "description": "The body, and a point near the contact plane to use.",
          "properties": {
            "body": {
              "type": "string"
            },
            "key": {
              "default": null,
              "description": "The plate's key, a whole number from 1 that names its tabs or slots and is kept on an\nedit. Default: the next free key.",
              "format": "uint32",
              "minimum": 1,
              "type": [
                "integer",
                "null"
              ]
            },
            "near": {
              "anyOf": [
                {
                  "$ref": "#/$defs/Point3"
                },
                {
                  "type": "null"
                }
              ]
            }
          },
          "required": [
            "body"
          ],
          "type": "object"
        }
      ],
      "description": "A plate: a body by name, or the body and a point that chooses between several contact planes\nof a pair."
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
    "TabSlotReliefParam": {
      "description": "The router relief cut at the joint's inside corners, so a router bit's round leaves room for the square tab: none (the default), a laser joint as before; dogbone, a round across each corner (Dogbone's normal style); or tbone (alias t_bone), a round into one wall of each corner (`relief_side`). Needs `bit_diameter`. Matching ignores case.",
      "enum": [
        "none",
        "dogbone",
        "tbone",
        "t_bone"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "allOf": [
    {
      "anyOf": [
        {
          "required": [
            "tab_plates"
          ]
        },
        {
          "required": [
            "tab_plate_features"
          ]
        }
      ]
    },
    {
      "anyOf": [
        {
          "required": [
            "slot_plates"
          ]
        },
        {
          "required": [
            "slot_plate_features"
          ]
        }
      ]
    }
  ],
  "description": "Tabs on the tab plates' edges where they meet the slot plates, and matching slots cut through\nthe slot plates, for laser-cut or routed boxes and frames. Every tab plate is tried against\nevery slot plate; a pair that cannot be cut is skipped and named in the reply. A sheet metal or\nmesh body is refused as a pick. A plate that is sheet metal when the feature is built (an earlier\nfeature made it so) has its pairs skipped as waiting for the sheet metal route, not built yet\n(`sheet_route_not_built`); one that is a mesh body then has its pairs skipped as `not_solid`.",
  "properties": {
    "bit_diameter": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The router bit's diameter, more than 0: each relief is a round of this size. Needed with a\n`relief`, refused without one. A slot the bit is wider than is left out (`bit_too_wide`),\nas is one whose corner reliefs meet along a wall (`reliefs_meet`)."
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
    "clearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The room at each end of a tab in its slot, along the edge, 0 or more. Default: 0.1 mm."
    },
    "count": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Tabs per stretch, a whole number 1 to 100. Not with `spacing`. Default: as many as fit."
    },
    "end_distance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "From a stretch's end to the nearest tab, 0 or more. Default: the tab width."
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "next_plate_key": {
      "default": null,
      "description": "The lowest key a new plate may get. The feature stores it, and Edit Feature sends it back,\nso an edit never hands out a removed plate's key again. Default: 1.",
      "format": "uint32",
      "minimum": 0,
      "type": [
        "integer",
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
    "protrusion": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far a tab stands out past the slot plate's far face. Default: 0."
    },
    "relief": {
      "anyOf": [
        {
          "$ref": "#/$defs/TabSlotReliefParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "The router relief at the joint's inside corners: the slots' four corners and, with\n`relief_tab_roots`, each tab's two roots on the tab plate. Default: none (a laser joint)."
    },
    "relief_side": {
      "anyOf": [
        {
          "$ref": "#/$defs/DogboneSideParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "T-bone relief only: which wall at each corner a relief bites. Default: longer."
    },
    "relief_tab_roots": {
      "default": null,
      "description": "Also relieve each tab's two roots on the tab plate. Only with a `relief`. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "seed": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Seed of the tab width variation, a whole number from 0. The same seed gives the same\nwidths. Default: 1000."
    },
    "slot_plate_features": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureRefList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Upstream features whose live created bodies are resolved as slot plates alongside\n`slot_plates`, tracked across rebuilds as their body counts change."
    },
    "slot_plates": {
      "description": "The plates that get slots, 1 to 64, each once. May be omitted when `slot_plate_features`\nis given.",
      "items": {
        "$ref": "#/$defs/PlateParam"
      },
      "type": "array"
    },
    "spacing": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Center to center between tabs, more than 0. Not with `count`."
    },
    "tab_plate_features": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureRefList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Upstream features whose live created bodies are resolved as tab plates alongside\n`tab_plates`, tracked across rebuilds as their body counts change."
    },
    "tab_plates": {
      "description": "The plates that get tabs, 1 to 64, each once and not a slot plate. May be omitted when\n`tab_plate_features` is given.",
      "items": {
        "$ref": "#/$defs/PlateParam"
      },
      "type": "array"
    },
    "tab_width": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "A tab's width, more than 0. Default: three times the tab plate's thickness."
    },
    "thickness_clearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The room each side of a tab's faces in its slot, across the tab plate's thickness, 0 or\nmore. Default: the clearance."
    },
    "tip_chamfer": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Chamfer the two outer corners of each tab's free end by this much, so the tabs enter the\nslots easily. Default: 0 (off). The slot is not chamfered. Refused at half the tab width\nor more, and at the tab's length or more."
    },
    "width_jitter": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Vary each tab's width by up to this much either way, 0 or more. Default: 0 (off). A tab is\nnever under a tenth of the tab width and the layout keeps its end distances and spaces;\nthe slots follow the tabs, so both plates carry the same layout."
    }
  },
  "title": "TabSlotParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`solid.tab\_slot\` returns: the feature, and what its evaluation cut.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds; \`null\` when that is not known (its result was taken from a design file that keeps no times, and not evaluated since). | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` plate_joints ` | ` array ` of ([` TabSlotJointResult `](#output-json-schema-type-tabslotjointresult)) | Yes | The plate joints cut, in the order they were cut. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` skipped ` | ` array ` of ([` TabSlotSkipResult `](#output-json-schema-type-tabslotskipresult)) | Yes | The plate pairs that met but were not cut. |  |
| ` slots ` | ` integer ` | Yes | Slots cut (one per tab). | minimum: ` 0 `; format: ` "uint" ` |
| ` tabs ` | ` integer ` | Yes | Tabs made. | minimum: ` 0 `; format: ` "uint" ` |
| ` tool_faces ` | ` array ` of ([` TabSlotToolFaces `](#output-json-schema-type-tabslottoolfaces)) | Yes | Each plate's tool faces. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` broken ` | ` array \| null ` | No | A fillet or chamfer made with \`after\` and \`allow\_errors: true\`: the later features it broke; empty when it broke none. Left out otherwise. |  |
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` error ` | ` string \| null ` | No | Why the feature fails to build, when it was kept in its failed state (\`Session::set\_keep\_failed\_features\`, #34504). Left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` picks ` | ` array ` of ([` PickedEdge `](#output-json-schema-type-pickededge)) | No | A new fillet's or chamfer's edge picks, in the order given: the edge each one took and how far the pick was from it. A pick farther off than a five-hundredth of its body's size (at least 0.001 mm) is also named in \`warning\`. Left out by every other feature. |  |
| ` sides ` | ` array ` of ([` BoundarySide `](#output-json-schema-type-boundaryside)) | No | A boundary surface's sides with g1 or g2, \`u\` before \`v\`: how the surface meets the faces beside each. Left out by every other feature, and where no side has either. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` broken `

- ` Array item ` — [` BrokenFeature `](#output-json-schema-type-brokenfeature)

### Structure: ` changed_bodies `

- ` Array item ` — ` string `

### Structure: ` created_bodies `

- ` Array item ` — ` string `

### Structure: ` notice `

- ` anyOf 1 ` — [` FeatureNotice `](#output-json-schema-type-featurenotice)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` picks `

- ` Array item ` — [` PickedEdge `](#output-json-schema-type-pickededge)

### Structure: ` plate_joints `

- ` Array item ` — [` TabSlotJointResult `](#output-json-schema-type-tabslotjointresult)

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Structure: ` sides `

- ` Array item ` — [` BoundarySide `](#output-json-schema-type-boundaryside)

### Structure: ` skipped `

- ` Array item ` — [` TabSlotSkipResult `](#output-json-schema-type-tabslotskipresult)

### Structure: ` tool_faces `

- ` Array item ` — [` TabSlotToolFaces `](#output-json-schema-type-tabslottoolfaces)

### Referenced types

#### Output JSON Schema type BoundarySide

` object `

How one side of a boundary surface meets the faces beside it, measured on the surface as built.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body its edges are on. |  |
| ` continuity ` | ` string ` | Yes | The continuity asked for: g1 or g2. |  |
| ` curve ` | ` string ` | Yes | The curve: \`U1\` is the first of \`u\`, \`V2\` the second of \`v\`. |  |
| ` edges ` | ` array ` of ([` EdgeReport `](#output-json-schema-type-edgereport)) | Yes | Each of the curve's edges, as \`inspect.continuity\` reports a seam at its default stations and tolerances: the largest gap, angle and curvature difference, each with its place in the world. Of an edge that runs on past the surface's corners, the part between them. \`edge\` is the edge's index in \`body\`, or with \`operation: join\` in the joined body, where one edge can be several seams. |  |
| ` skipped ` | ` integer ` | Yes | Edges left out of the measurement. | minimum: ` 0 `; format: ` "uint" ` |
| ` unmeasured ` | ` integer ` | Yes | Edges that could not be measured. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BrokenFeature

` object `

A feature a move broke, which worked before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails now. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type EdgeReport

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curvature_change_jump_per_mm2 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_change_rate_jump_per_mm3 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_jump_per_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` edge ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` gap_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` length_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` normal_angle_deg ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` order ` | ` string \| null ` | Yes | The highest continuity order met along the whole edge (\`g0\`…\`g4\`), null where the faces do not meet. |  |
| ` samples ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` verdict ` | [` Verdict `](#output-json-schema-type-verdict) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`along\_line\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Metric

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` edge_fraction ` | ` number ` | Yes |  | format: ` "double" ` |
| ` value ` | ` number ` | Yes |  | format: ` "double" ` |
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


#### Output JSON Schema type PickedEdge

` object `

Where one edge pick of a fillet or chamfer landed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body the edge is on. |  |
| ` distance ` | ` number \| null ` | Yes | The distance from the pick to the edge, in mm; \`null\` where none is measured (a seam). | format: ` "double" ` |
| ` edge ` | ` string ` | Yes | The edge's name (as \`model.faces\` names its faces); empty when it has none. |  |
| ` index ` | ` integer ` | Yes | The edge's index in its body's edge order (as \`body\_topology\` lists them). | minimum: ` 0 `; format: ` "uint" ` |
| ` pick ` | ` array ` of (` number `) | Yes | The point picked. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TabSlotJointResult

` object `

A plate joint that was cut.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` left_out ` | ` array ` of ([` TabSlotLeftOutResult `](#output-json-schema-type-tabslotleftoutresult)) | Yes |  |  |
| ` slot_plate ` | ` string ` | Yes |  |  |
| ` tab_plate ` | ` string ` | Yes |  |  |
| ` tabs ` | ` integer ` | Yes | The tabs it made. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TabSlotLeftOutResult

` object `

A stretch or tab of a cut plate joint that was not made.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` detail ` | ` string ` | Yes | Why, in words. |  |
| ` reason ` | ` string ` | Yes | The reason id (\`too\_short\`, \`spacing\_too\_small\`, \`at\_edge\`, \`over\_hole\`, \`bit\_too\_wide\`, \`reliefs\_meet\`, ...). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TabSlotSkipResult

` object `

A plate pair that met but was not cut.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` detail ` | ` string ` | Yes | Why, in words. |  |
| ` left_out ` | ` array ` of ([` TabSlotLeftOutResult `](#output-json-schema-type-tabslotleftoutresult)) | Yes |  |  |
| ` reason ` | ` string ` | Yes | The reason id (\`swapped\`, \`sheet\_metal\`, \`plate\_missing\`, ...). |  |
| ` slot_plate ` | ` string ` | Yes |  |  |
| ` tab_plate ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TabSlotToolFaces

` object `

A plate's tool faces over the made joints.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` faces ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Verdict

` string `

enum: ` ["smooth", "curvature_jump", "sharp", "gap"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BoundarySide": {
      "description": "How one side of a boundary surface meets the faces beside it, measured on the surface as built.",
      "properties": {
        "body": {
          "description": "The body its edges are on.",
          "type": "string"
        },
        "continuity": {
          "description": "The continuity asked for: g1 or g2.",
          "type": "string"
        },
        "curve": {
          "description": "The curve: `U1` is the first of `u`, `V2` the second of `v`.",
          "type": "string"
        },
        "edges": {
          "description": "Each of the curve's edges, as `inspect.continuity` reports a seam at its default stations\nand tolerances: the largest gap, angle and curvature difference, each with its place in the\nworld. Of an edge that runs on past the surface's corners, the part between them. `edge` is\nthe edge's index in `body`, or with `operation: join` in the joined body, where one edge can\nbe several seams.",
          "items": {
            "$ref": "#/$defs/EdgeReport"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "skipped": {
          "description": "Edges left out of the measurement.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "unmeasured": {
          "description": "Edges that could not be measured.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "curve",
        "body",
        "continuity",
        "edges",
        "skipped",
        "unmeasured"
      ],
      "type": "object"
    },
    "BrokenFeature": {
      "description": "A feature a move broke, which worked before.",
      "properties": {
        "error": {
          "description": "Why it fails now.",
          "type": "string"
        },
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "error"
      ],
      "type": "object"
    },
    "EdgeReport": {
      "properties": {
        "curvature_change_jump_per_mm2": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_change_rate_jump_per_mm3": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_jump_per_mm": {
          "$ref": "#/$defs/Metric"
        },
        "edge": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap_mm": {
          "$ref": "#/$defs/Metric"
        },
        "length_mm": {
          "format": "double",
          "type": "number"
        },
        "normal_angle_deg": {
          "$ref": "#/$defs/Metric"
        },
        "order": {
          "description": "The highest continuity order met along the whole edge (`g0`…`g4`), null where the faces do\nnot meet.",
          "type": [
            "string",
            "null"
          ]
        },
        "samples": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "verdict": {
          "$ref": "#/$defs/Verdict"
        }
      },
      "required": [
        "edge",
        "length_mm",
        "samples",
        "gap_mm",
        "normal_angle_deg",
        "curvature_jump_per_mm",
        "curvature_change_jump_per_mm2",
        "curvature_change_rate_jump_per_mm3",
        "order",
        "verdict"
      ],
      "type": "object"
    },
    "FeatureNotice": {
      "description": "Something a feature's result tells the user without stopping them, with an action to take.",
      "properties": {
        "action": {
          "$ref": "#/$defs/NoticeAction",
          "description": "The command that changes the feature as the notice offers."
        },
        "contact": {
          "description": "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold).",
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
    "Metric": {
      "properties": {
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "edge_fraction": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "value": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value",
        "at",
        "edge_fraction"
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
    },
    "PickedEdge": {
      "description": "Where one edge pick of a fillet or chamfer landed.",
      "properties": {
        "body": {
          "description": "The body the edge is on.",
          "type": "string"
        },
        "distance": {
          "description": "The distance from the pick to the edge, in mm; `null` where none is measured (a seam).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "edge": {
          "description": "The edge's name (as `model.faces` names its faces); empty when it has none.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "The edge's index in its body's edge order (as `body_topology` lists them).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "pick": {
          "description": "The point picked.",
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
        "pick",
        "body",
        "edge",
        "index",
        "distance"
      ],
      "type": "object"
    },
    "TabSlotJointResult": {
      "description": "A plate joint that was cut.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "left_out": {
          "items": {
            "$ref": "#/$defs/TabSlotLeftOutResult"
          },
          "type": "array"
        },
        "slot_plate": {
          "type": "string"
        },
        "tab_plate": {
          "type": "string"
        },
        "tabs": {
          "description": "The tabs it made.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "tab_plate",
        "slot_plate",
        "tabs",
        "left_out"
      ],
      "type": "object"
    },
    "TabSlotLeftOutResult": {
      "description": "A stretch or tab of a cut plate joint that was not made.",
      "properties": {
        "detail": {
          "description": "Why, in words.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "description": "The reason id (`too_short`, `spacing_too_small`, `at_edge`, `over_hole`, `bit_too_wide`,\n`reliefs_meet`, ...).",
          "type": "string"
        }
      },
      "required": [
        "reason",
        "detail"
      ],
      "type": "object"
    },
    "TabSlotSkipResult": {
      "description": "A plate pair that met but was not cut.",
      "properties": {
        "detail": {
          "description": "Why, in words.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "left_out": {
          "items": {
            "$ref": "#/$defs/TabSlotLeftOutResult"
          },
          "type": "array"
        },
        "reason": {
          "description": "The reason id (`swapped`, `sheet_metal`, `plate_missing`, ...).",
          "type": "string"
        },
        "slot_plate": {
          "type": "string"
        },
        "tab_plate": {
          "type": "string"
        }
      },
      "required": [
        "tab_plate",
        "slot_plate",
        "reason",
        "detail",
        "left_out"
      ],
      "type": "object"
    },
    "TabSlotToolFaces": {
      "description": "A plate's tool faces over the made joints.",
      "properties": {
        "body": {
          "type": "string"
        },
        "faces": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "body",
        "faces"
      ],
      "type": "object"
    },
    "Verdict": {
      "enum": [
        "smooth",
        "curvature_jump",
        "sharp",
        "gap"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `solid.tab_slot` returns: the feature, and what its evaluation cut.",
  "properties": {
    "bodies": {
      "description": "Every body after the feature.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "broken": {
      "description": "A fillet or chamfer made with `after` and `allow_errors: true`: the later features it\nbroke; empty when it broke none. Left out otherwise.",
      "items": {
        "$ref": "#/$defs/BrokenFeature"
      },
      "type": [
        "array",
        "null"
      ]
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
    "error": {
      "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
      "type": [
        "string",
        "null"
      ]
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
      "description": "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since).",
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
    "picks": {
      "description": "A new fillet's or chamfer's edge picks, in the order given: the edge each one took and\nhow far the pick was from it. A pick farther off than a five-hundredth of its body's size\n(at least 0.001 mm) is also named in `warning`. Left out by every other feature.",
      "items": {
        "$ref": "#/$defs/PickedEdge"
      },
      "type": "array"
    },
    "plate_joints": {
      "description": "The plate joints cut, in the order they were cut.",
      "items": {
        "$ref": "#/$defs/TabSlotJointResult"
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
    "sides": {
      "description": "A boundary surface's sides with g1 or g2, `u` before `v`: how the surface meets the faces\nbeside each. Left out by every other feature, and where no side has either.",
      "items": {
        "$ref": "#/$defs/BoundarySide"
      },
      "type": "array"
    },
    "skipped": {
      "description": "The plate pairs that met but were not cut.",
      "items": {
        "$ref": "#/$defs/TabSlotSkipResult"
      },
      "type": "array"
    },
    "slots": {
      "description": "Slots cut (one per tab).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "tabs": {
      "description": "Tabs made.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "tool_faces": {
      "description": "Each plate's tool faces.",
      "items": {
        "$ref": "#/$defs/TabSlotToolFaces"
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
    "ms",
    "plate_joints",
    "skipped",
    "tabs",
    "slots",
    "tool_faces"
  ],
  "title": "TabSlotResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
tab_plates?: [plate] (the plates that get tabs; a plate is a body name or {body, near: [x,y,z], key?}, near choosing between several contact planes, key a whole number from 1 that names the plate's tabs or slots and is kept on an edit; plates without one get the next free key; optional when tab_plate_features is given); tab_plate_features?: [feature id|name] (upstream features whose live bodies are resolved as tab plates alongside tab_plates, tracked across rebuilds); slot_plates?: [plate] (the plates that get slots; optional when slot_plate_features is given); slot_plate_features?: [feature id|name] (upstream features whose live bodies are resolved as slot plates alongside slot_plates, tracked across rebuilds); count?: expr (tabs per stretch, a whole number 1 to 100; default: as many as fit); spacing?: expr (center to center between tabs, instead of count); tab_width?: expr (default 3 x the tab plate's thickness); end_distance?: expr (from a stretch's end to the nearest tab; default the tab width); clearance?: expr (the room at each end of a tab in its slot, along the edge; default 0.1 mm); thickness_clearance?: expr (the room each side of a tab's faces in its slot, across the tab plate's thickness; default the clearance); protrusion?: expr (how far a tab stands out past the slot plate's far face; default 0); seed?: expr (whole number, default 1000; the same seed gives the same tab widths); width_jitter?: expr (vary each tab's width by up to this much either way, default 0 = off; not under a tenth of the tab width, never past the end distances, same layout on both plates); tip_chamfer?: expr (chamfers the two outer corners of each tab's free end so tabs enter the slots easily, default 0 = off; the slot is not chamfered; refused at half the tab width or more, or at the tab's length or more); relief?: none|dogbone|tbone (router reliefs at the joint's inside corners, so a router bit's round leaves room for the square tab: dogbone, a round across each corner; tbone, a round into one wall of each corner; default none, a laser joint; needs bit_diameter); bit_diameter?: expr (the router bit's diameter, more than 0; only with a relief; a slot the bit is wider than is left out as bit_too_wide, one whose corner reliefs meet along a wall as reliefs_meet); relief_side?: longer|shorter (tbone only: which wall each relief bites, as Dogbone's side; default longer); relief_tab_roots?: bool (also relieve each tab's two roots on the tab plate; only with a relief; default true); next_plate_key?: integer (the lowest key a new plate may get; stored by the feature so an edit never reuses a removed plate's key). Every tab plate is tried against every slot plate; a pair that cannot be cut is skipped and named. A pair with a sheet metal plate waits for the sheet metal route, not built yet (sheet_route_not_built). Not for mesh bodies; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "tab_slot",
  "id": "solid.tab_slot",
  "label": "Tab and Slot",
  "panel": "",
  "params": "tab_plates?: [plate] (the plates that get tabs; a plate is a body name or {body, near: [x,y,z], key?}, near choosing between several contact planes, key a whole number from 1 that names the plate's tabs or slots and is kept on an edit; plates without one get the next free key; optional when tab_plate_features is given); tab_plate_features?: [feature id|name] (upstream features whose live bodies are resolved as tab plates alongside tab_plates, tracked across rebuilds); slot_plates?: [plate] (the plates that get slots; optional when slot_plate_features is given); slot_plate_features?: [feature id|name] (upstream features whose live bodies are resolved as slot plates alongside slot_plates, tracked across rebuilds); count?: expr (tabs per stretch, a whole number 1 to 100; default: as many as fit); spacing?: expr (center to center between tabs, instead of count); tab_width?: expr (default 3 x the tab plate's thickness); end_distance?: expr (from a stretch's end to the nearest tab; default the tab width); clearance?: expr (the room at each end of a tab in its slot, along the edge; default 0.1 mm); thickness_clearance?: expr (the room each side of a tab's faces in its slot, across the tab plate's thickness; default the clearance); protrusion?: expr (how far a tab stands out past the slot plate's far face; default 0); seed?: expr (whole number, default 1000; the same seed gives the same tab widths); width_jitter?: expr (vary each tab's width by up to this much either way, default 0 = off; not under a tenth of the tab width, never past the end distances, same layout on both plates); tip_chamfer?: expr (chamfers the two outer corners of each tab's free end so tabs enter the slots easily, default 0 = off; the slot is not chamfered; refused at half the tab width or more, or at the tab's length or more); relief?: none|dogbone|tbone (router reliefs at the joint's inside corners, so a router bit's round leaves room for the square tab: dogbone, a round across each corner; tbone, a round into one wall of each corner; default none, a laser joint; needs bit_diameter); bit_diameter?: expr (the router bit's diameter, more than 0; only with a relief; a slot the bit is wider than is left out as bit_too_wide, one whose corner reliefs meet along a wall as reliefs_meet); relief_side?: longer|shorter (tbone only: which wall each relief bites, as Dogbone's side; default longer); relief_tab_roots?: bool (also relieve each tab's two roots on the tab plate; only with a relief; default true); next_plate_key?: integer (the lowest key a new plate may get; stored by the feature so an edit never reuses a removed plate's key). Every tab plate is tried against every slot plate; a pair that cannot be cut is skipped and named. A pair with a sheet metal plate waits for the sheet metal route, not built yet (sheet_route_not_built). Not for mesh bodies; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Modify",
      "in_menu": true,
      "label": "Tab and Slot",
      "tab": "Model"
    }
  ],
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
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | input: modified, output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
