{
  "referenceBackend": "solidcraft",
  "referenceCategory": "frame",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "frame.profile.list",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/frame.profile.list.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/frame.profile.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/frame.profile.list.json)

## Input JSON Schema

List the built-in profiles and the standard steel sizes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` family ` | [` FamilyParam `](#input-json-schema-type-familyparam) \| ` null ` | No | List only this family's sizes. Default: every family. |  |


### Structure: ` family `

- ` anyOf 1 ` — [` FamilyParam `](#input-json-schema-type-familyparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FamilyParam

` string `

A family of standard steel sizes. enum: ` ["RSC", "PFC", "RSA", "SHS", "RHS", "CHS"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FamilyParam": {
      "description": "A family of standard steel sizes.",
      "enum": [
        "RSC",
        "PFC",
        "RSA",
        "SHS",
        "RHS",
        "CHS"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the built-in profiles and the standard steel sizes.",
  "properties": {
    "family": {
      "anyOf": [
        {
          "$ref": "#/$defs/FamilyParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "List only this family's sizes. Default: every family."
    }
  },
  "title": "ProfileListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`frame.profile.list\` returns: the built-in profiles, each SolidCraft's own parametric definition, and the standard steel sizes by name.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kinds ` | ` array ` of ([` ProfileKindInfo `](#output-json-schema-type-profilekindinfo)) | Yes | Every built-in profile kind. |  |
| ` sizes ` | ` array ` of ([` SizeFamilyInfo `](#output-json-schema-type-sizefamilyinfo)) | Yes | The standard sizes, family by family (only \`family\`'s when it is given). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` kinds `

- ` Array item ` — [` ProfileKindInfo `](#output-json-schema-type-profilekindinfo)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sizes `

- ` Array item ` — [` SizeFamilyInfo `](#output-json-schema-type-sizefamilyinfo)

### Referenced types

#### Output JSON Schema type ProfileKindInfo

` object `

One built-in profile kind.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` example ` | [` ProfileOut `](#output-json-schema-type-profileout) | Yes | A complete example profile. |  |
| ` kind ` | ` string ` | Yes | The kind's id, as \`profile.kind\` takes it. |  |
| ` label ` | ` string ` | Yes | The kind's name for people. |  |
| ` optional ` | ` array ` of (` string `) | Yes | The dimensions that default when left out. |  |
| ` required ` | ` array ` of (` string `) | Yes | The dimensions it needs. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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

#### Output JSON Schema type SizeFamilyInfo

` object `

One family of standard steel sizes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` family ` | ` string ` | Yes | The family's letters, which its sizes' names start with (\`RSC\`). |  |
| ` kind ` | ` string ` | Yes | The built-in profile kind its sizes are. |  |
| ` names ` | ` array ` of (` string `) | Yes | Every size's name, as \`profile.size\` takes it (\`RSC 203x89\`). |  |
| ` source ` | ` string ` | Yes | The published table their dimensions were read from. |  |
| ` standard ` | ` string ` | Yes | The standard the sizes come from. |  |
| ` additional ` | ` array ` of (` string `) | No | The sizes the table adds to the standard's own range. Left out when there are none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ProfileKindInfo": {
      "description": "One built-in profile kind.",
      "properties": {
        "example": {
          "$ref": "#/$defs/ProfileOut",
          "description": "A complete example profile."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "The kind's id, as `profile.kind` takes it.",
          "type": "string"
        },
        "label": {
          "description": "The kind's name for people.",
          "type": "string"
        },
        "optional": {
          "description": "The dimensions that default when left out.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "required": {
          "description": "The dimensions it needs.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "kind",
        "label",
        "required",
        "optional",
        "example"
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
    "SizeFamilyInfo": {
      "description": "One family of standard steel sizes.",
      "properties": {
        "additional": {
          "description": "The sizes the table adds to the standard's own range. Left out when there are none.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "family": {
          "description": "The family's letters, which its sizes' names start with (`RSC`).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "The built-in profile kind its sizes are.",
          "type": "string"
        },
        "names": {
          "description": "Every size's name, as `profile.size` takes it (`RSC 203x89`).",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "source": {
          "description": "The published table their dimensions were read from.",
          "type": "string"
        },
        "standard": {
          "description": "The standard the sizes come from.",
          "type": "string"
        }
      },
      "required": [
        "family",
        "kind",
        "standard",
        "source",
        "names"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `frame.profile.list` returns: the built-in profiles, each SolidCraft's own parametric\ndefinition, and the standard steel sizes by name.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kinds": {
      "description": "Every built-in profile kind.",
      "items": {
        "$ref": "#/$defs/ProfileKindInfo"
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
    "sizes": {
      "description": "The standard sizes, family by family (only `family`'s when it is given).",
      "items": {
        "$ref": "#/$defs/SizeFamilyInfo"
      },
      "type": "array"
    }
  },
  "required": [
    "kinds",
    "sizes"
  ],
  "title": "ProfileListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
family?: RSC|PFC|RSA|SHS|RHS|CHS (list only that family's sizes). Returns kinds: [{kind, label, required, optional, example}]: the built-in profiles, each SolidCraft's own parametric definition; and sizes: [{family, kind, standard, source, names, additional?}]: the standard steel sizes by name, each family with the published table its dimensions come from (frame.profile.properties with {profile: {size}} gives a size's dimensions and section)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "library",
  "id": "frame.profile.list",
  "label": "Profile Library",
  "panel": "",
  "params": "family?: RSC|PFC|RSA|SHS|RHS|CHS (list only that family's sizes). Returns kinds: [{kind, label, required, optional, example}]: the built-in profiles, each SolidCraft's own parametric definition; and sizes: [{family, kind, standard, source, names, additional?}]: the standard steel sizes by name, each family with the published table its dimensions come from (frame.profile.properties with {profile: {size}} gives a size's dimensions and section)",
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
| [0.57.0](../../0.57.0/commands/frame.profile.list.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/frame.profile.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/frame.profile.list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/frame.profile.list.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/frame.profile.list.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/frame.profile.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/frame.profile.list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/frame.profile.list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/frame.profile.list.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/frame.profile.list.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/frame.profile.list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
