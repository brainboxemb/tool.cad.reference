{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "tab.view.move_to_window — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-tab.view.move_to_window.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/tab.view.move_to_window.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "TabNewWindowLevel": {
        "description": "The supported level of a new pop-out.",
        "enum": [
          "views_only"
        ],
        "type": "string"
      },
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
      "TabViewPlacement": {
        "description": "The destination of a view within the window showing the design.",
        "oneOf": [
          {
            "additionalProperties": false,
            "description": "An empty cell, numbered from zero in reading order.",
            "properties": {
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
      },
      "TabWindowDisplay": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          }
        ],
        "description": "A display by name or zero-based index."
      },
      "TabWindowTarget": {
        "anyOf": [
          {
            "enum": [
              "new"
            ],
            "type": "string"
          },
          {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          }
        ],
        "description": "The destination can be a new pop-out or the id of an open window."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Move a view to another window of its design.",
    "properties": {
      "display": {
        "anyOf": [
          {
            "$ref": "#/$defs/TabWindowDisplay"
          },
          {
            "type": "null"
          }
        ]
      },
      "h": {
        "description": "Height in logical points.",
        "format": "float",
        "type": [
          "number",
          "null"
        ]
      },
      "index": {
        "description": "Zero-based insertion position in an existing strip, after removing the view if it was there.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "level": {
        "anyOf": [
          {
            "$ref": "#/$defs/TabNewWindowLevel"
          },
          {
            "type": "null"
          }
        ],
        "description": "The chrome level of a new window. Defaults to Views only."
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
        "description": "A tile placement in an existing destination window."
      },
      "view": {
        "description": "The open view's id, as reported by `tab.view.list`.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "w": {
        "description": "Width in logical points.",
        "format": "float",
        "type": [
          "number",
          "null"
        ]
      },
      "window": {
        "$ref": "#/$defs/TabWindowTarget",
        "default": "new",
        "description": "Open a new window by default, or move to an existing window (main is 0)."
      },
      "x": {
        "description": "Horizontal position in logical points relative to the selected display.",
        "format": "float",
        "type": [
          "number",
          "null"
        ]
      },
      "y": {
        "description": "Vertical position in logical points relative to the selected display.",
        "format": "float",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "view"
    ],
    "title": "TabViewMoveToWindowParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "TabNewWindowLevel": {
        "description": "The supported level of a new pop-out.",
        "enum": [
          "views_only"
        ],
        "type": "string"
      },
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
      "TabViewMoveToWindowParams": {
        "additionalProperties": false,
        "description": "Move a view to another window of its design.",
        "properties": {
          "display": {
            "anyOf": [
              {
                "$ref": "#/$defs/TabWindowDisplay"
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
          "h": {
            "description": "Height in logical points.",
            "format": "float",
            "type": [
              "number",
              "null"
            ]
          },
          "index": {
            "description": "Zero-based insertion position in an existing strip, after removing the view if it was there.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "level": {
            "anyOf": [
              {
                "$ref": "#/$defs/TabNewWindowLevel"
              },
              {
                "type": "null"
              }
            ],
            "description": "The chrome level of a new window. Defaults to Views only."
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
            "description": "A tile placement in an existing destination window."
          },
          "view": {
            "description": "The open view's id, as reported by `tab.view.list`.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "w": {
            "description": "Width in logical points.",
            "format": "float",
            "type": [
              "number",
              "null"
            ]
          },
          "window": {
            "$ref": "#/$defs/TabWindowTarget",
            "default": "new",
            "description": "Open a new window by default, or move to an existing window (main is 0)."
          },
          "x": {
            "description": "Horizontal position in logical points relative to the selected display.",
            "format": "float",
            "type": [
              "number",
              "null"
            ]
          },
          "y": {
            "description": "Vertical position in logical points relative to the selected display.",
            "format": "float",
            "type": [
              "number",
              "null"
            ]
          }
        },
        "required": [
          "view",
          "window"
        ],
        "type": "object"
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
      },
      "TabWindowDisplay": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          }
        ],
        "description": "A display by name or zero-based index."
      },
      "TabWindowGeometry": {
        "description": "The geometry of a native window in logical points.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "fullscreen": {
            "type": "boolean"
          },
          "h": {
            "format": "float",
            "type": "number"
          },
          "maximised": {
            "type": "boolean"
          },
          "w": {
            "format": "float",
            "type": "number"
          },
          "x": {
            "format": "float",
            "type": "number"
          },
          "y": {
            "format": "float",
            "type": "number"
          }
        },
        "required": [
          "x",
          "y",
          "w",
          "h",
          "maximised",
          "fullscreen"
        ],
        "type": "object"
      },
      "TabWindowMoveResult": {
        "description": "The result of moving a view in a host with design tabs.",
        "properties": {
          "closed_source": {
            "type": "boolean"
          },
          "created": {
            "type": "boolean"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "from": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "placement": {
            "anyOf": [
              {
                "$ref": "#/$defs/TabWindowGeometry"
              },
              {
                "type": "null"
              }
            ]
          },
          "view": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "window": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "view",
          "window",
          "created",
          "from",
          "closed_source",
          "placement"
        ],
        "type": "object"
      },
      "TabWindowTarget": {
        "anyOf": [
          {
            "enum": [
              "new"
            ],
            "type": "string"
          },
          {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          }
        ],
        "description": "The destination can be a new pop-out or the id of an open window."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "anyOf": [
      {
        "$ref": "#/$defs/TabWindowMoveResult"
      },
      {
        "$ref": "#/$defs/TabViewMoveToWindowParams"
      }
    ],
    "description": "The checked request from the engine or the completed move from its host.",
    "title": "TabWindowMoveReply"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
