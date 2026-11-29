{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "inspect.hole_stacks — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-inspect.hole_stacks.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.hole_stacks.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "StringList": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 10000,
            "type": "array"
          }
        ],
        "description": "A name, or a list of names."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`inspect.hole_stacks`: find the holes that line up through two or more touching bodies.",
    "properties": {
      "axis_tolerance": {
        "default": null,
        "description": "The largest offset between the axes of one line of holes, in mm from 0 to 10\n(default 0.1).",
        "exclusiveMaximum": 1000000000.0,
        "maximum": 10.0,
        "minimum": 0,
        "type": [
          "number",
          "null"
        ]
      },
      "bodies": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "The bodies to look at (default: every body but already placed standard parts)."
      },
      "diameters": {
        "default": null,
        "description": "Diameter ranges in mm, `[[min, max], …]` with min ≤ max: only holes and slot widths\ninside a range count (default: every size).",
        "items": {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "maxItems": 64,
        "type": [
          "array",
          "null"
        ]
      },
      "slots": {
        "default": null,
        "description": "Whether obround slots count (default true).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "touching": {
        "default": null,
        "description": "The largest gap between the layers of one stack, in mm from 0 to 10 (default 0.05).",
        "exclusiveMaximum": 1000000000.0,
        "maximum": 10.0,
        "minimum": 0,
        "type": [
          "number",
          "null"
        ]
      }
    },
    "title": "HoleStacksParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Layer": {
        "description": "One layer of a stack: the bores of one body that run together (a counterbore and its\nthrough hole are one layer, of their narrowest opening).",
        "properties": {
          "body": {
            "description": "The body's name.",
            "type": "string"
          },
          "d_mm": {
            "description": "The layer's narrowest diameter, in mm.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "slot": {
            "anyOf": [
              {
                "$ref": "#/$defs/Slot"
              },
              {
                "type": "null"
              }
            ],
            "description": "The narrowest bore's slot shape."
          },
          "t": {
            "description": "The extent from the stack's start, in mm.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "body",
          "d_mm",
          "t",
          "slot"
        ],
        "type": "object"
      },
      "LoneHole": {
        "description": "A hole in no stack.",
        "properties": {
          "at": {
            "description": "A point on the hole's axis.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "axis": {
            "description": "The unit axis, either way round.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "body": {
            "description": "The body's name.",
            "type": "string"
          },
          "d_mm": {
            "description": "The hole's diameter, in mm.",
            "format": "double",
            "type": "number"
          },
          "depth_mm": {
            "description": "The wall's extent along the axis, in mm.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "slot": {
            "anyOf": [
              {
                "$ref": "#/$defs/Slot"
              },
              {
                "type": "null"
              }
            ],
            "description": "The slot's shape."
          }
        },
        "required": [
          "body",
          "d_mm",
          "at",
          "axis",
          "depth_mm",
          "slot"
        ],
        "type": "object"
      },
      "Slot": {
        "description": "An obround slot's shape across the axis.",
        "properties": {
          "along": {
            "description": "The unit direction of the length.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "length_mm": {
            "description": "The overall length, end to end, in mm.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "length_mm",
          "along"
        ],
        "type": "object"
      },
      "Stack": {
        "description": "One stack: holes that line up through two or more touching bodies.",
        "properties": {
          "axis": {
            "description": "Unit axis, from the start into the stack (−z for a vertical stack).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "end": {
            "description": "The point on the axis the last layer ends at.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "grip_mm": {
            "description": "The clamped thickness, in mm.",
            "format": "double",
            "type": "number"
          },
          "layers": {
            "description": "The stack's layers, from its start along `axis`.",
            "items": {
              "$ref": "#/$defs/Layer"
            },
            "type": "array"
          },
          "start": {
            "description": "The point on the axis the first layer starts at.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          }
        },
        "required": [
          "axis",
          "start",
          "end",
          "grip_mm",
          "layers"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "`inspect.hole_stacks`'s reply: the stacks, and the holes in no stack.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "lone": {
        "description": "Holes in no stack.",
        "items": {
          "$ref": "#/$defs/LoneHole"
        },
        "type": "array"
      },
      "stacks": {
        "description": "Stacks of holes through two or more touching bodies, ordered by their start points.",
        "items": {
          "$ref": "#/$defs/Stack"
        },
        "type": "array"
      }
    },
    "required": [
      "stacks",
      "lone"
    ],
    "title": "HoleStacks",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
