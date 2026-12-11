{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "weld.import_points — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-weld.import_points.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.import_points.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "WeldImportCoordinates": {
        "description": "Where a file's points lie on the parts.",
        "oneOf": [
          {
            "const": "top_face",
            "description": "On the outer face of the top sheet, in the design's coordinates, in millimetres.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Import resistance spot-weld points from CSV text or a CSV file.",
    "properties": {
      "coordinates": {
        "$ref": "#/$defs/WeldImportCoordinates",
        "description": "Where the file's points lie. Required: a file's convention is never guessed."
      },
      "duplicate_distance": {
        "default": null,
        "description": "Two spots on the same sheets this near or nearer are one spot twice, mm (default 0.05).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "partial": {
        "default": null,
        "description": "Import the rows that fit and report the rest (default false: one failing row imports nothing).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "path": {
        "default": null,
        "description": "The CSV file to read. Give this or `text`.",
        "type": [
          "string",
          "null"
        ]
      },
      "system": {
        "default": null,
        "description": "The system or data set the file's ids belong to. An id is there once per system; with none,\nonce among the points without one. Never taken from the file or its path.",
        "type": [
          "string",
          "null"
        ]
      },
      "text": {
        "default": null,
        "description": "The CSV itself. Give this or `path`.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "coordinates"
    ],
    "title": "WeldImportPointsParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "WeldImportFailedRow": {
        "description": "One row left out, with why.",
        "properties": {
          "field": {
            "description": "The column the problem is in, when it is in one.",
            "type": [
              "string",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "reason": {
            "type": "string"
          },
          "row": {
            "description": "The row in the file, the header being row 1.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "row",
          "reason"
        ],
        "type": "object"
      },
      "WeldImportedPoint": {
        "description": "One row imported: the weld it became.",
        "properties": {
          "external_id": {
            "description": "The row's id, as saved on the spot's point.",
            "type": [
              "string",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "description": "Shared document identity of the new weld.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "number": {
            "description": "Visible weld number, W1, W2, etc.",
            "type": "string"
          },
          "row": {
            "description": "The row in the file, the header being row 1.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "row",
          "id",
          "number"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What an import did: one weld a row imported, and the rows a partial import left out.",
    "properties": {
      "failed": {
        "description": "Rows left out. Empty unless `partial` was asked for.",
        "items": {
          "$ref": "#/$defs/WeldImportFailedRow"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "imported": {
        "items": {
          "$ref": "#/$defs/WeldImportedPoint"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "Parameter diagnostics in warn mode.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "imported",
      "failed"
    ],
    "title": "WeldPointsImported",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
