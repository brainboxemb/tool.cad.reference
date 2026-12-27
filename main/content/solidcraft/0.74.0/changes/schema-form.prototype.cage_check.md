{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "form.prototype.cage_check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-form.prototype.cage_check.html"
}

**Added** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.cage_check.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "title": "Empty",
    "type": "object"
  },
  "output": {
    "$defs": {
      "CageNGon": {
        "description": "A cage face with other than four sides.",
        "properties": {
          "face": {
            "description": "The logical face ID.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "sides": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "face",
          "sides"
        ],
        "type": "object"
      },
      "CageStarPoint": {
        "description": "A star point of the cage check: a Form point where, in the cage the subdivision runs on, other\nthan four edges meet, or more than three on an open rim.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "rim": {
            "description": "Whether it lies on an open rim.",
            "type": "boolean"
          },
          "valence": {
            "description": "How many cage edges meet there.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "vertex": {
            "description": "The logical point ID.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "vertex",
          "valence",
          "rim"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "Where the active Form's cage is irregular, each list sorted by ID, for the whole Form (both\nsides of a mirror). Read-only.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "free_edges": {
        "description": "Logical edges of one face, each as its two points, the smaller first.",
        "items": {
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "type": "array"
      },
      "n_gons": {
        "description": "Cage faces with other than four sides; a refined Form has none.",
        "items": {
          "$ref": "#/$defs/CageNGon"
        },
        "type": "array"
      },
      "open_rims": {
        "description": "How many separate open rims the free edges make.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "star_points": {
        "items": {
          "$ref": "#/$defs/CageStarPoint"
        },
        "type": "array"
      },
      "t_points": {
        "description": "Logical points on the side of a face where an edge of a finer neighbour ends; only\nrefined Forms have them.",
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      }
    },
    "required": [
      "star_points",
      "n_gons",
      "t_points",
      "free_edges",
      "open_rims"
    ],
    "title": "CageCheckReply",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
