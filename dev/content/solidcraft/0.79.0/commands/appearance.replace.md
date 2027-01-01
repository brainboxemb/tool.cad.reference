{
  "referenceBackend": "solidcraft",
  "referenceCategory": "appearance",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "appearance.replace",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/appearance.replace.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/appearance.replace.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/appearance.replace.json)

## Input JSON Schema

\`appearance.replace\` rewrites the saved overrides that match \`from\` exactly — label, colour, opacity and PBR alike — with \`to\`, in \`scope\` or in the whole design. One undo step; a call that matches nothing changes neither the design nor its history. Physical-material defaults are outside its scope.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | [` ReplaceLook `](#input-json-schema-type-replacelook) | Yes | The look to replace: a library appearance or starter recipe by name, or a look object. |  |
| ` to ` | [` ReplaceLook `](#input-json-schema-type-replacelook) | Yes | The look to write in its place, in the same two forms. |  |
| ` scope ` | [` ReplaceScope `](#input-json-schema-type-replacescope) | No | Which saved overrides to search: \`\{bodies\}\` and/or \`\{components\}\`. Left out, every override in the design, including hidden and suppressed ones. |  |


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


#### Input JSON Schema type FavoriteLook

` object `

The look \`appearance.favorite\` asks about: the same six keys \`appearance.assign\` and \`appearance.paint\` take, read by the same parser (\`cmd::appearance\_look\`), so a call either names a library appearance or a starter recipe, or describes a look by \`color\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearance ` | ` string \| null ` | No | A library appearance's name or a starter recipe's name or stable \`starter.\*\` id (see \`appearance.library\`). With \`color\` too, that colour under this name. | default: ` null ` |
| ` color ` | [` Color `](#input-json-schema-type-color) \| ` null ` | No | The colour, \`"#rrggbb"\` or \`\[r, g, b\]\` (0–255); with \`appearance\`, it replaces the recipe's colour. |  |
| ` emissive ` | [` Emissive `](#input-json-schema-type-emissive) \| ` null ` | No | The glow of a lit surface, such as an LED (needs \`color\` or \`appearance\`). Left out or \`null\`, the look has none. |  |
| ` name ` | [` LookLabel `](#input-json-schema-type-looklabel) \| ` null ` | No | A label for the look: needs \`color\`, not with \`appearance\`. |  |
| ` opacity ` | ` number \| null ` | No | 0 (clear) to 1 (opaque). Default: 1, or the appearance's own. | default: ` null `; format: ` "double" ` |
| ` pbr ` | [` PbrParameters `](#input-json-schema-type-pbrparameters) \| ` null ` | No | The opaque PBR response (needs \`color\` or \`appearance\`, and opacity 1). |  |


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


#### Input JSON Schema type ReplaceLook

` string ` \| [` FavoriteLook `](#input-json-schema-type-favoritelook)

A library appearance or starter recipe by name, or a look object with the assignment's look keys.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `
- ` anyOf 2 ` — [` FavoriteLook `](#input-json-schema-type-favoritelook)

#### Input JSON Schema type ReplaceScope

` object `

The saved overrides to search: \{bodies: \[names\]\} and/or \{components: \[names or ids\]\}, at most 10000 targets in all.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | No |  | maxItems: ` 10000 ` |
| ` components ` | ` array ` of (` string ` \| ` integer `) | No |  | maxItems: ` 10000 ` |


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
    "FavoriteLook": {
      "additionalProperties": false,
      "description": "The look `appearance.favorite` asks about: the same six keys `appearance.assign` and\n`appearance.paint` take, read by the same parser (`cmd::appearance_look`), so a call either\nnames a library appearance or a starter recipe, or describes a look by `color`.",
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
    },
    "ReplaceLook": {
      "anyOf": [
        {
          "maxLength": 4096,
          "minLength": 1,
          "type": "string"
        },
        {
          "$ref": "#/$defs/FavoriteLook"
        }
      ],
      "description": "A library appearance or starter recipe by name, or a look object with the assignment's look keys."
    },
    "ReplaceScope": {
      "additionalProperties": false,
      "description": "The saved overrides to search: {bodies: [names]} and/or {components: [names or ids]}, at most 10000 targets in all.",
      "minProperties": 1,
      "properties": {
        "bodies": {
          "items": {
            "maxLength": 4096,
            "minLength": 1,
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        },
        "components": {
          "items": {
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
          },
          "maxItems": 10000,
          "type": "array"
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`appearance.replace` rewrites the saved overrides that match `from` exactly — label, colour,\nopacity and PBR alike — with `to`, in `scope` or in the whole design. One undo step; a call\nthat matches nothing changes neither the design nor its history. Physical-material defaults are\noutside its scope.",
  "properties": {
    "from": {
      "$ref": "#/$defs/ReplaceLook",
      "description": "The look to replace: a library appearance or starter recipe by name, or a look object."
    },
    "scope": {
      "$ref": "#/$defs/ReplaceScope",
      "description": "Which saved overrides to search: `{bodies}` and/or `{components}`. Left out, every override\nin the design, including hidden and suppressed ones."
    },
    "to": {
      "$ref": "#/$defs/ReplaceLook",
      "description": "The look to write in its place, in the same two forms."
    }
  },
  "required": [
    "from",
    "to"
  ],
  "title": "AppearanceReplaceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What a replacement answers: how many saved overrides it rewrote. \`0\` means nothing matched — \`from\` and \`to\` the same look, or no override in scope — which leaves the design and its history unchanged.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes | The overrides that were rewritten: bodies, faces and components that matched \`from\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What a replacement answers: how many saved overrides it rewrote. `0` means nothing matched —\n`from` and `to` the same look, or no override in scope — which leaves the design and its\nhistory unchanged.",
  "properties": {
    "count": {
      "description": "The overrides that were rewritten: bodies, faces and components that matched `from`.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    "count"
  ],
  "title": "AppearanceReplaceResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
from: library name | saved look {name,color,opacity,pbr?} (copy appearance.list in_design); to: library name | assignment look {appearance? | color, name?, opacity?, pbr?} (appearance.assign rules; no clear). Matches the full look including name and PBR. scope?: {bodies?: [names], components?: [names or ids]} (a placed copy's name means the body or component it shows), at most 10000 targets; body scope includes face overrides, component scope selects only the component override. Omitted scope means all overrides, including hidden/suppressed ones; physical defaults are unchanged. Duplicate targets count once. Returns count of rewritten overrides; zero adds no history. One undo step, atomic; no dialogs. Designs above 100000 overrides refuse
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "appearance.replace",
  "label": "Replace Appearance",
  "panel": "",
  "params": "from: library name | saved look {name,color,opacity,pbr?} (copy appearance.list in_design); to: library name | assignment look {appearance? | color, name?, opacity?, pbr?} (appearance.assign rules; no clear). Matches the full look including name and PBR. scope?: {bodies?: [names], components?: [names or ids]} (a placed copy's name means the body or component it shows), at most 10000 targets; body scope includes face overrides, component scope selects only the component override. Omitted scope means all overrides, including hidden/suppressed ones; physical defaults are unchanged. Duplicate targets count once. Returns count of rewritten overrides; zero adds no history. One undo step, atomic; no dialogs. Designs above 100000 overrides refuse",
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
| 0.79.0 (current) | unchanged | input: modified |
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
| 0.48.1 | unchanged | input: introduced, output: introduced |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
