{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "surface.loft.handles — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-surface.loft.handles.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.loft.handles.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`solid.loft.handles` and `surface.loft.handles`: what the app draws to edit a loft's shape,\nfor an existing loft of the query's kind or for the loft its command would make.",
    "properties": {
      "at": {
        "additionalProperties": false,
        "default": null,
        "description": "A point of one section: the reply then proposes a new connector through it, where the\nloft's skin pairs that point.",
        "properties": {
          "curve": {
            "maxLength": 256,
            "minLength": 1,
            "type": "string"
          },
          "fraction": {
            "maximum": 1,
            "minimum": 0,
            "type": "number"
          },
          "section": {
            "maximum": 49,
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "section",
          "curve",
          "fraction"
        ],
        "type": [
          "object",
          "null"
        ]
      },
      "feature": {
        "default": null,
        "description": "An existing loft of the query's kind, by name (instead of `params`).",
        "type": [
          "string",
          "null"
        ]
      },
      "params": {
        "default": null,
        "description": "The loft command's own parameters, as its window's preview has them (instead of\n`feature`).",
        "type": [
          "object",
          "null"
        ]
      }
    },
    "title": "LoftHandlesParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "LoftHandleConnector": {
        "description": "A connector the loft shows.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "places": {
            "description": "Each point's place along its section's outline, in the outline's `lengths`.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "type": "array"
          },
          "points": {
            "description": "Its point on every section, in order.",
            "items": {
              "$ref": "#/$defs/LoftHandlePoint"
            },
            "type": "array"
          },
          "stored": {
            "description": "Its place in the loft's `connectors`; `null` for a pair of vertices the loft pairs by\nitself.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          }
        },
        "required": [
          "stored",
          "points",
          "places"
        ],
        "type": "object"
      },
      "LoftHandleEnd": {
        "description": "The arrows at the first or the last section.",
        "properties": {
          "angle": {
            "description": "The end's angle as stored, degrees (0 when none).",
            "format": "double",
            "type": "number"
          },
          "angle_refused": {
            "description": "Why this end takes no angle; `null` where it takes one.",
            "type": [
              "string",
              "null"
            ]
          },
          "direction": {
            "description": "The unit direction the strength arrow stands in at angle 0: `leaving`, else the section\nplane's normal turned towards the other end.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": [
              "array",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "foot": {
            "$ref": "#/$defs/LoftHandlePoint",
            "description": "On the section: the middle of its first curve as the loft takes it."
          },
          "leaving": {
            "description": "The unit direction the loft without end conditions leaves the section in, into the loft.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": [
              "array",
              "null"
            ]
          },
          "normal": {
            "description": "The section plane's unit normal towards the loft (`null` off a plane).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": [
              "array",
              "null"
            ]
          },
          "outward": {
            "description": "The section's unit outward normal in its plane (`null` off a plane).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": [
              "array",
              "null"
            ]
          },
          "side": {
            "description": "The unit direction square to `direction` that a positive angle turns the strength arrow\ntowards.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": [
              "array",
              "null"
            ]
          },
          "speed": {
            "description": "The length of its derivative across the sections.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "strength": {
            "description": "The end's strength as stored (1 when none).",
            "format": "double",
            "type": "number"
          },
          "strength_refused": {
            "description": "Why this end takes no strength; `null` where it takes one.",
            "type": [
              "string",
              "null"
            ]
          },
          "tangent": {
            "description": "The section's unit tangent.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": [
              "array",
              "null"
            ]
          }
        },
        "required": [
          "foot",
          "leaving",
          "speed",
          "tangent",
          "normal",
          "outward",
          "angle",
          "strength",
          "angle_refused",
          "strength_refused",
          "direction",
          "side"
        ],
        "type": "object"
      },
      "LoftHandleLabel": {
        "description": "A point as a point of one sketch curve.",
        "properties": {
          "curve": {
            "description": "The sketch curve's id.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "fraction": {
            "description": "The fraction of its own parameter in its drawn direction, 0 to 1.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "curve",
          "fraction"
        ],
        "type": "object"
      },
      "LoftHandlePoint": {
        "description": "A point of a loft section: where it is, the sketch curve it lies on (`null` where its segment\nlies on no one curve) and the fraction of that curve's parameter there; at a joint between two\ncurves, the point as the start of the curve that follows, and `before` as the end of the curve\nbefore it.",
        "properties": {
          "at": {
            "description": "The point, mm, where the viewport draws it (through the loft's component placement).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "before": {
            "anyOf": [
              {
                "$ref": "#/$defs/LoftHandleLabel"
              },
              {
                "type": "null"
              }
            ],
            "description": "At a joint between two curves, the same point on the curve before it in the section's\norder; left out elsewhere."
          },
          "curve": {
            "description": "The id of the sketch curve it lies on.",
            "type": [
              "string",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "fraction": {
            "description": "The fraction of that curve's own parameter in its drawn direction, 0 to 1 (0 with no\ncurve).",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "at",
          "curve",
          "fraction"
        ],
        "type": "object"
      },
      "LoftHandleSection": {
        "description": "A section's outline as a polyline.",
        "properties": {
          "closed": {
            "description": "Whether the outline closes (its last point is its first).",
            "type": "boolean"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "lengths": {
            "description": "The length along the outline at each of its points, mm, from 0 at the first: a dot's\nplace along the outline is in these units.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "type": "array"
          },
          "outline": {
            "description": "Its points, each placed on its curve.",
            "items": {
              "$ref": "#/$defs/LoftHandlePoint"
            },
            "type": "array"
          }
        },
        "required": [
          "outline",
          "lengths",
          "closed"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The reply of `solid.loft.handles` and `surface.loft.handles` ([`solidcraft_doc::LoftHandles`]):\npoints and directions where the viewport draws them, through the placement the loft's\ncomponent is shown at.",
    "properties": {
      "connectors": {
        "description": "Every connector the loft shows.",
        "items": {
          "$ref": "#/$defs/LoftHandleConnector"
        },
        "type": "array"
      },
      "ends": {
        "description": "The first section's arrows, then the last's.",
        "items": {
          "$ref": "#/$defs/LoftHandleEnd"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "problems": {
        "description": "Why connectors are missing, if any are.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "proposed": {
        "anyOf": [
          {
            "$ref": "#/$defs/LoftHandleConnector"
          },
          {
            "type": "null"
          }
        ],
        "description": "A new connector through the point `at` asked for: its point on every section where the\nloft's skin pairs that point."
      },
      "sections": {
        "description": "Each section's outline, in order.",
        "items": {
          "$ref": "#/$defs/LoftHandleSection"
        },
        "type": "array"
      }
    },
    "required": [
      "sections",
      "connectors",
      "ends",
      "proposed",
      "problems"
    ],
    "title": "LoftHandles",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
