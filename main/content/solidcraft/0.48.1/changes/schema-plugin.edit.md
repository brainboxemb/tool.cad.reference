{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "plugin.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-plugin.edit.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/plugin.edit.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "entry": {
        "type": "string"
      },
      "params": {
        "default": {}
      },
      "plugin": {
        "type": "string"
      }
    },
    "required": [
      "plugin",
      "entry"
    ],
    "title": "EditParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "FormFieldError": {
        "oneOf": [
          {
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "kind": {
                "const": "invalid_value",
                "type": "string"
              },
              "reason": {
                "type": "string"
              }
            },
            "required": [
              "kind",
              "reason"
            ],
            "type": "object"
          },
          {
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "kind": {
                "const": "missing_pick",
                "type": "string"
              }
            },
            "required": [
              "kind"
            ],
            "type": "object"
          }
        ]
      },
      "FormRequest": {
        "properties": {
          "entry": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "params": true,
          "plugin": {
            "type": "string"
          }
        },
        "required": [
          "plugin",
          "entry",
          "params"
        ],
        "type": "object"
      },
      "FormValidation": {
        "properties": {
          "changed": {
            "type": "boolean"
          },
          "errors": {
            "additionalProperties": {
              "$ref": "#/$defs/FormFieldError"
            },
            "type": "object"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "revision": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "revision",
          "changed",
          "errors"
        ],
        "type": "object"
      },
      "PluginView": {
        "description": "A view command a plugin called, for the window to apply after the run lands.\nThe last one in call order is the only one kept.",
        "oneOf": [
          {
            "description": "`view.fit`: frame the model, keeping the view direction.",
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "kind": {
                "const": "fit",
                "type": "string"
              }
            },
            "required": [
              "kind"
            ],
            "type": "object"
          },
          {
            "description": "`view.home`: frame the model from the home direction.",
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "kind": {
                "const": "home",
                "type": "string"
              }
            },
            "required": [
              "kind"
            ],
            "type": "object"
          },
          {
            "description": "A command stored this camera on its session (`view.apply` and the others that do).\n`null` when the command cleared it.",
            "properties": {
              "camera": true,
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "kind": {
                "const": "camera",
                "type": "string"
              }
            },
            "required": [
              "kind",
              "camera"
            ],
            "type": "object"
          },
          {
            "description": "`view.navigate`: the window applies this reply the way the navigator does.\nThe command does not store a camera on the session.",
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "kind": {
                "const": "navigate",
                "type": "string"
              },
              "reply": true
            },
            "required": [
              "kind",
              "reply"
            ],
            "type": "object"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "form_validation": {
        "anyOf": [
          {
            "$ref": "#/$defs/FormValidation"
          },
          {
            "type": "null"
          }
        ]
      },
      "forms": {
        "items": {
          "$ref": "#/$defs/FormRequest"
        },
        "type": "array"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "result": true,
      "sketch_exits": {
        "description": "Sketches closed by accepted guest commands, for the caller's authoring-state cleanup.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "type": "array"
      },
      "view": {
        "anyOf": [
          {
            "$ref": "#/$defs/PluginView"
          },
          {
            "type": "null"
          }
        ],
        "description": "The last view command the plugin called. The window moves the camera from this after\nthe run is accepted. Omitted when the plugin called none."
      }
    },
    "required": [
      "result"
    ],
    "title": "RunResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
