{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-annotation.list.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.list.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "KindParam": {
        "description": "An annotation kind.",
        "enum": [
          "frame",
          "datum",
          "dimension"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `annotation.list` takes.",
    "properties": {
      "component": {
        "default": null,
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "kind": {
        "anyOf": [
          {
            "$ref": "#/$defs/KindParam"
          },
          {
            "type": "null"
          }
        ],
        "description": "`frame`, `datum` or `dimension`."
      },
      "plane": {
        "default": null,
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "title": "ListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ItemResult": {
        "description": "A frame or a datum, as add, inspect and the list give it.",
        "properties": {
          "attention": {
            "description": "Why it needs attention: a lost reference, a datum letter no datum has, a grammar the standard\nor pick refuses, a repeated letter.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "component": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "dry_run": {
            "type": "boolean"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "frames": {
            "description": "A datum's: the frames that name its letters.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "id": {
            "description": "Its id; a dimension's constraint id."
          },
          "kind": {
            "description": "`frame`, `datum` or `dimension`.",
            "type": "string"
          },
          "plane": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "record": {
            "description": "The record as saved."
          },
          "references": {
            "description": "The persistent names of the faces and edges it references, as `model.faces` gives them.",
            "items": {
              "$ref": "#/$defs/ReferenceResult"
            },
            "type": "array"
          },
          "status": {
            "description": "`ok`, `ambiguous`, `suppressed`, `failed` or `lost`: lost annotations are kept.",
            "type": "string"
          },
          "text": {
            "description": "A frame's text (`⌖ ⌀0.1 Ⓜ | A | B | C`), a datum's letters, a dimension's tolerance.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "kind",
          "id",
          "plane",
          "component",
          "record",
          "references",
          "status"
        ],
        "type": "object"
      },
      "ReferenceResult": {
        "description": "One face or edge an annotation references.",
        "properties": {
          "body": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "kind": {
            "description": "`face` or `edge`.",
            "type": "string"
          },
          "name": {
            "type": "string"
          },
          "path": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          }
        },
        "required": [
          "kind",
          "body",
          "name"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `annotation.list` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "items": {
        "items": {
          "$ref": "#/$defs/ItemResult"
        },
        "type": "array"
      }
    },
    "required": [
      "items"
    ],
    "title": "ListResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
