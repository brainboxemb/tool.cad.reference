{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.terminals — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.terminals.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.terminals.md)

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
    "description": "`inspect.terminals`: the pads, pins and sockets of bodies, found on their exact faces.",
    "properties": {
      "bodies": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "The bodies to look at, by name (default: every solid body)."
      },
      "max_area": {
        "default": null,
        "description": "The largest flat face that counts, in mm² (default 25): a terminal is small; a part's\nown faces are larger.",
        "exclusiveMinimum": 0,
        "maximum": 1000000.0,
        "type": [
          "number",
          "null"
        ]
      },
      "max_diameter": {
        "default": null,
        "description": "The widest round pin or socket that counts, in mm (default 5).",
        "exclusiveMinimum": 0,
        "maximum": 1000.0,
        "type": [
          "number",
          "null"
        ]
      }
    },
    "title": "TerminalsParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "BodyTerminals": {
        "description": "One body's terminals.",
        "properties": {
          "body": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "floors": {
            "description": "Flat faces bounded by concave edges only, smallest first.",
            "items": {
              "$ref": "#/$defs/TerminalFace"
            },
            "type": "array"
          },
          "pins": {
            "description": "Whole round bosses no wider than `max_diameter`.",
            "items": {
              "$ref": "#/$defs/RoundTerminal"
            },
            "type": "array"
          },
          "sockets": {
            "description": "Whole round holes no wider than `max_diameter`.",
            "items": {
              "$ref": "#/$defs/RoundTerminal"
            },
            "type": "array"
          },
          "tips": {
            "description": "Flat faces bounded by convex edges only, smallest first.",
            "items": {
              "$ref": "#/$defs/TerminalFace"
            },
            "type": "array"
          }
        },
        "required": [
          "body",
          "tips",
          "floors",
          "pins",
          "sockets"
        ],
        "type": "object"
      },
      "RoundTerminal": {
        "description": "A whole round pin (a boss) or socket (a hole) of the body.",
        "properties": {
          "axis": {
            "description": "Its unit axis.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "faces": {
            "description": "Its faces, by index on the body.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "length_mm": {
            "description": "Its length along the axis, mm.",
            "format": "double",
            "type": "number"
          },
          "origin": {
            "description": "The point on its axis at its lower end along `axis`, world mm.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "radius_mm": {
            "description": "Its radius, mm.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "faces",
          "origin",
          "axis",
          "radius_mm",
          "length_mm"
        ],
        "type": "object"
      },
      "TerminalFace": {
        "description": "A flat terminal face: a tip (bounded by convex edges only: a pad's top, a pin's end) or a\nfloor (concave edges only: a socket's or a pocket's floor).",
        "properties": {
          "area_mm2": {
            "description": "The face's area, mm².",
            "format": "double",
            "type": "number"
          },
          "center": {
            "description": "The face's centre (the centroid of its area), world mm: where a wire or a probe goes. On an\nL-shaped or ring-shaped face it can lie outside the face; `point_inside` never does.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "face": {
            "description": "The face, by its index on the body (`model.faces`).",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "normal": {
            "description": "The face's outward unit normal: the way a wire or a plug comes to it.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "point_inside": {
            "description": "A point inside the face, world mm: anywhere in it, often near an edge.",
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
          "face",
          "center",
          "point_inside",
          "normal",
          "area_mm2"
        ],
        "type": "object"
      },
      "TerminalsUnchecked": {
        "description": "A body that was not read, and why.",
        "properties": {
          "body": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "reason": {
            "type": "string"
          }
        },
        "required": [
          "body",
          "reason"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `inspect.terminals` returns.",
    "properties": {
      "bodies": {
        "description": "Each body read that has a terminal, in the design's body order.",
        "items": {
          "$ref": "#/$defs/BodyTerminals"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "max_area_mm2": {
        "description": "The largest flat face that counted, mm².",
        "format": "double",
        "type": "number"
      },
      "max_diameter_mm": {
        "description": "The widest round pin or socket that counted, mm.",
        "format": "double",
        "type": "number"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "unchecked": {
        "description": "Bodies not read: mesh bodies, which have no exact faces, and bodies the kernel refused.",
        "items": {
          "$ref": "#/$defs/TerminalsUnchecked"
        },
        "type": "array"
      }
    },
    "required": [
      "bodies",
      "max_area_mm2",
      "max_diameter_mm",
      "unchecked"
    ],
    "title": "Terminals",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
