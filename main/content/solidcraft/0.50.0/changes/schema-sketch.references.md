{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.references — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sketch.references.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.references.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
    "description": "List a sketch's references (projected, intersected and included geometry) with their\nsource, the placement they read and their status. Read-only.",
    "properties": {
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SketchKey"
          },
          {
            "type": "null"
          }
        ],
        "description": "The sketch. Default: the sketch being edited, else every sketch with references."
      }
    },
    "title": "ReferencesParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "PlacementInfo": {
        "description": "An occurrence placement path and its name (\"A:2/B:1\").",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "name": {
            "description": "The occurrences' names, joined by `/` (\"the design\" for the root).",
            "type": "string"
          },
          "path": {
            "description": "The occurrence ids, from the top of the design down.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          }
        },
        "required": [
          "path",
          "name"
        ],
        "type": "object"
      },
      "ReferenceEntry": {
        "description": "One reference of a sketch.",
        "properties": {
          "author": {
            "anyOf": [
              {
                "$ref": "#/$defs/PlacementInfo"
              },
              {
                "type": "null"
              }
            ],
            "description": "The placement of the sketch's component it was made in, for a reference to another\ncomponent."
          },
          "bodies": {
            "description": "The bodies the source is on.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "construction": {
            "description": "All its curves are construction geometry.",
            "type": "boolean"
          },
          "curves": {
            "description": "Its curves' ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "frozen": {
            "type": "boolean"
          },
          "hidden": {
            "type": "boolean"
          },
          "kind": {
            "description": "How the geometry was brought in: `project`, `include` or `intersect`.",
            "type": "string"
          },
          "link": {
            "description": "The link's id.",
            "type": "string"
          },
          "occurrence": {
            "anyOf": [
              {
                "$ref": "#/$defs/PlacementInfo"
              },
              {
                "type": "null"
              }
            ],
            "description": "The exact occurrence placement it reads, for a reference to another component."
          },
          "omitted": {
            "description": "The source edges of deleted members, which stay out of it, by persistent name.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "points": {
            "description": "Its points' ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "reason": {
            "description": "Why it is lost or stale.",
            "type": [
              "string",
              "null"
            ]
          },
          "sketch": {
            "description": "The sketch's feature id.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "sketch_name": {
            "type": "string"
          },
          "source": {
            "description": "The source, in words.",
            "type": "string"
          },
          "status": {
            "description": "`current`; `stale` (shown where the source is now, stored where it was); `pending` (a\nplacement it reads has an uncaptured move); `frozen`; or `lost` (it keeps its last\ngeometry).",
            "type": "string"
          }
        },
        "required": [
          "sketch",
          "sketch_name",
          "link",
          "kind",
          "source",
          "bodies",
          "occurrence",
          "author",
          "status",
          "hidden",
          "frozen",
          "construction",
          "omitted",
          "curves",
          "points"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.references` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "references": {
        "items": {
          "$ref": "#/$defs/ReferenceEntry"
        },
        "type": "array"
      }
    },
    "required": [
      "references"
    ],
    "title": "ReferencesResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
