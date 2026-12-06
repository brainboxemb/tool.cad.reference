{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "component.set_color — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-component.set_color.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/component.set_color.md)

## Native metadata

```json
{
  "input": {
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
      "ComponentRef": {
        "description": "A component's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Give a component a colour of its own, or put it back to the automatic one\n(`component.set_color`). The colour is shared by every instance of the component and is\nseparate from its appearances. Unlike `component.cycle_color` this leaves the Component Colors\nswitch as the user set it: the Browser marks a component that has a colour of its own whether\nor not the 3D view tints its bodies (#16677).",
    "properties": {
      "color": {
        "anyOf": [
          {
            "$ref": "#/$defs/Color"
          },
          {
            "type": "null"
          }
        ],
        "description": "The colour of its own, `\"#rrggbb\"` or `[r, g, b]` (0–255). `null`, or left out, puts the\ncomponent back to the automatic colour of its place in the palette."
      },
      "component": {
        "$ref": "#/$defs/ComponentRef",
        "description": "The component, by id or name."
      }
    },
    "required": [
      "component"
    ],
    "title": "SetColorParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `component.set_color` returns: the component it changed, the identification colour it\nshows now, and whether that colour is its own.",
    "properties": {
      "color": {
        "description": "Its identification colour now, as red, green and blue.",
        "items": {
          "format": "uint8",
          "maximum": 255,
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "component": {
        "description": "The component, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "own": {
        "description": "Whether the colour is the component's own. False: the automatic colour of its place in\nthe palette.",
        "type": "boolean"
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
      "component",
      "color",
      "own"
    ],
    "title": "SetColorResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
