{
  "referenceBackend": "solidcraft",
  "referenceCategory": "appearance",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "appearance.paint",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/appearance.paint.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/appearance.paint.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/appearance.paint.json)

## Input JSON Schema

\`appearance.paint\` takes a look exactly as \`appearance.assign\` does — the same six keys, read by the same parser (\`cmd::appearance\_look\`) — and \`done: true\` to end the UI's paint tool.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearance ` | ` string \| null ` | No | A library appearance's name or a starter recipe's name or stable \`starter.\*\` id (see \`appearance.library\`). With \`color\` too, that colour under this name. | default: ` null ` |
| ` color ` | [` Color `](#input-json-schema-type-color) \| ` null ` | No | The colour, \`"#rrggbb"\` or \`\[r, g, b\]\` (0–255); with \`appearance\`, it replaces the recipe's colour. |  |
| ` done ` | ` boolean \| null ` | No | \`true\` ends the UI's paint tool; no look is read. | default: ` null ` |
| ` emissive ` | [` Emissive `](#input-json-schema-type-emissive) \| ` null ` | No | The glow of a lit surface, such as an LED (needs \`color\` or \`appearance\`). Left out or \`null\`, the look has none. |  |
| ` name ` | [` LookLabel `](#input-json-schema-type-looklabel) \| ` null ` | No | A label for the look: needs \`color\`, not with \`appearance\`. |  |
| ` opacity ` | ` number \| null ` | No | 0 (clear) to 1 (opaque). Default: 1, or the appearance's own. | default: ` null `; format: ` "double" ` |
| ` pbr ` | [` PbrParameters `](#input-json-schema-type-pbrparameters) \| ` null ` | No | The opaque PBR response (needs \`color\` or \`appearance\`, and opacity 1). |  |


### Structure: ` color `

- ` anyOf 1 ` — [` Color `](#input-json-schema-type-color)
- ` anyOf 2 ` — ` null `

### Structure: ` emissive `

- ` anyOf 1 ` — [` Emissive `](#input-json-schema-type-emissive)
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`appearance.paint` takes a look exactly as `appearance.assign` does — the same six keys, read\nby the same parser (`cmd::appearance_look`) — and `done: true` to end the UI's paint tool.",
  "properties": {
    "appearance": {
      "default": null,
      "description": "A library appearance's name or a starter recipe's name or stable `starter.*` id (see\n`appearance.library`). With `color` too, that colour under this name.",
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
      "description": "The colour, `\"#rrggbb\"` or `[r, g, b]` (0–255); with `appearance`, it replaces the\nrecipe's colour."
    },
    "done": {
      "default": null,
      "description": "`true` ends the UI's paint tool; no look is read.",
      "type": [
        "boolean",
        "null"
      ]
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
    "name": {
      "anyOf": [
        {
          "$ref": "#/$defs/LookLabel"
        },
        {
          "type": "null"
        }
      ],
      "description": "A label for the look: needs `color`, not with `appearance`."
    },
    "opacity": {
      "default": null,
      "description": "0 (clear) to 1 (opaque). Default: 1, or the appearance's own.",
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
      "description": "The opaque PBR response (needs `color` or `appearance`, and opacity 1)."
    }
  },
  "title": "AppearancePaintParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What a paint request answers: one of the two objects the handler returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` done ` | ` boolean \| null ` | No | \`true\` when \`done: true\` ended the tool. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` look ` | [` LookReply `](#output-json-schema-type-lookreply) \| ` null ` | No | The look to paint with, when the call gave one. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` look `

- ` anyOf 1 ` — [` LookReply `](#output-json-schema-type-lookreply)
- ` anyOf 2 ` — ` null `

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
  "description": "What a paint request answers: one of the two objects the handler returns.",
  "properties": {
    "done": {
      "description": "`true` when `done: true` ended the tool.",
      "type": [
        "boolean",
        "null"
      ]
    },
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
      "description": "The look to paint with, when the call gave one."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "AppearancePaintResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
appearance or color/name/opacity/pbr: appearance.assign look parameters; validates and returns look for ui.start paint. done?: true ends the UI tool. Programmatic calls never open UI.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "appearance.paint",
  "label": "Paint Appearance",
  "panel": "",
  "params": "appearance or color/name/opacity/pbr: appearance.assign look parameters; validates and returns look for ui.start paint. done?: true ends the UI tool. Programmatic calls never open UI.",
  "ribbon": [],
  "shortcut": "B",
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
| 0.74.0 | unchanged | input: modified |
| 0.73.0 | metadata changed | unchanged |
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
