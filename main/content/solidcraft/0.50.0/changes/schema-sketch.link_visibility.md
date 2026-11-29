{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.link_visibility — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sketch.link_visibility.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.link_visibility.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "IdList": {
        "description": "A list of ids (only the first 10 000 are read).",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "SketchKey": {
        "description": "A sketch's feature id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Show or hide links. Hidden links aren't drawn or picked; they still bound profiles, keep\ntheir constraints and follow their sources. Give `link`, `links` or `entities`.",
    "properties": {
      "entities": {
        "$ref": "#/$defs/IdList",
        "description": "Curves or points (or 3D curves) of links: the links they belong to."
      },
      "link": {
        "default": null,
        "description": "One link, by id.",
        "type": [
          "string",
          "null"
        ]
      },
      "links": {
        "$ref": "#/$defs/IdList",
        "description": "Links, by id."
      },
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SketchKey"
          },
          {
            "type": "null"
          }
        ],
        "description": "The sketch. Default: the sketch being edited."
      },
      "visible": {
        "default": null,
        "description": "Shown (true) or hidden (false). Default: shown if any of them is hidden, else hidden.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "LinkVisibilityParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "SolveInfo": {
        "description": "A solve's outcome after the edit.",
        "properties": {
          "dof": {
            "description": "Degrees of freedom left.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "solved": {
            "description": "The sketch solved, keeping its shape's orientation.",
            "type": "boolean"
          }
        },
        "required": [
          "solved",
          "dof"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.link_visibility` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "links": {
        "description": "The links shown or hidden.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SolveInfo"
          },
          {
            "type": "null"
          }
        ],
        "description": "The sketch's solve after the edit, or `null` when it wasn't solved."
      },
      "visible": {
        "description": "Whether they are shown now.",
        "type": "boolean"
      }
    },
    "required": [
      "links",
      "visible",
      "sketch"
    ],
    "title": "LinkVisibilityResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
