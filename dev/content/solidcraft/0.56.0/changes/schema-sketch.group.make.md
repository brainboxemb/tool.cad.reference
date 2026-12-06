{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.group.make — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.group.make.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.group.make.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "GroupScale": {
        "description": "fixed: the group keeps its size (3 degrees of freedom); free: it keeps its proportions, and one length dimension sets its size (4 degrees of freedom).",
        "enum": [
          "fixed",
          "free"
        ],
        "type": "string"
      },
      "NameList": {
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
        "description": "A name, or a list of names (at most 10000)."
      },
      "SketchTarget": {
        "anyOf": [
          {
            "minimum": 0,
            "type": "integer"
          },
          {
            "type": "string"
          }
        ],
        "description": "The sketch: its feature id or its name (default: the one being edited)."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Make a group of sketch curves: they keep their shape relative to each other while the group\nmoves and turns as one (and scales, with scale free). A construction line, the group's axis,\nis added: its start is the group origin. Coincident on the origin places the group; parallel,\nperpendicular or an angle on the axis turns it. Nothing moves. The constraints wholly inside\nthe curves are held: kept, not solved, until the group is ungrouped.",
    "properties": {
      "curves": {
        "$ref": "#/$defs/NameList",
        "description": "The curves of the group, by id; a member spline brings its guide lines. Refused: curves\nalready in a group, projected curves, text, offset outputs and pattern geometry."
      },
      "name": {
        "default": null,
        "description": "The group's name, at most 200 characters. Default: none (it is named by its id).",
        "type": [
          "string",
          "null"
        ]
      },
      "origin": {
        "default": null,
        "description": "A point the group origin goes on, by id: a member point, or another point, which the\norigin is then made coincident with. Default: the centre of the curves' bounding box. The\naxis runs along sketch +X for half the box's diagonal, rounded to 1, 2 or 5 times a power\nof ten.",
        "type": [
          "string",
          "null"
        ]
      },
      "scale": {
        "anyOf": [
          {
            "$ref": "#/$defs/GroupScale"
          },
          {
            "type": "null"
          }
        ],
        "description": "fixed (default) or free."
      },
      "show_constraints": {
        "default": null,
        "description": "Draw the constraints and dimensions the group holds while it is closed. Default: false\n(they are hidden: the group shows its curves, axis and glyph).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SketchTarget"
          },
          {
            "type": "null"
          }
        ],
        "description": "The sketch: its feature id or name. Default: the one being edited."
      }
    },
    "required": [
      "curves"
    ],
    "title": "GroupParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.group.make` and `sketch.group.properties` return.",
    "properties": {
      "axis": {
        "description": "The id of the group's axis line.",
        "type": "string"
      },
      "dof": {
        "description": "The sketch's degrees of freedom after the command.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "dropped": {
        "description": "`sketch.group.properties`: the ids of the constraints it no longer holds that did not hold\nwhere the geometry is, and were removed.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "group": {
        "description": "The group's id.",
        "type": "string"
      },
      "held": {
        "description": "The ids of the constraints the group holds (kept, not solved).",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "origin": {
        "description": "The id of the group origin, the axis's start point.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "group",
      "axis",
      "origin",
      "held",
      "dof",
      "sketch"
    ],
    "title": "GroupResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
