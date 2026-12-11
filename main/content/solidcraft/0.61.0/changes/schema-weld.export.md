{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "weld.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-weld.export.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.export.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "WeldExportFormat": {
        "description": "The file a weld export writes.",
        "enum": [
          "csv",
          "json"
        ],
        "type": "string"
      },
      "WeldStatusKind": {
        "description": "Built: where its picks' names are now. no_longer_fits: its picks are found but a size no longer\nfits. lost: a part, face or edge it was picked on is gone. ambiguous: a face it was picked on is\nsplit into pieces. failed: its picks are found but it does not build there. suppressed: a part,\nface or edge it was picked on is made by a suppressed or rolled back feature. weld.status only\nreports this: it builds each weld on a copy of the design and keeps no shape.",
        "enum": [
          "built",
          "no_longer_fits",
          "lost",
          "ambiguous",
          "failed",
          "suppressed"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "The design's saved welds as a list for quality assurance: what each weld's record holds, nothing\nmeasured, built or worked out beyond the sums the list names. Read only.",
    "properties": {
      "bom": {
        "default": false,
        "description": "csv only: start the file with a UTF-8 byte order mark, which Excel needs to read it as UTF-8.",
        "type": "boolean"
      },
      "format": {
        "anyOf": [
          {
            "$ref": "#/$defs/WeldExportFormat"
          },
          {
            "type": "null"
          }
        ],
        "description": "csv or json; left out: by the path's ending, else json."
      },
      "ids": {
        "description": "Only these welds, by the identity weld.create returned. One that does not exist is refused.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "numbers": {
        "description": "Only these welds, by their numbers (3 for W3). One that does not exist is refused.",
        "items": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "path": {
        "description": "The file to write; left out: the text comes back in the reply.",
        "type": [
          "string",
          "null"
        ]
      },
      "process": {
        "description": "Only welds whose process is one of these ISO 4063 texts, exactly as saved (135, 131-D).",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "statuses": {
        "description": "Only welds whose weld.status is one of these (built, no_longer_fits, lost, ambiguous,\nfailed, suppressed); fills the status columns as `with_status` does.",
        "items": {
          "$ref": "#/$defs/WeldStatusKind"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "weld_type": {
        "description": "Only welds of these types (fillet, butt, edge, plug, spot, seam, stud, surfacing, tack).",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "with_status": {
        "default": false,
        "description": "Fill each weld's `status` and `status_reason` as weld.status gives them: each weld is found\nagain on its parts as they are now and built on a copy of the design, which takes longer.\nLeft out: those columns stay empty and nothing is built.",
        "type": "boolean"
      }
    },
    "title": "WeldExportParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "WeldExportFormat": {
        "description": "The file a weld export writes.",
        "enum": [
          "csv",
          "json"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What a weld export wrote.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "format": {
        "$ref": "#/$defs/WeldExportFormat"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "description": "The file written, when a path was given.",
        "type": [
          "string",
          "null"
        ]
      },
      "rows": {
        "description": "How many rows the csv holds beside its header: one for each side of each weld.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "text": {
        "description": "The list's text, when no path was given.",
        "type": [
          "string",
          "null"
        ]
      },
      "welds": {
        "description": "How many welds the list holds.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "format",
      "welds"
    ],
    "title": "WeldExported",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
