{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "tab.view.collapse — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-tab.view.collapse.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/tab.view.collapse.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`tab.view.collapse`: fold the sub-tabs of the shown design into its tab, or show them again.",
    "properties": {
      "collapsed": {
        "default": null,
        "description": "True folds the views into the design's tab (its name and how many views it has), false\nshows them as sub-tabs again. Default: the other way round from now.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "TabViewCollapseParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "TabViewEdge": {
        "description": "Which side of the active view another view is shown on.",
        "enum": [
          "left",
          "right",
          "top",
          "bottom"
        ],
        "type": "string"
      },
      "TabViewInfo": {
        "description": "One view in a `tab.view.list` reply.",
        "properties": {
          "active": {
            "description": "Whether it is the view shown.",
            "type": "boolean"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "description": "Unique within the design while it is open.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "kind": {
            "$ref": "#/$defs/TabViewKind"
          },
          "name": {
            "type": "string"
          },
          "subject": {
            "description": "The sheet it shows, when it shows one.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "id",
          "kind",
          "name",
          "active"
        ],
        "type": "object"
      },
      "TabViewKind": {
        "description": "What a view shows of its design.",
        "enum": [
          "model",
          "sheet",
          "render",
          "animation"
        ],
        "type": "string"
      },
      "TabViewLayout": {
        "description": "How the window lays its Model views out side by side.",
        "oneOf": [
          {
            "enum": [
              "side_by_side",
              "stacked"
            ],
            "type": "string"
          },
          {
            "const": "single",
            "description": "One view at a time.",
            "type": "string"
          },
          {
            "const": "large_and_two",
            "description": "One large view and two small ones.",
            "type": "string"
          },
          {
            "const": "grid",
            "description": "Two by two.",
            "type": "string"
          }
        ]
      },
      "TabViewPlacement": {
        "description": "The destination of a view within the window showing the design.",
        "oneOf": [
          {
            "additionalProperties": false,
            "description": "An empty cell, numbered from zero in reading order.",
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "index": {
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              },
              "kind": {
                "const": "empty",
                "type": "string"
              }
            },
            "required": [
              "kind",
              "index"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "Replace the view in this cell or swap positions if both views are shown.",
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "kind": {
                "const": "replace",
                "type": "string"
              },
              "target": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "kind",
              "target"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "Split this cell and place the view on the given edge.",
            "properties": {
              "edge": {
                "$ref": "#/$defs/TabViewEdge"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "kind": {
                "const": "split",
                "type": "string"
              },
              "target": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "kind",
              "target",
              "edge"
            ],
            "type": "object"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What the `tab.view.*` commands return. The engine echoes the request it checked (the keys\nthe call gave); the window then fills in `id` (the view it opened, closed or now shows) and,\nfor `tab.view.list`, `views`. The design is not changed and nothing is added to undo.",
    "properties": {
      "collapsed": {
        "description": "Whether the shown design's views are folded into its tab: asked for (`tab.view.collapse`),\nthen (from the window) as they are after the call; `tab.view.list` says it too.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "edge": {
        "anyOf": [
          {
            "$ref": "#/$defs/TabViewEdge"
          },
          {
            "type": "null"
          }
        ],
        "description": "The side asked for (`tab.view.beside`)."
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "from": {
        "description": "The place asked to move from (`tab.view.move`).",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "id": {
        "description": "The view acted on: asked for, or (from the window) the one opened, reopened, closed or\nnow shown.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "index": {
        "description": "The place asked for (`tab.view.activate`).",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "kind": {
        "anyOf": [
          {
            "$ref": "#/$defs/TabViewKind"
          },
          {
            "type": "null"
          }
        ],
        "description": "The kind asked for."
      },
      "layout": {
        "anyOf": [
          {
            "$ref": "#/$defs/TabViewLayout"
          },
          {
            "type": "null"
          }
        ],
        "description": "The layout asked for (`tab.view.layout`)."
      },
      "name": {
        "description": "The name asked for, trimmed (`tab.view.rename`).",
        "type": [
          "string",
          "null"
        ]
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "placement": {
        "anyOf": [
          {
            "$ref": "#/$defs/TabViewPlacement"
          },
          {
            "type": "null"
          }
        ],
        "description": "An explicit cell and position asked for by `tab.view.beside`."
      },
      "reuse": {
        "description": "Whether reuse was asked for (after the default).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "shown": {
        "description": "How many views the window shows together after the call (from the window).",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "subject": {
        "description": "The subject asked for.",
        "type": [
          "string",
          "null"
        ]
      },
      "to": {
        "description": "The place asked to move to (`tab.view.move`).",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "views": {
        "description": "The views of the shown design in tab order (`tab.view.list`, from the window).",
        "items": {
          "$ref": "#/$defs/TabViewInfo"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "window": {
        "description": "The window asked for.",
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "title": "TabViewReply",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
