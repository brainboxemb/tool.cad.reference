{
  "referenceBackend": "solidcraft",
  "referenceCategory": "appearance",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "appearance.chain",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/appearance.chain.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/appearance.chain.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/appearance.chain.json)

## Input JSON Schema

\`appearance.chain\` takes one parameter: the body, face or component whose look chain to read. This is the same target \`appearance.copy\` and \`appearance.pick\_up\` take; reading a chain changes nothing, so unlike the pick-up it has no ask-the-UI form.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` target ` | [` ChainTarget `](#input-json-schema-type-chaintarget) | Yes | The body, face or component whose look chain to read. |  |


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
  "description": "`appearance.chain` takes one parameter: the body, face or component whose look chain to read.\nThis is the same target `appearance.copy` and `appearance.pick_up` take; reading a chain changes\nnothing, so unlike the pick-up it has no ask-the-UI form.",
  "properties": {
    "target": {
      "$ref": "#/$defs/ChainTarget",
      "description": "The body, face or component whose look chain to read."
    }
  },
  "required": [
    "target"
  ],
  "title": "AppearanceChainParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What a chain request answers: the four levels in precedence order and the one that decides what the target shows. Nothing is written to the design. Imported paint is a display fallback outside these four steps, so a target with no look anywhere answers with four empty steps.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` string \| null ` | Yes | Which step decides the target's look, \`null\` when none of them does. |  |
| ` steps ` | ` array ` of ([` ChainStep `](#output-json-schema-type-chainstep)) | Yes | The four levels, in precedence order: face, body, component, material. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` steps `

- ` Array item ` — [` ChainStep `](#output-json-schema-type-chainstep)

### Referenced types

#### Output JSON Schema type ChainStep

` object `

One level of a target's look chain and what is assigned there. The four levels are always reported, in precedence order, so a caller can see which assignment wins and which are empty.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` look ` | [` LookReply `](#output-json-schema-type-lookreply) \| ` null ` | Yes | The look assigned at this level, \`null\` when nothing is. A component's \`material\` step is the common default look of the bodies it owns directly, \`null\` when they differ or there are none. |  |
| ` step ` | ` string ` | Yes | The level: \`face\`, \`body\`, \`component\` or \`material\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
    "ChainStep": {
      "description": "One level of a target's look chain and what is assigned there. The four levels are always\nreported, in precedence order, so a caller can see which assignment wins and which are empty.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "look": {
          "anyOf": [
            {
              "$ref": "#/$defs/LookReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "The look assigned at this level, `null` when nothing is. A component's `material` step is\nthe common default look of the bodies it owns directly, `null` when they differ or there are\nnone."
        },
        "step": {
          "description": "The level: `face`, `body`, `component` or `material`.",
          "type": "string"
        }
      },
      "required": [
        "step",
        "look"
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
  "description": "What a chain request answers: the four levels in precedence order and the one that decides what\nthe target shows. Nothing is written to the design. Imported paint is a display fallback outside\nthese four steps, so a target with no look anywhere answers with four empty steps.",
  "properties": {
    "active": {
      "description": "Which step decides the target's look, `null` when none of them does.",
      "type": [
        "string",
        "null"
      ]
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
    "steps": {
      "description": "The four levels, in precedence order: face, body, component, material.",
      "items": {
        "$ref": "#/$defs/ChainStep"
      },
      "type": "array"
    }
  },
  "required": [
    "steps",
    "active"
  ],
  "title": "AppearanceChainResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
target: {body: name} | {body: name, face: zero-based model.faces index} | {component: name or id}; a placed copy's name (`KB (K:2)`, `K:2`) means the body or component it shows. Returns steps [{step: face|body|component|material, look: {name,color,opacity,pbr?} or null}] in precedence order and active (step or null). Component material is the common default look of its directly owned bodies, null if mixed/empty. Imported paint is a display fallback outside the four steps. Read-only; no dialogs
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "appearance.chain",
  "label": "Appearance Chain",
  "panel": "",
  "params": "target: {body: name} | {body: name, face: zero-based model.faces index} | {component: name or id}; a placed copy's name (`KB (K:2)`, `K:2`) means the body or component it shows. Returns steps [{step: face|body|component|material, look: {name,color,opacity,pbr?} or null}] in precedence order and active (step or null). Component material is the common default look of its directly owned bodies, null if mixed/empty. Imported paint is a display fallback outside the four steps. Read-only; no dialogs",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | input: introduced, output: introduced |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
