{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "appearance.copy — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-appearance.copy.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/appearance.copy.md)

[Current command](../commands/appearance.copy.md)

## Input: introduced

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.42.0**

```json
null
```

**0.43.0**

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
              "minimum": 0,
              "type": "integer"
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

## Output: introduced

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.42.0**

```json
null
```

**0.43.0**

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

Native metadata comparison only; runtime compatibility is not verified.
