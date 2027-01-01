{
  "referenceBackend": "solidcraft",
  "referenceCategory": "appearance",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "appearance.paste",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/appearance.paste.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/appearance.paste.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/appearance.paste.json)

## Input JSON Schema

\`appearance.paste\` takes the targets of \`appearance.assign\` and no look of its own: it applies what \`appearance.copy\` put in the session's look clipboard. Naming a look here (\`appearance\`, \`color\`, \`opacity\`, \`name\`, \`pbr\` or \`emissive\`) is refused rather than dropped in silence, and the reply is the same object \`appearance.assign\` answers with.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Bodies, by name (a placed copy's name, \`KB (K:2)\`, means the body it shows). |  |
| ` body ` | ` string \| null ` | No | The body the \`faces\` points are on, for points that don't name one. Default: the nearest body with a face there. | default: ` null ` |
| ` components ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Components, by name or id, or a placement's name (\`K:2\`). |  |
| ` faces ` | [` FaceSpots `](#input-json-schema-type-facespots) \| ` null ` | No | Faces, by a point on each or by name (as \`model.faces\` lists it), at most 10000. |  |


### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` components `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` faces `

- ` anyOf 1 ` — [` FaceSpots `](#input-json-schema-type-facespots)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FaceSpots

` array ` of ([` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` string `)

One entry per face: a point on it in mm, \[x, y, z\] or \{"point": \[x, y, z\], "body": name\} to say which body, or its name from model.faces. maxItems: ` 10000 `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` string `
    - ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
    - ` anyOf 2 ` — ` object `
        - ` body ` — ` string `
        - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
    - ` anyOf 3 ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `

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
  "description": "`appearance.paste` takes the targets of `appearance.assign` and no look of its own: it applies\nwhat `appearance.copy` put in the session's look clipboard. Naming a look here (`appearance`,\n`color`, `opacity`, `name`, `pbr` or `emissive`) is refused rather than dropped in silence, and the reply is\nthe same object `appearance.assign` answers with.",
  "properties": {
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
    }
  },
  "title": "AppearancePasteParams",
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
bodies/faces/components: appearance.assign targets, and no look keys: the look is the one appearance.copy put in the clipboard. Applies it atomically in one undo step; no dialogs.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "paste",
  "id": "appearance.paste",
  "label": "Paste Look",
  "panel": "",
  "params": "bodies/faces/components: appearance.assign targets, and no look keys: the look is the one appearance.copy put in the clipboard. Applies it atomically in one undo step; no dialogs.",
  "ribbon": [],
  "shortcut": "Ctrl+Alt+V",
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
| 0.79.0 (current) | unchanged | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: introduced, output: introduced |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
