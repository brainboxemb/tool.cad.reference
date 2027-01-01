{
  "referenceBackend": "solidcraft",
  "referenceCategory": "appearance",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "appearance.library",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/appearance.library.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/appearance.library.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/appearance.library.json)

## Input JSON Schema

\`appearance.library\` takes no parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`appearance.library` takes no parameters.",
  "title": "AppearanceLibraryParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`appearance.library\` returns: every appearance \`appearance.assign\` takes by name.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearances ` | ` array ` of ([` LibraryAppearance `](#output-json-schema-type-libraryappearance)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` appearances `

- ` Array item ` — [` LibraryAppearance `](#output-json-schema-type-libraryappearance)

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


#### Output JSON Schema type LibraryAppearance

[` PlainAppearance `](#output-json-schema-type-plainappearance) \| [` StarterAppearance `](#output-json-schema-type-starterappearance)

One library entry: a plain appearance or finish, or a starter recipe.

- ` anyOf 1 ` — [` PlainAppearance `](#output-json-schema-type-plainappearance)
- ` anyOf 2 ` — [` StarterAppearance `](#output-json-schema-type-starterappearance)

#### Output JSON Schema type PbrReply

` object `

A look's PBR response, as the appearance commands report it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dielectric_ior ` | ` number ` | Yes |  | format: ` "double" ` |
| ` metallic ` | ` number ` | Yes |  | format: ` "double" ` |
| ` roughness ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PlainAppearance

` object `

A legacy scalar appearance, or an opaque PBR finish (which has \`pbr\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` category ` | ` string ` | Yes | The part of the name before \` - \`, such as \`Aluminum\`. |  |
| ` color ` | ` string ` | Yes | \`"#rrggbb"\`. |  |
| ` name ` | ` string ` | Yes | The library appearance's or recipe's name, or the look's label (\`Custom\` for a plain colour). |  |
| ` opacity ` | ` number ` | Yes | 0 (clear) to 1 (opaque). | format: ` "double" ` |
| ` emissive ` | [` EmissiveReply `](#output-json-schema-type-emissivereply) \| ` null ` | No | Its glow, when it has one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` pbr ` | [` PbrReply `](#output-json-schema-type-pbrreply) \| ` null ` | No | Its opaque PBR response, when it has one. |  |


#### Output JSON Schema type StarterAppearance

` object `

A starter recipe: its look, where it comes from and what showing it needs.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` available ` | ` boolean ` | Yes | False for a recipe this build can't show (the glass ones need refraction). |  |
| ` category ` | ` not specified ` | Yes | wood, metal, plastic, glass, solar or regolith. |  |
| ` color ` | ` string ` | Yes | Its preview colour, \`"#rrggbb"\`. |  |
| ` future_texture_recipe ` | ` not specified ` | Yes | The texture it is meant to get later (\{id, repeat\_mm, grain\_axis\}), or \`null\`. |  |
| ` id ` | ` string ` | Yes | Its stable id, \`starter.\*\`, which \`appearance.assign\` takes as \`appearance\`. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` opacity ` | ` number ` | Yes |  | format: ` "double" ` |
| ` pbr ` | [` PbrReply `](#output-json-schema-type-pbrreply) \| ` null ` | Yes | Its opaque PBR response; \`null\` for a recipe that has none (glass). |  |
| ` preview_note ` | ` string ` | Yes |  |  |
| ` provenance ` | ` not specified ` | Yes | Who made it and under which licence: \{author, license, source, kind\}. |  |
| ` recipe ` | ` not specified ` | Yes | Its optical recipe: \{kind: opaque, color, metallic, roughness, dielectric\_ior\} or \{kind: glass, dielectric\_ior, transmission\_linear\_rgb, reference\_path\_mm, boundary\}. |  |
| ` requirements ` | ` not specified ` | Yes | What showing it needs: opaque\_pbr, refraction, certified\_thin\_or\_closed. |  |
| ` revision ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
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
    "LibraryAppearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlainAppearance"
        },
        {
          "$ref": "#/$defs/StarterAppearance"
        }
      ],
      "description": "One library entry: a plain appearance or finish, or a starter recipe."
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
    },
    "PlainAppearance": {
      "description": "A legacy scalar appearance, or an opaque PBR finish (which has `pbr`).",
      "properties": {
        "category": {
          "description": "The part of the name before ` - `, such as `Aluminum`.",
          "type": "string"
        },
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
        "opacity",
        "category"
      ],
      "type": "object"
    },
    "StarterAppearance": {
      "description": "A starter recipe: its look, where it comes from and what showing it needs.",
      "properties": {
        "available": {
          "description": "False for a recipe this build can't show (the glass ones need refraction).",
          "type": "boolean"
        },
        "category": {
          "description": "wood, metal, plastic, glass, solar or regolith."
        },
        "color": {
          "description": "Its preview colour, `\"#rrggbb\"`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "future_texture_recipe": {
          "description": "The texture it is meant to get later ({id, repeat_mm, grain_axis}), or `null`."
        },
        "id": {
          "description": "Its stable id, `starter.*`, which `appearance.assign` takes as `appearance`.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "opacity": {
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
          "description": "Its opaque PBR response; `null` for a recipe that has none (glass)."
        },
        "preview_note": {
          "type": "string"
        },
        "provenance": {
          "description": "Who made it and under which licence: {author, license, source, kind}."
        },
        "recipe": {
          "description": "Its optical recipe: {kind: opaque, color, metallic, roughness, dielectric_ior} or\n{kind: glass, dielectric_ior, transmission_linear_rgb, reference_path_mm, boundary}."
        },
        "requirements": {
          "description": "What showing it needs: opaque_pbr, refraction, certified_thin_or_closed."
        },
        "revision": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "id",
        "name",
        "category",
        "revision",
        "color",
        "opacity",
        "pbr",
        "available",
        "requirements",
        "provenance",
        "recipe",
        "preview_note",
        "future_texture_recipe"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `appearance.library` returns: every appearance `appearance.assign` takes by name.",
  "properties": {
    "appearances": {
      "items": {
        "$ref": "#/$defs/LibraryAppearance"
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
    "appearances"
  ],
  "title": "AppearanceLibraryResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ 20 legacy scalar appearances, six opaque PBR finishes and 40 starter recipes with IDs, categories, provenance, requirements and availability; six starter glass recipes are unavailable
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "library",
  "id": "appearance.library",
  "label": "Appearance Library",
  "panel": "",
  "params": "→ 20 legacy scalar appearances, six opaque PBR finishes and 40 starter recipes with IDs, categories, provenance, requirements and availability; six starter glass recipes are unavailable",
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
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
