{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "render.library.appearance.apply",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/render.library.appearance.apply.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/render.library.appearance.apply.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/render.library.appearance.apply.json)

## Input JSON Schema

Apply a library surface's or a Selene appearance's original scalar look (colour, opacity and PBR response) to bodies, through the ordinary appearance assignment, in one undo step. The physical properties of the bodies are kept. Spatial maps and advanced target effects are left out.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies to give the look, by exact name: 1 to 256, each 1 to 1024 bytes without control characters. | minItems: ` 1 `; maxItems: ` 256 ` |
| ` id ` | ` string ` | Yes | The appearance: a surface (\`SURF-…\`) or a Selene appearance (\`SELENE-AP-…\`), as \`render.library.list\` gives its id. | pattern: ` "^[A-Za-z0-9_-]{1,128}$" ` |
| ` variant ` | ` string ` | Yes | Always \`uniform\_opaque\`: the original scalar look as one opaque colour. | enum: ` ["uniform_opaque"] ` |


### Structure: ` bodies `

- ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 1024 `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Apply a library surface's or a Selene appearance's original scalar look (colour, opacity and\nPBR response) to bodies, through the ordinary appearance assignment, in one undo step. The\nphysical properties of the bodies are kept. Spatial maps and advanced target effects are\nleft out.",
  "properties": {
    "bodies": {
      "description": "The bodies to give the look, by exact name: 1 to 256, each 1 to 1024 bytes without\ncontrol characters.",
      "items": {
        "maxLength": 1024,
        "minLength": 1,
        "type": "string"
      },
      "maxItems": 256,
      "minItems": 1,
      "type": "array"
    },
    "id": {
      "description": "The appearance: a surface (`SURF-…`) or a Selene appearance (`SELENE-AP-…`), as\n`render.library.list` gives its id.",
      "pattern": "^[A-Za-z0-9_-]{1,128}$",
      "type": "string"
    },
    "variant": {
      "description": "Always `uniform_opaque`: the original scalar look as one opaque colour.",
      "enum": [
        "uniform_opaque"
      ],
      "type": "string"
    }
  },
  "required": [
    "id",
    "variant",
    "bodies"
  ],
  "title": "AppearanceApplyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.library.appearance.apply\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearance ` | [` LibraryLook `](#output-json-schema-type-librarylook) | Yes | The look as it was assigned. |  |
| ` assignment ` | [` AppearanceAssignResult `](#output-json-schema-type-appearanceassignresult) | Yes | What \`appearance.assign\` reports for the bodies. |  |
| ` engineering_properties_unchanged ` | ` boolean ` | Yes | Always true: the bodies' materials and physical properties are as they were. |  |
| ` id ` | ` string ` | Yes | The appearance's id. |  |
| ` omitted ` | ` array ` of (` string `) | Yes | What the library's description of the appearance leaves out of this look. |  |
| ` variant ` | ` string ` | Yes | Always \`uniform\_opaque\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` omitted `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type AppearanceAssignResult

` object `

What \`appearance.assign\` returns: the targets, and the look they got (\`null\`: cleared).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearance ` | [` LookReply `](#output-json-schema-type-lookreply) \| ` null ` | Yes |  |  |
| ` bodies ` | ` array ` of (` string `) | Yes |  |  |
| ` components ` | ` array ` of (` integer `) | Yes | The components, by id. |  |
| ` faces ` | ` array ` of ([` FaceSpot `](#output-json-schema-type-facespot)) | Yes |  |  |
| ` entry ` | ` string \| null ` | No | The library entry the look was copied from, when \`entry\` gave it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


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


#### Output JSON Schema type LibraryLook

` object `

A library appearance's look, as \`render.library.appearance.apply\` hands it to \`appearance.assign\`. The library gives the values, so they are kept as it gives them.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies it was given to. |  |
| ` color ` | ` array ` of (` integer `) \| ` string ` | Yes | A surface's colour is \`\[r, g, b\]\` (0 to 255), a Selene appearance's \`"#rrggbb"\`. |  |
| ` name ` | ` string ` | Yes | The appearance's id and name, at most 128 characters. |  |
| ` opacity ` | ` number ` | Yes | Always 1: the look is opaque. |  |
| ` pbr ` | ` object ` | Yes | The PBR response. |  |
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
    "AppearanceAssignResult": {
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
      "type": "object"
    },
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
    "LibraryLook": {
      "description": "A library appearance's look, as `render.library.appearance.apply` hands it to\n`appearance.assign`. The library gives the values, so they are kept as it gives them.",
      "properties": {
        "bodies": {
          "description": "The bodies it was given to.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "color": {
          "anyOf": [
            {
              "items": {
                "maximum": 255,
                "minimum": 0,
                "type": "integer"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            {
              "type": "string"
            }
          ],
          "description": "A surface's colour is `[r, g, b]` (0 to 255), a Selene appearance's `\"#rrggbb\"`."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The appearance's id and name, at most 128 characters.",
          "type": "string"
        },
        "opacity": {
          "description": "Always 1: the look is opaque.",
          "type": "number"
        },
        "pbr": {
          "description": "The PBR response.",
          "properties": {
            "dielectric_ior": {
              "description": "The refractive index of its dielectric part.",
              "type": "number"
            },
            "metallic": {
              "description": "0 (a dielectric) to 1 (a metal).",
              "type": "number"
            },
            "roughness": {
              "description": "0 (smooth) to 1 (rough).",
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
      "required": [
        "name",
        "color",
        "opacity",
        "pbr",
        "bodies"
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
  "description": "What `render.library.appearance.apply` returns.",
  "properties": {
    "appearance": {
      "$ref": "#/$defs/LibraryLook",
      "description": "The look as it was assigned."
    },
    "assignment": {
      "$ref": "#/$defs/AppearanceAssignResult",
      "description": "What `appearance.assign` reports for the bodies."
    },
    "engineering_properties_unchanged": {
      "description": "Always true: the bodies' materials and physical properties are as they were.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "The appearance's id.",
      "type": "string"
    },
    "omitted": {
      "description": "What the library's description of the appearance leaves out of this look.",
      "items": {
        "type": "string"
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
    "variant": {
      "description": "Always `uniform_opaque`.",
      "type": "string"
    }
  },
  "required": [
    "id",
    "variant",
    "omitted",
    "appearance",
    "assignment",
    "engineering_properties_unchanged"
  ],
  "title": "AppearanceApplied",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id: SURF-* or SELENE-AP-*; variant: uniform_opaque (required); bodies: 1..256 exact body names. Applies the original scalar baseline through ordinary appearance assignment in one undo, preserving physical properties. Spatial maps and advanced target effects are explicitly excluded.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "render.library.appearance.apply",
  "label": "Apply Library Opaque Appearance",
  "panel": "",
  "params": "id: SURF-* or SELENE-AP-*; variant: uniform_opaque (required); bodies: 1..256 exact body names. Applies the original scalar baseline through ordinary appearance assignment in one undo, preserving physical properties. Spatial maps and advanced target effects are explicitly excluded.",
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
| 0.79.0 (current) | unchanged | output: modified |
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
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
