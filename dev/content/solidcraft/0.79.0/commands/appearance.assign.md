{
  "referenceBackend": "solidcraft",
  "referenceCategory": "appearance",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "appearance.assign",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/appearance.assign.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/appearance.assign.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/appearance.assign.json)

## Input JSON Schema

Give bodies, faces or components a look, or clear theirs: a library appearance or a starter recipe by \`appearance\`, or a \`color\`. With neither (or \`color: null\`) the targets' own looks are cleared, so a face follows its body, a body its component and a component its material. One undo step; no dialogs.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearance ` | ` string \| null ` | No | A library appearance's name or a starter recipe's name or stable \`starter.\*\` id (see \`appearance.library\`). In the app, also a look's name or entry ID in the local library the Appearance panel keeps; a name several of its looks share is refused. With \`color\` too, that colour under this name. A recipe that needs refraction (the glass ones) is refused. | default: ` null ` |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Bodies, by name (a placed copy's name, \`KB (K:2)\`, means the body it shows). |  |
| ` body ` | ` string \| null ` | No | The body the \`faces\` points are on, for points that don't name one. Default: the nearest body with a face there. | default: ` null ` |
| ` color ` | [` Color `](#input-json-schema-type-color) \| ` null ` | No | The colour, \`"#rrggbb"\` or \`\[r, g, b\]\` (0–255); with \`appearance\`, it replaces the recipe's colour. \`null\` (without \`appearance\`) clears the targets' looks. |  |
| ` components ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Components, by name or id, or a placement's name (\`K:2\`). |  |
| ` emissive ` | [` Emissive `](#input-json-schema-type-emissive) \| ` null ` | No | The glow of a lit surface, such as an LED (needs \`color\` or \`appearance\`). Left out or \`null\`, the look has none. |  |
| ` entry ` | ` string \| null ` | No | A library appearance entry's id (\`library.entry.list\`), in place of the look keys: its look, copied into the design with a receipt (\`library.entry.status\`). | default: ` null ` |
| ` faces ` | [` FaceSpots `](#input-json-schema-type-facespots) \| ` null ` | No | Faces, by a point on each or by name (as \`model.faces\` lists it), at most 10000. |  |
| ` name ` | [` LookLabel `](#input-json-schema-type-looklabel) \| ` null ` | No | A label for a copied look: needs \`color\`, not with \`appearance\`. |  |
| ` opacity ` | ` number \| null ` | No | 0 (clear) to 1 (opaque). Default: 1, or the appearance's own. With \`color\` alone it must be within 0–1; with \`appearance\` it is clamped there. | default: ` null `; format: ` "double" ` |
| ` pbr ` | [` PbrParameters `](#input-json-schema-type-pbrparameters) \| ` null ` | No | The opaque PBR response (needs \`color\` or \`appearance\`, and opacity 1). Left out, a recipe keeps its own; \`null\` clears it. |  |


### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` color `

- ` anyOf 1 ` — [` Color `](#input-json-schema-type-color)
- ` anyOf 2 ` — ` null `

### Structure: ` components `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` emissive `

- ` anyOf 1 ` — [` Emissive `](#input-json-schema-type-emissive)
- ` anyOf 2 ` — ` null `

### Structure: ` faces `

- ` anyOf 1 ` — [` FaceSpots `](#input-json-schema-type-facespots)
- ` anyOf 2 ` — ` null `

### Structure: ` name `

- ` anyOf 1 ` — [` LookLabel `](#input-json-schema-type-looklabel)
- ` anyOf 2 ` — ` null `

### Structure: ` pbr `

- ` anyOf 1 ` — [` PbrParameters `](#input-json-schema-type-pbrparameters)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Color

` string ` \| ` array ` of (` number `)

A colour: "#rrggbb" or \[r, g, b\] with values 0–255.

- ` anyOf 1 ` — ` string `: pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*#*(?:[0-9A-Fa-f]{2}\|\\+[0-9A-Fa-f]){3}[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `
- ` anyOf 2 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: minimum: ` 0 `; maximum: ` 255 `

#### Input JSON Schema type Emissive

` object `

The glow a surface gives off by itself: its colour, and its strength, where 0 is off and 1 gives off exactly that colour.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` color ` | [` Color `](#input-json-schema-type-color) | Yes |  |  |
| ` strength ` | ` number ` | Yes |  | minimum: ` 0 `; maximum: ` 10000.0 ` |


#### Input JSON Schema type FaceSpots

` array ` of ([` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` string `)

One entry per face: a point on it in mm, \[x, y, z\] or \{"point": \[x, y, z\], "body": name\} to say which body, or its name from model.faces. maxItems: ` 10000 `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` string `
    - ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
    - ` anyOf 2 ` — ` object `
        - ` body ` — ` string `
        - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
    - ` anyOf 3 ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `

#### Input JSON Schema type LookLabel

` string `

A label for a copied look, without control characters. minLength: ` 1 `; maxLength: ` 128 `


#### Input JSON Schema type PbrParameters

` object `

An opaque PBR response. All three values are required.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dielectric_ior ` | ` number ` | Yes |  | minimum: ` 1 `; maximum: ` 3 ` |
| ` metallic ` | ` number ` | Yes |  | minimum: ` 0 `; maximum: ` 1 ` |
| ` roughness ` | ` number ` | Yes |  | minimum: ` 0.045 `; maximum: ` 1 ` |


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

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Color": {
      "anyOf": [
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*#*(?:[0-9A-Fa-f]{2}|\\+[0-9A-Fa-f]){3}[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "items": {
            "maximum": 255,
            "minimum": 0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      ],
      "description": "A colour: \"#rrggbb\" or [r, g, b] with values 0–255."
    },
    "Emissive": {
      "additionalProperties": false,
      "description": "The glow a surface gives off by itself: its colour, and its strength, where 0 is off and 1 gives off exactly that colour.",
      "properties": {
        "color": {
          "$ref": "#/$defs/Color"
        },
        "strength": {
          "maximum": 10000.0,
          "minimum": 0,
          "type": "number"
        }
      },
      "required": [
        "color",
        "strength"
      ],
      "type": "object"
    },
    "FaceSpots": {
      "description": "One entry per face: a point on it in mm, [x, y, z] or {\"point\": [x, y, z], \"body\": name} to say which body, or its name from model.faces.",
      "items": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "properties": {
              "body": {
                "type": "string"
              },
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
        ]
      },
      "maxItems": 10000,
      "type": "array"
    },
    "LookLabel": {
      "description": "A label for a copied look, without control characters.",
      "maxLength": 128,
      "minLength": 1,
      "type": "string"
    },
    "PbrParameters": {
      "additionalProperties": false,
      "description": "An opaque PBR response. All three values are required.",
      "properties": {
        "dielectric_ior": {
          "maximum": 3,
          "minimum": 1,
          "type": "number"
        },
        "metallic": {
          "maximum": 1,
          "minimum": 0,
          "type": "number"
        },
        "roughness": {
          "maximum": 1,
          "minimum": 0.045,
          "type": "number"
        }
      },
      "required": [
        "metallic",
        "roughness",
        "dielectric_ior"
      ],
      "type": "object"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Give bodies, faces or components a look, or clear theirs: a library appearance or a starter\nrecipe by `appearance`, or a `color`. With neither (or `color: null`) the targets' own looks\nare cleared, so a face follows its body, a body its component and a component its material.\nOne undo step; no dialogs.",
  "properties": {
    "appearance": {
      "default": null,
      "description": "A library appearance's name or a starter recipe's name or stable `starter.*` id (see\n`appearance.library`). In the app, also a look's name or entry ID in the local library\nthe Appearance panel keeps; a name several of its looks share is refused. With `color`\ntoo, that colour under this name. A recipe that needs refraction (the glass ones) is\nrefused.",
      "type": [
        "string",
        "null"
      ]
    },
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Bodies, by name (a placed copy's name, `KB (K:2)`, means the body it shows)."
    },
    "body": {
      "default": null,
      "description": "The body the `faces` points are on, for points that don't name one. Default: the\nnearest body with a face there.",
      "type": [
        "string",
        "null"
      ]
    },
    "color": {
      "anyOf": [
        {
          "$ref": "#/$defs/Color"
        },
        {
          "type": "null"
        }
      ],
      "description": "The colour, `\"#rrggbb\"` or `[r, g, b]` (0–255); with `appearance`, it replaces the\nrecipe's colour. `null` (without `appearance`) clears the targets' looks."
    },
    "components": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Components, by name or id, or a placement's name (`K:2`)."
    },
    "emissive": {
      "anyOf": [
        {
          "$ref": "#/$defs/Emissive"
        },
        {
          "type": "null"
        }
      ],
      "description": "The glow of a lit surface, such as an LED (needs `color` or `appearance`). Left out or\n`null`, the look has none."
    },
    "entry": {
      "default": null,
      "description": "A library appearance entry's id (`library.entry.list`), in place of the look keys: its\nlook, copied into the design with a receipt (`library.entry.status`).",
      "type": [
        "string",
        "null"
      ]
    },
    "faces": {
      "anyOf": [
        {
          "$ref": "#/$defs/FaceSpots"
        },
        {
          "type": "null"
        }
      ],
      "description": "Faces, by a point on each or by name (as `model.faces` lists it), at most 10000."
    },
    "name": {
      "anyOf": [
        {
          "$ref": "#/$defs/LookLabel"
        },
        {
          "type": "null"
        }
      ],
      "description": "A label for a copied look: needs `color`, not with `appearance`."
    },
    "opacity": {
      "default": null,
      "description": "0 (clear) to 1 (opaque). Default: 1, or the appearance's own. With `color` alone it\nmust be within 0–1; with `appearance` it is clamped there.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "pbr": {
      "anyOf": [
        {
          "$ref": "#/$defs/PbrParameters"
        },
        {
          "type": "null"
        }
      ],
      "description": "The opaque PBR response (needs `color` or `appearance`, and opacity 1). Left out, a\nrecipe keeps its own; `null` clears it."
    }
  },
  "title": "AppearanceAssignParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`appearance.assign\` returns: the targets, and the look they got (\`null\`: cleared).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearance ` | [` LookReply `](#output-json-schema-type-lookreply) \| ` null ` | Yes |  |  |
| ` bodies ` | ` array ` of (` string `) | Yes |  |  |
| ` components ` | ` array ` of (` integer `) | Yes | The components, by id. |  |
| ` faces ` | ` array ` of ([` FaceSpot `](#output-json-schema-type-facespot)) | Yes |  |  |
| ` entry ` | ` string \| null ` | No | The library entry the look was copied from, when \`entry\` gave it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` appearance `

- ` anyOf 1 ` — [` LookReply `](#output-json-schema-type-lookreply)
- ` anyOf 2 ` — ` null `

### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` components `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` faces `

- ` Array item ` — [` FaceSpot `](#output-json-schema-type-facespot)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type EmissiveReply

` object `

A look's glow, as the appearance commands report it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` color ` | ` string ` | Yes | \`"#rrggbb"\`. |  |
| ` strength ` | ` number ` | Yes | Above 0; 1 gives off exactly that colour. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FaceSpot

` object `

A face with a look of its own: its body and the point on it the look was given at.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` point ` | ` array ` of (` number `) | Yes | \`\[x, y, z\]\` in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LookReply

` object `

A look, as the appearance commands report it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` color ` | ` string ` | Yes | \`"#rrggbb"\`. |  |
| ` name ` | ` string ` | Yes | The library appearance's or recipe's name, or the look's label (\`Custom\` for a plain colour). |  |
| ` opacity ` | ` number ` | Yes | 0 (clear) to 1 (opaque). | format: ` "double" ` |
| ` emissive ` | [` EmissiveReply `](#output-json-schema-type-emissivereply) \| ` null ` | No | Its glow, when it has one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` pbr ` | [` PbrReply `](#output-json-schema-type-pbrreply) \| ` null ` | No | Its opaque PBR response, when it has one. |  |


#### Output JSON Schema type PbrReply

` object `

A look's PBR response, as the appearance commands report it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dielectric_ior ` | ` number ` | Yes |  | format: ` "double" ` |
| ` metallic ` | ` number ` | Yes |  | format: ` "double" ` |
| ` roughness ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "EmissiveReply": {
      "description": "A look's glow, as the appearance commands report it.",
      "properties": {
        "color": {
          "description": "`\"#rrggbb\"`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "strength": {
          "description": "Above 0; 1 gives off exactly that colour.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "color",
        "strength"
      ],
      "type": "object"
    },
    "FaceSpot": {
      "description": "A face with a look of its own: its body and the point on it the look was given at.",
      "properties": {
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "`[x, y, z]` in mm.",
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
        "body",
        "point"
      ],
      "type": "object"
    },
    "LookReply": {
      "description": "A look, as the appearance commands report it.",
      "properties": {
        "color": {
          "description": "`\"#rrggbb\"`.",
          "type": "string"
        },
        "emissive": {
          "anyOf": [
            {
              "$ref": "#/$defs/EmissiveReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "Its glow, when it has one."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The library appearance's or recipe's name, or the look's label (`Custom` for a plain\ncolour).",
          "type": "string"
        },
        "opacity": {
          "description": "0 (clear) to 1 (opaque).",
          "format": "double",
          "type": "number"
        },
        "pbr": {
          "anyOf": [
            {
              "$ref": "#/$defs/PbrReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "Its opaque PBR response, when it has one."
        }
      },
      "required": [
        "name",
        "color",
        "opacity"
      ],
      "type": "object"
    },
    "PbrReply": {
      "description": "A look's PBR response, as the appearance commands report it.",
      "properties": {
        "dielectric_ior": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "metallic": {
          "format": "double",
          "type": "number"
        },
        "roughness": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "metallic",
        "roughness",
        "dielectric_ior"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `appearance.assign` returns: the targets, and the look they got (`null`: cleared).",
  "properties": {
    "appearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LookReply"
        },
        {
          "type": "null"
        }
      ]
    },
    "bodies": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "components": {
      "description": "The components, by id.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "entry": {
      "description": "The library entry the look was copied from, when `entry` gave it.",
      "type": [
        "string",
        "null"
      ]
    },
    "faces": {
      "items": {
        "$ref": "#/$defs/FaceSpot"
      },
      "type": "array"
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
    }
  },
  "required": [
    "bodies",
    "faces",
    "components",
    "appearance"
  ],
  "title": "AppearanceAssignResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies?: [names]; faces?: [[x,y,z] on faces] (body?: which body, default the nearest); components?: [names or ids, or occurrence names]; appearance?: library name or stable starter.* ID (appearance.library), or in the app a look's name or entry ID in the kept local library (a name several looks share is refused) | color: "#rrggbb" or [r, g, b] (0–255), opacity? (0–1, default 1); entry?: a library appearance entry's id (library.entry.list), in place of the look keys: its look, copied with its receipt (library.entry.status); name?: inert copied look label (requires color, mutually exclusive with appearance); pbr?: {metallic:0..1, roughness:0.045..1, dielectric_ior:1..3} (all three required; requires color/appearance and opacity 1); a starter ID or registered starter name resolves its recipe before color overrides; omitted pbr retains that response and pbr: null explicitly clears it. Unavailable glass recipes refuse through either selector. Other custom labels with an explicit color retain legacy scalar behavior. emissive?: {color, strength: 0 (off) to 10000} (requires color/appearance): the glow of a lit surface such as an LED, saved with the look and written to GLB; the views do not draw it yet; left out, the look has no glow. Neither appearance nor color (or color: null): clear, so the face follows its body, the body its component, the component its material; a clear at the exact point a face look is stored at (appearance.list) takes it away even where a rebuild left that point on no face
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "appearance.assign",
  "label": "Appearance",
  "panel": "MODIFY",
  "params": "bodies?: [names]; faces?: [[x,y,z] on faces] (body?: which body, default the nearest); components?: [names or ids, or occurrence names]; appearance?: library name or stable starter.* ID (appearance.library), or in the app a look's name or entry ID in the kept local library (a name several looks share is refused) | color: \"#rrggbb\" or [r, g, b] (0–255), opacity? (0–1, default 1); entry?: a library appearance entry's id (library.entry.list), in place of the look keys: its look, copied with its receipt (library.entry.status); name?: inert copied look label (requires color, mutually exclusive with appearance); pbr?: {metallic:0..1, roughness:0.045..1, dielectric_ior:1..3} (all three required; requires color/appearance and opacity 1); a starter ID or registered starter name resolves its recipe before color overrides; omitted pbr retains that response and pbr: null explicitly clears it. Unavailable glass recipes refuse through either selector. Other custom labels with an explicit color retain legacy scalar behavior. emissive?: {color, strength: 0 (off) to 10000} (requires color/appearance): the glow of a lit surface such as an LED, saved with the look and written to GLB; the views do not draw it yet; left out, the look has no glow. Neither appearance nor color (or color: null): clear, so the face follows its body, the body its component, the component its material; a clear at the exact point a face look is stored at (appearance.list) takes it away even where a rebuild left that point on no face",
  "ribbon": [
    {
      "group": "Materials",
      "in_menu": false,
      "label": "Appearance",
      "tab": "Manage"
    }
  ],
  "shortcut": "A",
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | input: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | input: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
