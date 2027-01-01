{
  "referenceBackend": "solidcraft",
  "referenceCategory": "appearance",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "appearance.copy",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/appearance.copy.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/appearance.copy.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/appearance.copy.json)

## Input JSON Schema

\`appearance.copy\` takes one parameter, the \`appearance.chain\` target whose look goes into the session's look clipboard. Unlike \`appearance.pick\_up\`, which asks the UI to sample one, this call has no form without a target.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` target ` | [` ChainTarget `](#input-json-schema-type-chaintarget) | Yes | The body, face or component whose look to copy. |  |


### Referenced types

#### Input JSON Schema type ChainTarget

` object ` \| ` object ` \| ` object `

A body, one of its faces, or a component: \{body\}, \{body, face\} or \{component\}.

- ` anyOf 1 ` — ` object `
    - ` body ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 4096 `
- ` anyOf 2 ` — ` object `
    - ` body ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 4096 `
    - ` face ` — ` integer ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` integer `: minimum: ` 0 `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `
- ` anyOf 3 ` — ` object `
    - ` component ` — ` string ` \| ` integer ` (required in this object)
        - ` anyOf 1 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `
        - ` anyOf 2 ` — ` integer `: minimum: ` 0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "ChainTarget": {
      "anyOf": [
        {
          "additionalProperties": false,
          "properties": {
            "body": {
              "maxLength": 4096,
              "minLength": 1,
              "type": "string"
            }
          },
          "required": [
            "body"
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
            "face": {
              "anyOf": [
                {
                  "minimum": 0,
                  "type": "integer"
                },
                {
                  "maxLength": 512,
                  "minLength": 1,
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "body",
            "face"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "component": {
              "anyOf": [
                {
                  "maxLength": 4096,
                  "minLength": 1,
                  "type": "string"
                },
                {
                  "minimum": 0,
                  "type": "integer"
                }
              ]
            }
          },
          "required": [
            "component"
          ],
          "type": "object"
        }
      ],
      "description": "A body, one of its faces, or a component: {body}, {body, face} or {component}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`appearance.copy` takes one parameter, the `appearance.chain` target whose look goes into the\nsession's look clipboard. Unlike `appearance.pick_up`, which asks the UI to sample one, this call\nhas no form without a target.",
  "properties": {
    "target": {
      "$ref": "#/$defs/ChainTarget",
      "description": "The body, face or component whose look to copy."
    }
  },
  "required": [
    "target"
  ],
  "title": "AppearanceCopyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What a copy request answers: the look that went into the clipboard, which is what \`appearance.paste\` then applies. The clipboard is transient session state: nothing is saved with the design and no dialog opens.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` look ` | [` LookReply `](#output-json-schema-type-lookreply) | Yes | The look that was copied. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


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
  "description": "What a copy request answers: the look that went into the clipboard, which is what\n`appearance.paste` then applies. The clipboard is transient session state: nothing is saved with\nthe design and no dialog opens.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "look": {
      "$ref": "#/$defs/LookReply",
      "description": "The look that was copied."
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
    "look"
  ],
  "title": "AppearanceCopyResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
target: appearance.chain target. Copies its resolved look to a transient session clipboard. No document change or dialogs.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "copy",
  "id": "appearance.copy",
  "label": "Copy Look",
  "panel": "",
  "params": "target: appearance.chain target. Copies its resolved look to a transient session clipboard. No document change or dialogs.",
  "ribbon": [],
  "shortcut": "Ctrl+Alt+C",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | input: introduced, output: introduced |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
