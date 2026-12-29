{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "solid.pattern.circular",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/solid.pattern.circular.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/solid.pattern.circular.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/solid.pattern.circular.json)

## Input JSON Schema

Copy features, bodies, components or picked faces evenly round an axis. Give one of \`features\`, \`bodies\`, \`components\` or \`faces\`. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | [` PatternAxis `](#input-json-schema-type-patternaxis) | Yes | The axis to turn about. The coordinates of \`\{origin, dir\}\`'s origin may also be length expressions, which the pattern follows. |  |
| ` count ` | [` NumberExpr `](#input-json-schema-type-numberexpr) | Yes | How many, the original included: a whole number or an expression that gives one. |  |
| ` alignment ` | ` string ` | No | Where the original sits in the pattern. Default: right, the original stays fixed. | enum: ` ["left", "center", "right"] ` |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | The angle the copies span. Default: 360 deg; a partial arc includes both ends. |  |
| ` bodies ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | The bodies to copy, by name. Used when \`components\` is left out or empty. |  |
| ` body ` | ` string \| null ` | No | The body \`faces\` are on. Default: the one body the points lie on. |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_name_start ` | ` integer \| null ` | No | First copy index for \{i\}, default 1. | minimum: ` 0 `; format: ` "uint64" ` |
| ` body_name_template ` | ` string \| null ` | No | Copy name template: \{i\} is the copy index, \{j\} the body within a feature copy. Multiple new bodies per feature copy require \{j\}. Originals keep their names. |  |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` components ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | The components to place more of, by id or name, each from its first placement. The reply then lists the new occurrences. Not with \`occurrences\`. |  |
| ` faces ` | [` FaceRefs `](#input-json-schema-type-facerefs) \| ` null ` | No | The faces of a pocket, hole or boss of one body, by a point on each or their names: what they close in is copied, and each copy cut from or joined to that body. Where the picked faces alone do not close, the rest of the pocket or boss is taken too and the reply warns. Not with \`features\`, \`bodies\`, \`components\`, \`occurrences\` or \`join\`. |  |
| ` features ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | The features to copy, by name. Used when \`bodies\` and \`components\` are left out or empty. |  |
| ` join ` | ` boolean \| null ` | No | Join the bodies copied from and their copies where they touch or overlap, so a part patterned from one piece is one body at any count; copies that touch nothing stay bodies of their own (#21625). Default: false, every copy a body of its own. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` occurrences ` | ` array \| null ` | No | Exact component placement paths from the root to place again. A new pattern whose paths are each a root-level placement (two of one component too), or all inside one subassembly's first placement, none a copy a pattern places, is a pattern of those components (a timeline feature whose copies follow the placements picked), unless the active component is placed moved or turned. Otherwise they are all placed once, as free placements, and the reply warns. Not with \`components\`. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` reversed ` | ` boolean ` | No | Flip the pattern's direction; for an even count centred, selects the extra side. |  |
| ` skip ` | ` array ` of (` integer ` \| ` array ` of (` array<not specified> `)) | No | Entire placements to omit, using public instance numbers (2 is the first copy) or saved placement steps. | maxItems: ` 10000 ` |
| ` skip_members ` | ` array ` of (` array<not specified> `) | No | Individually omitted copies as \[instance, source feature name or ID, zero-based member\]. The original is 1 and cannot be skipped; the first copy is 2. For bodies the source is 0. Saved placement steps and stable member identities can be sent back unchanged. | maxItems: ` 100000 ` |


### Structure: ` angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` bodies `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` components `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` faces `

- ` anyOf 1 ` — [` FaceRefs `](#input-json-schema-type-facerefs)
- ` anyOf 2 ` — ` null `

### Structure: ` features `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` occurrences `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` skip `

- ` Array item ` — ` integer ` \| ` array ` of (` array<not specified> `)
    - ` anyOf 1 ` — ` integer `: minimum: ` 2 `; maximum: ` 10000 `
    - ` anyOf 2 ` — ` array ` of (` array<not specified> `): minItems: ` 1 `; maxItems: ` 9 `
        - ` Array item ` — ` array<not specified> `: minItems: ` 3 `; maxItems: ` 3 `
            - ` Item 1 ` — ` integer `: minimum: ` 1 `
            - ` Item 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 9999 `
            - ` Item 3 ` — ` integer `: minimum: ` 0 `; maximum: ` 9999 `
        - ` Item 1 ` — ` array<not specified> `: minItems: ` 3 `; maxItems: ` 3 `
            - ` Item 1 ` — ` enum `: enum: ` [0] `
            - ` Item 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 9999 `
            - ` Item 3 ` — ` integer `: minimum: ` 0 `; maximum: ` 9999 `

### Structure: ` skip_members `

- ` Array item ` — ` array<not specified> `: minItems: ` 3 `; maxItems: ` 3 `
    - ` Item 1 ` — ` integer ` \| ` array ` of (` array<not specified> `)
        - ` anyOf 1 ` — ` integer `: minimum: ` 2 `; maximum: ` 10000 `
        - ` anyOf 2 ` — ` array ` of (` array<not specified> `): minItems: ` 1 `; maxItems: ` 9 `
            - ` Array item ` — ` array<not specified> `: minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` Item 1 ` — ` array<not specified> `: minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
    - ` Item 2 ` — ` integer ` \| ` string `
        - ` anyOf 1 ` — ` integer `: minimum: ` 0 `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `
    - ` Item 3 ` — ` integer ` \| ` object ` \| ` object ` \| ` object ` \| ` object `
        - ` anyOf 1 ` — ` integer `: minimum: ` 0 `; maximum: ` 99999 `
        - ` anyOf 2 ` — ` object `
            - ` type ` — ` enum ` (required in this object): enum: ` ["single"] `
        - ` anyOf 3 ` — ` object `
            - ` point ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 4096 `
            - ` sketch ` — ` integer ` (required in this object): minimum: ` 0 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["sketch_point"] `
        - ` anyOf 4 ` — ` object `
            - ` curves ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 10000 `
                - Further nesting: see exact JSON Schema.
            - ` sketch ` — ` integer ` (required in this object): minimum: ` 0 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["profile"] `
        - ` anyOf 5 ` — ` object `
            - ` body ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 4096 `
            - ` path ` — ` array ` of (` integer `) (required in this object): maxItems: ` 64 `
                - Further nesting: see exact JSON Schema.
            - ` type ` — ` enum ` (required in this object): enum: ` ["body"] `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type AxisLine

` string ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

An axis: X, Y or Z (any case), a construction axis's name (the plane follows it as it moves), \{"origin"?: \[x, y, z\] of numbers in mm or length expressions such as "r - 2 mm" (default: the origin; the plane follows the expressions as the parameters change), "dir": \[x, y, z\] that isn't zero\}, a construction or origin axis as saved (\{"type": "axis", "feature"\} or \{"type": "datum", …\}), or a straight or circular edge, or a cylinder, cone or torus face, of a body (\{"edge": \[x, y, z\]\} or \{"face": \[x, y, z\]\}, a point on it, or as saved: \{"type": "edge" or "face", "at", "name"?\}), whose axis the plane follows as the model changes.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` object `
    - ` dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` origin ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3)
- ` anyOf 3 ` — ` object `
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 4 ` — ` object `
    - ` edge ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 5 ` — ` object `
    - ` type ` — ` enum ` (required in this object): enum: ` ["edge", "face"] `
- ` anyOf 6 ` — ` object `
    - ` type ` — ` enum ` (required in this object): enum: ` ["axis", "datum"] `

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type FaceRef

[` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` string `

A face: a point in mm on it (\[x, y, z\], \{"x", "y", "z"\} or \{"point": \[x, y, z\]\}), or its name as model.faces lists it (at most 512 bytes of UTF-8).

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` object `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 3 ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `

#### Input JSON Schema type FaceRefs

` array ` of ([` FaceRef `](#input-json-schema-type-faceref))

The faces, 1 to 4096. minItems: ` 1 `; maxItems: ` 4096 `

- ` Array item ` — [` FaceRef `](#input-json-schema-type-faceref)

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type NameList

` string ` \| ` array ` of (` string `)

A name, or a list of names (at most 10000).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type NumberExpr

` number ` \| ` string `

A number with no unit, or an expression such as "k / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type PatternAxis

[` AxisLine `](#input-json-schema-type-axisline) \| ` object ` \| ` object `

An axis as AxisLine reads it, or a line of a sketch (\{"sketch": id or name, "curve": its id\}, or as saved: \{"type": "sketch\_curve", "sketch", "curve"\}), which the pattern follows as the sketch changes.

- ` anyOf 1 ` — [` AxisLine `](#input-json-schema-type-axisline)
- ` anyOf 2 ` — ` object `
    - ` curve ` — ` string ` (required in this object)
    - ` sketch ` — [` SketchRef `](#input-json-schema-type-sketchref) (required in this object)
- ` anyOf 3 ` — ` object `
    - ` type ` — ` enum ` (required in this object): enum: ` ["sketch_curve"] `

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

#### Input JSON Schema type SketchRef

` number \| string `

A sketch's feature id (a number) or its name.


#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AngleExpr": {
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
      "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
    },
    "AxisLine": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "edge"
                ]
              },
              {
                "required": [
                  "face"
                ]
              },
              {
                "properties": {
                  "type": {
                    "enum": [
                      "edge",
                      "face"
                    ]
                  }
                },
                "required": [
                  "type"
                ]
              }
            ]
          },
          "properties": {
            "dir": {
              "$ref": "#/$defs/Direction3"
            },
            "origin": {
              "$ref": "#/$defs/PointExpr3"
            }
          },
          "required": [
            "dir"
          ],
          "type": "object"
        },
        {
          "not": {
            "required": [
              "type"
            ]
          },
          "properties": {
            "face": {
              "$ref": "#/$defs/Point3"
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
              "type"
            ]
          },
          "properties": {
            "edge": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "properties": {
            "type": {
              "enum": [
                "edge",
                "face"
              ]
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "properties": {
            "type": {
              "enum": [
                "axis",
                "datum"
              ]
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        }
      ],
      "description": "An axis: X, Y or Z (any case), a construction axis's name (the plane follows it as it moves), {\"origin\"?: [x, y, z] of numbers in mm or length expressions such as \"r - 2 mm\" (default: the origin; the plane follows the expressions as the parameters change), \"dir\": [x, y, z] that isn't zero}, a construction or origin axis as saved ({\"type\": \"axis\", \"feature\"} or {\"type\": \"datum\", …}), or a straight or circular edge, or a cylinder, cone or torus face, of a body ({\"edge\": [x, y, z]} or {\"face\": [x, y, z]}, a point on it, or as saved: {\"type\": \"edge\" or \"face\", \"at\", \"name\"?}), whose axis the plane follows as the model changes."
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
    "FaceRefs": {
      "description": "The faces, 1 to 4096.",
      "items": {
        "$ref": "#/$defs/FaceRef"
      },
      "maxItems": 4096,
      "minItems": 1,
      "type": "array"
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
    "NameList": {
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
      "description": "A name, or a list of names (at most 10000)."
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
    "PatternAxis": {
      "anyOf": [
        {
          "$ref": "#/$defs/AxisLine"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "type"
                ]
              },
              {
                "required": [
                  "edge"
                ]
              },
              {
                "required": [
                  "face"
                ]
              },
              {
                "properties": {
                  "vertex": {
                    "$ref": "#/$defs/Point3"
                  }
                },
                "required": [
                  "vertex"
                ]
              },
              {
                "properties": {
                  "point": {
                    "type": "string"
                  }
                },
                "required": [
                  "point"
                ]
              }
            ]
          },
          "properties": {
            "curve": {
              "type": "string"
            },
            "sketch": {
              "$ref": "#/$defs/SketchRef"
            }
          },
          "required": [
            "sketch",
            "curve"
          ],
          "type": "object"
        },
        {
          "properties": {
            "type": {
              "enum": [
                "sketch_curve"
              ]
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        }
      ],
      "description": "An axis as AxisLine reads it, or a line of a sketch ({\"sketch\": id or name, \"curve\": its id}, or as saved: {\"type\": \"sketch_curve\", \"sketch\", \"curve\"}), which the pattern follows as the sketch changes."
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
    "SketchRef": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copy features, bodies, components or picked faces evenly round an axis. Give one of\n`features`, `bodies`, `components` or `faces`. One undo step.",
  "properties": {
    "alignment": {
      "description": "Where the original sits in the pattern. Default: right, the original stays fixed.",
      "enum": [
        "left",
        "center",
        "right"
      ],
      "type": "string"
    },
    "angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The angle the copies span. Default: 360 deg; a partial arc includes both ends."
    },
    "axis": {
      "$ref": "#/$defs/PatternAxis",
      "description": "The axis to turn about. The coordinates of `{origin, dir}`'s origin may also be length\nexpressions, which the pattern follows."
    },
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to copy, by name. Used when `components` is left out or empty."
    },
    "body": {
      "description": "The body `faces` are on. Default: the one body the points lie on.",
      "type": [
        "string",
        "null"
      ]
    },
    "body_name": {
      "default": null,
      "description": "The new body's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "body_name_start": {
      "description": "First copy index for {i}, default 1.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "body_name_template": {
      "description": "Copy name template: {i} is the copy index, {j} the body within a feature copy.\nMultiple new bodies per feature copy require {j}. Originals keep their names.",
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
    "components": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The components to place more of, by id or name, each from its first placement. The reply\nthen lists the new occurrences. Not with `occurrences`."
    },
    "count": {
      "$ref": "#/$defs/NumberExpr",
      "description": "How many, the original included: a whole number or an expression that gives one."
    },
    "faces": {
      "anyOf": [
        {
          "$ref": "#/$defs/FaceRefs"
        },
        {
          "type": "null"
        }
      ],
      "description": "The faces of a pocket, hole or boss of one body, by a point on each or their names: what\nthey close in is copied, and each copy cut from or joined to that body. Where the picked\nfaces alone do not close, the rest of the pocket or boss is taken too and the reply warns.\nNot with `features`, `bodies`, `components`, `occurrences` or `join`."
    },
    "features": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The features to copy, by name. Used when `bodies` and `components` are left out or empty."
    },
    "join": {
      "description": "Join the bodies copied from and their copies where they touch or overlap, so a part\npatterned from one piece is one body at any count; copies that touch nothing stay bodies of\ntheir own (#21625). Default: false, every copy a body of its own.",
      "type": [
        "boolean",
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
    "occurrences": {
      "default": null,
      "description": "Exact component placement paths from the root to place again. A new pattern whose paths are\neach a root-level placement (two of one component too), or all inside one subassembly's first\nplacement, none a copy a pattern places, is a pattern of those components (a timeline feature whose copies follow the placements picked),\nunless the active component is placed moved or turned. Otherwise they are all placed once,\nas free placements, and the reply warns. Not with `components`.",
      "items": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": [
        "array",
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
    "reversed": {
      "description": "Flip the pattern's direction; for an even count centred, selects the extra side.",
      "type": "boolean"
    },
    "skip": {
      "description": "Entire placements to omit, using public instance numbers (2 is the first copy) or saved placement steps.",
      "items": {
        "anyOf": [
          {
            "maximum": 10000,
            "minimum": 2,
            "type": "integer"
          },
          {
            "items": {
              "maxItems": 3,
              "minItems": 3,
              "not": {
                "prefixItems": [
                  {},
                  {
                    "enum": [
                      0
                    ]
                  },
                  {
                    "enum": [
                      0
                    ]
                  }
                ]
              },
              "prefixItems": [
                {
                  "minimum": 1,
                  "type": "integer"
                },
                {
                  "maximum": 9999,
                  "minimum": 0,
                  "type": "integer"
                },
                {
                  "maximum": 9999,
                  "minimum": 0,
                  "type": "integer"
                }
              ],
              "type": "array"
            },
            "maxItems": 9,
            "minItems": 1,
            "prefixItems": [
              {
                "maxItems": 3,
                "minItems": 3,
                "not": {
                  "prefixItems": [
                    {},
                    {
                      "enum": [
                        0
                      ]
                    },
                    {
                      "enum": [
                        0
                      ]
                    }
                  ]
                },
                "prefixItems": [
                  {
                    "enum": [
                      0
                    ]
                  },
                  {
                    "maximum": 9999,
                    "minimum": 0,
                    "type": "integer"
                  },
                  {
                    "maximum": 9999,
                    "minimum": 0,
                    "type": "integer"
                  }
                ],
                "type": "array"
              }
            ],
            "type": "array"
          }
        ]
      },
      "maxItems": 10000,
      "type": "array"
    },
    "skip_members": {
      "description": "Individually omitted copies as [instance, source feature name or ID, zero-based member].\nThe original is 1 and cannot be skipped; the first copy is 2. For bodies the source is 0.\nSaved placement steps and stable member identities can be sent back unchanged.",
      "items": {
        "maxItems": 3,
        "minItems": 3,
        "prefixItems": [
          {
            "anyOf": [
              {
                "maximum": 10000,
                "minimum": 2,
                "type": "integer"
              },
              {
                "items": {
                  "maxItems": 3,
                  "minItems": 3,
                  "not": {
                    "prefixItems": [
                      {},
                      {
                        "enum": [
                          0
                        ]
                      },
                      {
                        "enum": [
                          0
                        ]
                      }
                    ]
                  },
                  "prefixItems": [
                    {
                      "minimum": 1,
                      "type": "integer"
                    },
                    {
                      "maximum": 9999,
                      "minimum": 0,
                      "type": "integer"
                    },
                    {
                      "maximum": 9999,
                      "minimum": 0,
                      "type": "integer"
                    }
                  ],
                  "type": "array"
                },
                "maxItems": 9,
                "minItems": 1,
                "prefixItems": [
                  {
                    "maxItems": 3,
                    "minItems": 3,
                    "not": {
                      "prefixItems": [
                        {},
                        {
                          "enum": [
                            0
                          ]
                        },
                        {
                          "enum": [
                            0
                          ]
                        }
                      ]
                    },
                    "prefixItems": [
                      {
                        "enum": [
                          0
                        ]
                      },
                      {
                        "maximum": 9999,
                        "minimum": 0,
                        "type": "integer"
                      },
                      {
                        "maximum": 9999,
                        "minimum": 0,
                        "type": "integer"
                      }
                    ],
                    "type": "array"
                  }
                ],
                "type": "array"
              }
            ]
          },
          {
            "anyOf": [
              {
                "minimum": 0,
                "type": "integer"
              },
              {
                "maxLength": 4096,
                "minLength": 1,
                "type": "string"
              }
            ]
          },
          {
            "anyOf": [
              {
                "maximum": 99999,
                "minimum": 0,
                "type": "integer"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "type": {
                    "enum": [
                      "single"
                    ]
                  }
                },
                "required": [
                  "type"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "point": {
                    "maxLength": 4096,
                    "minLength": 1,
                    "type": "string"
                  },
                  "sketch": {
                    "minimum": 0,
                    "type": "integer"
                  },
                  "type": {
                    "enum": [
                      "sketch_point"
                    ]
                  }
                },
                "required": [
                  "sketch",
                  "point",
                  "type"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "curves": {
                    "items": {
                      "maxLength": 4096,
                      "minLength": 1,
                      "type": "string"
                    },
                    "maxItems": 10000,
                    "minItems": 1,
                    "type": "array"
                  },
                  "sketch": {
                    "minimum": 0,
                    "type": "integer"
                  },
                  "type": {
                    "enum": [
                      "profile"
                    ]
                  }
                },
                "required": [
                  "sketch",
                  "curves",
                  "type"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "body": {
                    "maxLength": 4096,
                    "minLength": 1,
                    "type": "string"
                  },
                  "path": {
                    "items": {
                      "minimum": 0,
                      "type": "integer"
                    },
                    "maxItems": 64,
                    "type": "array"
                  },
                  "type": {
                    "enum": [
                      "body"
                    ]
                  }
                },
                "required": [
                  "body",
                  "path",
                  "type"
                ],
                "type": "object"
              }
            ]
          }
        ],
        "type": "array"
      },
      "maxItems": 100000,
      "type": "array"
    }
  },
  "required": [
    "axis",
    "count"
  ],
  "title": "PatternCircularParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the patterns return: \`solid.pattern.rectangular\`, \`solid.pattern.circular\` and \`solid.pattern.path\` all finish through \`features::finish\_pattern\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

This schema is composed with ` anyOf `. Each object variant is shown separately; the exact JSON Schema below remains authoritative.

### anyOf variant 1

With \`features\` or \`bodies\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds; \`null\` when that is not known (its result was taken from a design file that keeps no times, and not evaluated since). | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` body_name_start ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` body_name_template ` | ` string \| null ` | No |  |  |
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` error ` | ` string \| null ` | No | Why the feature fails to build, when it was kept in its failed state (\`Session::set\_keep\_failed\_features\`, #34504). Left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` picks ` | ` array ` of ([` PickedEdge `](#output-json-schema-type-pickededge)) | No | A new fillet's or chamfer's edge picks, in the order given: the edge each one took and how far the pick was from it. A pick farther off than a five-hundredth of its body's size (at least 0.001 mm) is also named in \`warning\`. Left out by every other feature. |  |


### anyOf variant 2

/// With \`components\` or \`occurrences\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrences ` | ` array ` of (` integer `) | Yes | The new occurrences' ids. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warning ` | ` string \| null ` | No | Why the copies were placed once, as free placements, with no pattern feature. |  |



### Referenced types

#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`along\_line\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "With `features` or `bodies`.",
      "properties": {
        "bodies": {
          "description": "Every body after the feature.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "body_name_start": {
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "body_name_template": {
          "type": [
            "string",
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
      "type": "object"
    },
    {
      "description": "/// With `components` or `occurrences`.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrences": {
          "description": "The new occurrences' ids.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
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
        "warning": {
          "description": "Why the copies were placed once, as free placements, with no pattern feature.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "occurrences"
      ],
      "type": "object"
    }
  ],
  "description": "What the patterns return: `solid.pattern.rectangular`, `solid.pattern.circular` and\n`solid.pattern.path` all finish through `features::finish_pattern`.",
  "title": "PatternResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
features: [names] | bodies: [names] | components: [names] | faces: [[x,y,z] | face names] (body?: the faces of a pocket, hole or boss, which is copied and cut from or joined to their body); body_name_start?: integer >= 0 (default 1); body_name_template?: string template (body or feature copies, join false; {i} starts at body_name_start (default 1); {j} required for multiple new bodies per feature copy; original unchanged); axis: X|Y|Z | construction axis name (followed when edited) | {origin, dir} (origin coordinates may be length expressions; the pattern follows them) | {edge|face: [x,y,z]} (a straight or circular edge, or a cylinder, cone or torus face: about its axis, followed as the model changes) | {sketch, curve} (a line of a sketch, followed as the sketch changes); count; angle? (default 360 deg; partial arcs include both ends); alignment?: left|center|right (default right; original stays fixed); reversed?: bool (Flip; selects the extra side for even centered counts); join?: bool (join the bodies copied from and their copies where they touch or overlap; copies that touch nothing stay bodies of their own; default false); skip?: [instance numbers] omits whole placements; skip_members?: [[instance, feature name or ID, zero-based member]] omits individual openings (features and bodies only; 1 is the original and always stays, 2 is the first copy). Saved placement steps and stable member identities can be sent back unchanged; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "pattern_circ",
  "id": "solid.pattern.circular",
  "label": "Circular Pattern",
  "panel": "CREATE",
  "params": "features: [names] | bodies: [names] | components: [names] | faces: [[x,y,z] | face names] (body?: the faces of a pocket, hole or boss, which is copied and cut from or joined to their body); body_name_start?: integer >= 0 (default 1); body_name_template?: string template (body or feature copies, join false; {i} starts at body_name_start (default 1); {j} required for multiple new bodies per feature copy; original unchanged); axis: X|Y|Z | construction axis name (followed when edited) | {origin, dir} (origin coordinates may be length expressions; the pattern follows them) | {edge|face: [x,y,z]} (a straight or circular edge, or a cylinder, cone or torus face: about its axis, followed as the model changes) | {sketch, curve} (a line of a sketch, followed as the sketch changes); count; angle? (default 360 deg; partial arcs include both ends); alignment?: left|center|right (default right; original stays fixed); reversed?: bool (Flip; selects the extra side for even centered counts); join?: bool (join the bodies copied from and their copies where they touch or overlap; copies that touch nothing stay bodies of their own; default false); skip?: [instance numbers] omits whole placements; skip_members?: [[instance, feature name or ID, zero-based member]] omits individual openings (features and bodies only; 1 is the original and always stays, 2 is the first copy). Saved placement steps and stable member identities can be sent back unchanged; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Arrange",
      "in_menu": true,
      "label": "Circular Pattern",
      "tab": "Model"
    }
  ],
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
| 0.77.0 (current) | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | input: modified, output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | input: modified, output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
