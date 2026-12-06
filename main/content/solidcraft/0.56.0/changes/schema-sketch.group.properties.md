{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.group.properties — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.group.properties.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.group.properties.md)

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
    "description": "Change a group and capture its shape again from where its curves are now: its scale, its\nname and its members. The constraints wholly inside the new members are held, except those\nthat drove while the group existed. Whether the constraints it holds are drawn can be changed\non its own, without capturing its shape again.",
    "properties": {
      "add": {
        "anyOf": [
          {
            "$ref": "#/$defs/NameList"
          },
          {
            "type": "null"
          }
        ],
        "description": "Curves to add to the group, by id."
      },
      "group": {
        "description": "The group's id.",
        "type": "string"
      },
      "name": {
        "default": null,
        "description": "The group's new name; empty text removes it. Default: as it is.",
        "type": [
          "string",
          "null"
        ]
      },
      "remove": {
        "anyOf": [
          {
            "$ref": "#/$defs/NameList"
          },
          {
            "type": "null"
          }
        ],
        "description": "Members to take out of the group, by id."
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
        "description": "fixed or free. Default: as it is."
      },
      "show_constraints": {
        "default": null,
        "description": "Draw the constraints and dimensions the group holds while it is closed (true) or hide\nthem (false). Default: as it is. Given alone, it changes nothing else, and an open group\ntakes it too.",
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
      "group"
    ],
    "title": "GroupPropertiesParams",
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
