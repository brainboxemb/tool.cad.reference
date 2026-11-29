{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "browser.isolate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-browser.isolate.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/browser.isolate.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`browser.isolate`: no parameters isolates the selection; `clear: true` ends the Isolate in\neffect instead, as the viewport's status pill does (#8120).",
    "properties": {
      "clear": {
        "default": null,
        "description": "End the Isolate in effect, as `browser.unisolate` does.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "BrowserIsolateParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Isolated": {
        "anyOf": [
          {
            "description": "The bodies kept, by name (`items`).",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          {
            "description": "The placements kept, by occurrence path (`paths`).",
            "items": {
              "items": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              },
              "type": "array"
            },
            "type": "array"
          }
        ],
        "description": "What an isolate kept."
      },
      "VisibilityState": {
        "description": "What the browser hides and shows, as the design saves it.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "hidden_bodies": {
            "description": "Bodies hidden, by name.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "hidden_folders": {
            "description": "Browser folders and groups hidden themselves, by tree key. Present when there are any.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "hidden_joints": {
            "description": "Joints whose glyphs are hidden, by id. Present when there are any.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "hidden_occurrences": {
            "description": "Placements hidden with all their descendants, by occurrence path.",
            "items": {
              "items": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              },
              "type": "array"
            },
            "type": "array"
          },
          "hidden_origin": {
            "description": "Origin items and construction geometry hidden, by name.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "hidden_profiles": {
            "description": "Sketches whose closed profiles are not shaded, by feature id. Present when there are any.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "hidden_sketches": {
            "description": "Sketches hidden, by feature id.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "locked_bodies": {
            "description": "Bodies locked in the browser, by name. Present when there are any.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "origin_hidden": {
            "description": "Whether the Origin folder is hidden. Present when set.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "shown_component_origins": {
            "description": "Component Origin folders explicitly shown, by occurrence path. Present when there are any.",
            "items": {
              "items": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              },
              "type": "array"
            },
            "type": "array"
          },
          "shown_dimensions": {
            "description": "Sketches whose dimensions are shown, by feature id. Present when there are any.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "shown_sketches": {
            "description": "Finished sketches shown although a feature uses them, by feature id.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          }
        },
        "required": [
          "hidden_bodies",
          "hidden_occurrences",
          "hidden_origin",
          "hidden_sketches",
          "shown_sketches"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `browser.visibility` returns.",
    "properties": {
      "changed": {
        "description": "How many targets were changed. Not given by an isolate.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "isolated": {
        "anyOf": [
          {
            "$ref": "#/$defs/Isolated"
          },
          {
            "type": "null"
          }
        ],
        "description": "What an isolate kept. Only given by an isolate."
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "visibility": {
        "$ref": "#/$defs/VisibilityState",
        "description": "What is hidden and shown now."
      },
      "visible": {
        "description": "What was asked for.",
        "type": "boolean"
      }
    },
    "required": [
      "visible",
      "visibility"
    ],
    "title": "BrowserVisibilityResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
