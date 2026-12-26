{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "browser.swap_visibility — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-browser.swap_visibility.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/browser.swap_visibility.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`browser.swap_visibility`: the app's Origin preference, for a design that keeps no Origin\nchoice of its own.",
    "properties": {
      "origin_shown": {
        "default": null,
        "description": "Whether the design's Origin folder shows while the design keeps no choice of its own\n(the app's Origin preference); default true.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "BrowserSwapParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "HiddenByFolder": {
        "description": "A body a hidden Browser folder or group keeps out of the view.",
        "properties": {
          "body": {
            "description": "The body, by name.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "folder": {
            "description": "The hidden folder's or group's key, as `tree_folders` takes it (`c0/bodies`).",
            "type": "string"
          }
        },
        "required": [
          "body",
          "folder"
        ],
        "type": "object"
      },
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
      "OpacityState": {
        "description": "How opaque bodies and placements are drawn in the modelling view, where below 100%.",
        "properties": {
          "bodies": {
            "additionalProperties": {
              "format": "uint8",
              "maximum": 255,
              "minimum": 0,
              "type": "integer"
            },
            "description": "Bodies by name: percent, 0 to 99. Present when there are any.",
            "type": "object"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "placements": {
            "description": "Placements, each with everything in it. Present when there are any.",
            "items": {
              "$ref": "#/$defs/PlacementOpacityState"
            },
            "type": "array"
          }
        },
        "type": "object"
      },
      "PlacementOpacityState": {
        "description": "One placement drawn below 100% opacity.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "path": {
            "description": "Its occurrence path.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "percent": {
            "description": "Percent, 0 to 99.",
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "path",
          "percent"
        ],
        "type": "object"
      },
      "VisibilityState": {
        "description": "What the browser hides and shows, as the design saves it.",
        "properties": {
          "disabled_occurrences": {
            "description": "Placements turned off with Enable/Disable, by occurrence path. Present when there are any.",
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
          "hidden_joint_origins": {
            "description": "Joint origins whose triads are hidden, by name. Present when there are any.",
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
          "hidden_routes": {
            "description": "Cable routes whose centrelines are hidden, by id. Present when there are any.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "hidden_sketch_copies": {
            "additionalProperties": false,
            "description": "Occurrence paths where a copy of an otherwise shown sketch is hidden, by feature id.",
            "patternProperties": {
              "^\\d+$": {
                "items": {
                  "items": {
                    "format": "uint64",
                    "minimum": 0,
                    "type": "integer"
                  },
                  "type": "array"
                },
                "type": "array",
                "uniqueItems": true
              }
            },
            "type": "object"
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
          "hidden_weld_symbols": {
            "description": "Welds whose symbols are hidden, by graphic id. Present when there are any.",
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
          "opacity": {
            "$ref": "#/$defs/OpacityState",
            "description": "The bodies and placements drawn below 100% opacity (`browser.opacity`). Present when there\nare any."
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
        "description": "How many hide or show settings the call changed (bodies, placements, sketches,\nconstruction and origin items, joints, joint origins, canvases, browser folders and groups), each counted\nonce: a target already hidden or shown as asked is not counted. Not given by an isolate, nor by an\nunisolate that puts back what isolates hid.",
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
      "hidden_by_folder": {
        "description": "The bodies asked to show that stay out of the view because the Browser folder or group they\nare in is hidden. Show that folder (`tree_folders`) to see them.",
        "items": {
          "$ref": "#/$defs/HiddenByFolder"
        },
        "type": "array"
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
