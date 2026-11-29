{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "layout.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-layout.delete.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/layout.delete.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Delete a layout the user saved. Built-in layouts can't be deleted.",
    "properties": {
      "expected_revision": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "name"
    ],
    "title": "Delete",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Availability": {
        "oneOf": [
          {
            "additionalProperties": false,
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "state": {
                "const": "available",
                "type": "string"
              }
            },
            "required": [
              "state"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "reason": {
                "type": "string"
              },
              "state": {
                "const": "unavailable",
                "type": "string"
              }
            },
            "required": [
              "state",
              "reason"
            ],
            "type": "object"
          }
        ]
      },
      "Column": {
        "additionalProperties": false,
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "type": "string"
          },
          "width": {
            "format": "float",
            "type": "number"
          },
          "zone": {
            "$ref": "#/$defs/Zone"
          }
        },
        "required": [
          "id",
          "zone",
          "width"
        ],
        "type": "object"
      },
      "DockReturn": {
        "additionalProperties": false,
        "description": "Native return destinations never recursively contain another native host.",
        "properties": {
          "collapsed": {
            "type": "boolean"
          },
          "column": {
            "default": null,
            "type": [
              "string",
              "null"
            ]
          },
          "column_index": {
            "default": 0,
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "column_width": {
            "default": null,
            "format": "float",
            "type": [
              "number",
              "null"
            ]
          },
          "extent_priority": {
            "format": "uint16",
            "maximum": 65535,
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "join": {
            "anyOf": [
              {
                "$ref": "#/$defs/ReturnTab"
              },
              {
                "type": "null"
              }
            ],
            "default": null,
            "description": "Restore a former tab group when it still occupies the recorded dock.\nMissing/reparented groups use the nonrecursive dock fallback above."
          },
          "preferred_extent": {
            "format": "float",
            "type": [
              "number",
              "null"
            ]
          },
          "section": {
            "default": null,
            "type": [
              "string",
              "null"
            ]
          },
          "size": {
            "$ref": "#/$defs/Size"
          },
          "weight": {
            "default": 1.0,
            "format": "float",
            "type": "number"
          },
          "zone": {
            "$ref": "#/$defs/Zone"
          }
        },
        "required": [
          "zone",
          "index",
          "size",
          "collapsed",
          "section",
          "column",
          "column_index",
          "column_width",
          "weight",
          "join"
        ],
        "type": "object"
      },
      "HostCapabilities": {
        "additionalProperties": false,
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "max_native_hosts": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "native_windows": {
            "type": "boolean"
          },
          "persistence": {
            "type": "boolean"
          }
        },
        "required": [
          "native_windows",
          "persistence",
          "max_native_hosts"
        ],
        "type": "object"
      },
      "HostEffect": {
        "oneOf": [
          {
            "additionalProperties": false,
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "instance": {
                "type": "string"
              },
              "type": {
                "const": "focus",
                "type": "string"
              }
            },
            "required": [
              "type",
              "instance"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "instance": {
                "type": "string"
              },
              "type": {
                "const": "peek",
                "type": "string"
              }
            },
            "required": [
              "type",
              "instance"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "type": {
                "const": "dismiss_peek",
                "type": "string"
              }
            },
            "required": [
              "type"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "host": {
                "type": "string"
              },
              "section": {
                "type": "string"
              },
              "type": {
                "const": "create_native",
                "type": "string"
              }
            },
            "required": [
              "type",
              "host",
              "section"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "host": {
                "type": "string"
              },
              "section": {
                "type": "string"
              },
              "type": {
                "const": "rebind_native",
                "type": "string"
              }
            },
            "required": [
              "type",
              "host",
              "section"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "host": {
                "type": "string"
              },
              "type": {
                "const": "release_native",
                "type": "string"
              }
            },
            "required": [
              "type",
              "host"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "action": {
                "type": "string"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "instance": {
                "type": "string"
              },
              "type": {
                "const": "header_action",
                "type": "string"
              }
            },
            "required": [
              "type",
              "instance",
              "action"
            ],
            "type": "object"
          }
        ]
      },
      "InteractionState": {
        "additionalProperties": false,
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "focused": {
            "type": [
              "string",
              "null"
            ]
          },
          "peek": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "focused",
          "peek"
        ],
        "type": "object"
      },
      "Layout": {
        "additionalProperties": false,
        "properties": {
          "columns": {
            "default": [],
            "description": "Outer-to-inner within each side, including retained dormant identities.",
            "items": {
              "$ref": "#/$defs/Column"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "instances": {
            "items": {
              "$ref": "#/$defs/PanelInstance"
            },
            "type": "array"
          },
          "sections": {
            "description": "Stable order, outermost first within each logical dock edge.",
            "items": {
              "$ref": "#/$defs/Section"
            },
            "type": "array"
          },
          "version": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "workspace": {
            "type": "string"
          }
        },
        "required": [
          "version",
          "workspace",
          "instances",
          "sections",
          "columns"
        ],
        "type": "object"
      },
      "LayoutReply": {
        "additionalProperties": false,
        "properties": {
          "api_version": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "availability": {
            "additionalProperties": {
              "$ref": "#/$defs/Availability"
            },
            "type": "object"
          },
          "capabilities": {
            "$ref": "#/$defs/HostCapabilities"
          },
          "effects": {
            "items": {
              "$ref": "#/$defs/HostEffect"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "interaction": {
            "$ref": "#/$defs/InteractionState"
          },
          "layout": {
            "$ref": "#/$defs/Layout"
          },
          "revision": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "api_version",
          "revision",
          "layout",
          "interaction",
          "effects",
          "capabilities",
          "availability"
        ],
        "type": "object"
      },
      "PanelInstance": {
        "additionalProperties": false,
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "type": "string"
          },
          "kind": {
            "type": "string"
          },
          "memory": {
            "$ref": "#/$defs/PlacementMemory"
          },
          "requested_open": {
            "type": "boolean"
          }
        },
        "required": [
          "id",
          "kind",
          "requested_open",
          "memory"
        ],
        "type": "object"
      },
      "PlacementMemory": {
        "additionalProperties": false,
        "properties": {
          "collapsed": {
            "type": "boolean"
          },
          "column": {
            "default": null,
            "type": [
              "string",
              "null"
            ]
          },
          "column_index": {
            "default": 0,
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "column_width": {
            "default": null,
            "format": "float",
            "type": [
              "number",
              "null"
            ]
          },
          "extent_priority": {
            "format": "uint16",
            "maximum": 65535,
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "location": {
            "$ref": "#/$defs/SectionLocation"
          },
          "preferred_extent": {
            "format": "float",
            "type": [
              "number",
              "null"
            ]
          },
          "section": {
            "type": "string"
          },
          "section_index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "size": {
            "$ref": "#/$defs/Size"
          },
          "tab_index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "weight": {
            "default": 1.0,
            "format": "float",
            "type": "number"
          }
        },
        "required": [
          "section",
          "location",
          "section_index",
          "tab_index",
          "size",
          "collapsed",
          "column",
          "column_index",
          "column_width",
          "weight"
        ],
        "type": "object"
      },
      "Point": {
        "additionalProperties": false,
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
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
          "y"
        ],
        "type": "object"
      },
      "ReturnTab": {
        "additionalProperties": false,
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
          "section": {
            "type": "string"
          }
        },
        "required": [
          "section",
          "index"
        ],
        "type": "object"
      },
      "Section": {
        "additionalProperties": false,
        "properties": {
          "active": {
            "type": "string"
          },
          "collapsed": {
            "type": "boolean"
          },
          "column": {
            "default": null,
            "type": [
              "string",
              "null"
            ]
          },
          "extent_priority": {
            "format": "uint16",
            "maximum": 65535,
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "type": "string"
          },
          "location": {
            "$ref": "#/$defs/SectionLocation"
          },
          "preferred_extent": {
            "description": "Explicit dock stack-axis request, independent of surplus proportions.",
            "format": "float",
            "type": [
              "number",
              "null"
            ]
          },
          "size": {
            "$ref": "#/$defs/Size",
            "description": "Desired outer dimensions; overflow resolution never modifies these."
          },
          "tabs": {
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "weight": {
            "default": 1.0,
            "description": "Saved expansion proportion. Collapse and transient allocation retain it.",
            "format": "float",
            "type": "number"
          }
        },
        "required": [
          "id",
          "location",
          "tabs",
          "active",
          "size",
          "collapsed",
          "column",
          "weight"
        ],
        "type": "object"
      },
      "SectionLocation": {
        "oneOf": [
          {
            "additionalProperties": false,
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "type": {
                "const": "dock",
                "type": "string"
              },
              "zone": {
                "$ref": "#/$defs/Zone"
              }
            },
            "required": [
              "type",
              "zone"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "origin": {
                "$ref": "#/$defs/Point"
              },
              "type": {
                "const": "floating",
                "type": "string"
              }
            },
            "required": [
              "type",
              "origin"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "host": {
                "type": "string"
              },
              "origin": {
                "$ref": "#/$defs/Point"
              },
              "return_to": {
                "$ref": "#/$defs/DockReturn"
              },
              "type": {
                "const": "window",
                "type": "string"
              }
            },
            "required": [
              "type",
              "host",
              "origin",
              "return_to"
            ],
            "type": "object"
          }
        ]
      },
      "Size": {
        "additionalProperties": false,
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "height": {
            "format": "float",
            "type": "number"
          },
          "width": {
            "format": "float",
            "type": "number"
          }
        },
        "required": [
          "width",
          "height"
        ],
        "type": "object"
      },
      "Zone": {
        "description": "Leading/trailing logical sides, mirrored by a host for RTL. There is no Top zone.",
        "enum": [
          "left",
          "right",
          "bottom",
          "floating",
          "window"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`name` is the deleted layout's name as it was saved. The panels are not moved.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "state": {
        "$ref": "#/$defs/LayoutReply"
      }
    },
    "required": [
      "name",
      "state"
    ],
    "title": "DeleteReply",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
