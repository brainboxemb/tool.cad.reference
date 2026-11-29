{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "appearance.chain — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-appearance.chain.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/appearance.chain.md)

[Current command](../commands/appearance.chain.md)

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

Native metadata comparison only; runtime compatibility is not verified.
