{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "tab.window.set_options — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-tab.window.set_options.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/tab.window.set_options.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "CardHeaders": {
        "enum": [
          "always",
          "hover",
          "hidden"
        ],
        "type": "string"
      },
      "InterfaceSize": {
        "description": "Logical interface size as a percentage of the workspace scale.",
        "enum": [
          90,
          100,
          125,
          150,
          200
        ],
        "format": "uint16",
        "maximum": 65535,
        "minimum": 0,
        "type": "integer"
      },
      "TopBar": {
        "enum": [
          "always",
          "edge"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Update one or more of a pop-out's options.",
    "properties": {
      "card_headers": {
        "anyOf": [
          {
            "$ref": "#/$defs/CardHeaders"
          },
          {
            "type": "null"
          }
        ]
      },
      "interface_size": {
        "anyOf": [
          {
            "$ref": "#/$defs/InterfaceSize"
          },
          {
            "type": "null"
          }
        ]
      },
      "keep_on_top": {
        "type": [
          "boolean",
          "null"
        ]
      },
      "panels": {
        "type": [
          "boolean",
          "null"
        ]
      },
      "ribbon": {
        "type": [
          "boolean",
          "null"
        ]
      },
      "ribbon_auto_hide": {
        "type": [
          "boolean",
          "null"
        ]
      },
      "top_bar": {
        "anyOf": [
          {
            "$ref": "#/$defs/TopBar"
          },
          {
            "type": "null"
          }
        ]
      },
      "window": {
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "title": "TabWindowSetOptionsParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "CardHeaders": {
        "enum": [
          "always",
          "hover",
          "hidden"
        ],
        "type": "string"
      },
      "InterfaceSize": {
        "description": "Logical interface size as a percentage of the workspace scale.",
        "enum": [
          90,
          100,
          125,
          150,
          200
        ],
        "format": "uint16",
        "maximum": 65535,
        "minimum": 0,
        "type": "integer"
      },
      "TabWindowSetOptionsParams": {
        "additionalProperties": false,
        "description": "Update one or more of a pop-out's options.",
        "properties": {
          "card_headers": {
            "anyOf": [
              {
                "$ref": "#/$defs/CardHeaders"
              },
              {
                "type": "null"
              }
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "interface_size": {
            "anyOf": [
              {
                "$ref": "#/$defs/InterfaceSize"
              },
              {
                "type": "null"
              }
            ]
          },
          "keep_on_top": {
            "type": [
              "boolean",
              "null"
            ]
          },
          "panels": {
            "type": [
              "boolean",
              "null"
            ]
          },
          "ribbon": {
            "type": [
              "boolean",
              "null"
            ]
          },
          "ribbon_auto_hide": {
            "type": [
              "boolean",
              "null"
            ]
          },
          "top_bar": {
            "anyOf": [
              {
                "$ref": "#/$defs/TopBar"
              },
              {
                "type": "null"
              }
            ]
          },
          "window": {
            "format": "uint32",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          }
        },
        "type": "object"
      },
      "TopBar": {
        "enum": [
          "always",
          "edge"
        ],
        "type": "string"
      },
      "WindowOptions": {
        "description": "A missing value in an older remembered arrangement gets the classic pop-out behaviour.",
        "properties": {
          "card_headers": {
            "$ref": "#/$defs/CardHeaders",
            "default": "always"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "interface_size": {
            "$ref": "#/$defs/InterfaceSize",
            "default": 100
          },
          "keep_on_top": {
            "default": false,
            "type": "boolean"
          },
          "panels": {
            "default": false,
            "type": "boolean"
          },
          "ribbon": {
            "default": false,
            "type": "boolean"
          },
          "ribbon_auto_hide": {
            "default": true,
            "type": "boolean"
          },
          "top_bar": {
            "$ref": "#/$defs/TopBar",
            "default": "always"
          }
        },
        "required": [
          "card_headers",
          "keep_on_top",
          "interface_size",
          "panels",
          "ribbon",
          "ribbon_auto_hide",
          "top_bar"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "anyOf": [
      {
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "options": {
            "$ref": "#/$defs/WindowOptions"
          },
          "window": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "window",
          "options"
        ],
        "type": "object"
      },
      {
        "$ref": "#/$defs/TabWindowSetOptionsParams"
      }
    ],
    "description": "The checked request from the engine or the current state from its host.",
    "title": "TabWindowOptionsReply"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
