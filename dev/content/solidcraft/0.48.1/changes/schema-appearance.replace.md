{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "appearance.replace — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-appearance.replace.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/appearance.replace.md)

[Current command](../commands/appearance.replace.md)

## Input: introduced

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.45.0**

```json
null
```

**0.48.1**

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
    "FavoriteLook": {
      "additionalProperties": false,
      "description": "The look `appearance.favorite` asks about: the same five keys `appearance.assign` and\n`appearance.paint` take, read by the same parser (`cmd::appearance_look`), so a call either\nnames a library appearance or a starter recipe, or describes a look by `color`.",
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
      "description": "An opaque PBR response.",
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

## Output: introduced

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.45.0**

```json
null
```

**0.48.1**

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

Native metadata comparison only; runtime compatibility is not verified.
