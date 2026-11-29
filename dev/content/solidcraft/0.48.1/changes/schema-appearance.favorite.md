{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "appearance.favorite — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-appearance.favorite.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/appearance.favorite.md)

[Current command](../commands/appearance.favorite.md)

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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`appearance.favorite` takes the look to mark and the preference: `look` is read as\n`appearance.assign` reads one, `favorite` says whether to mark it. It writes nothing to the\ndesign (its `doc_only`), so the reply is what the call described.",
  "properties": {
    "favorite": {
      "description": "`true` to mark it as a favourite, `false` to clear the mark.",
      "type": "boolean"
    },
    "look": {
      "$ref": "#/$defs/FavoriteLook",
      "description": "The look to mark or unmark."
    }
  },
  "required": [
    "look",
    "favorite"
  ],
  "title": "AppearanceFavoriteParams",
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
  "$defs": {
    "LookReply": {
      "description": "A look, as the appearance commands report it.",
      "properties": {
        "color": {
          "description": "`\"#rrggbb\"`.",
          "type": "string"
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
  "description": "What a favourite request answers: the look the call described, resolved as `appearance.assign`\nresolves one, and the preference back. Nothing was written to the design.",
  "properties": {
    "favorite": {
      "description": "The preference the call asked for.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "look": {
      "$ref": "#/$defs/LookReply",
      "description": "The look that was resolved, in the shape `appearance.copy` reports it."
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
    "look",
    "favorite"
  ],
  "title": "AppearanceFavoriteResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
