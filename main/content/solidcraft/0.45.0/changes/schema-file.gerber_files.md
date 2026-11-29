{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "file.gerber_files — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-file.gerber_files.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/file.gerber_files.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Look at a board's files before inserting them: which file is which layer, and what the job\nfile says. Nothing changes.",
    "properties": {
      "path": {
        "description": "A zip, a folder, or any file in the board's folder.",
        "type": "string"
      }
    },
    "required": [
      "path"
    ],
    "title": "GerberFilesParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "SetFileInfo": {
        "description": "One Gerber or Excellon file of a board's set.",
        "properties": {
          "name": {
            "description": "Its name in the set (a path inside a zip), as `file.insert_gerber` takes it.",
            "type": "string"
          },
          "role": {
            "description": "`outline`, `drill`, `top_copper`, `bottom_copper`, `top_mask`, `bottom_mask`, `top_silk`,\n`bottom_silk`, or `other` (not used: paste, inner copper, drawings...).",
            "type": "string"
          }
        },
        "required": [
          "name",
          "role"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `file.gerber_files` returns.",
    "properties": {
      "files": {
        "description": "The Gerber and Excellon files found; other files are left out.",
        "items": {
          "$ref": "#/$defs/SetFileInfo"
        },
        "type": "array"
      },
      "finish": {
        "description": "The finish the job file gives, when it is one the import draws (`hasl` or `enig`).",
        "type": [
          "string",
          "null"
        ]
      },
      "name": {
        "description": "The board's default name: the zip's or the folder's.",
        "type": "string"
      },
      "source": {
        "description": "The zip or folder read.",
        "type": "string"
      },
      "thickness": {
        "description": "The board's thickness the job file gives, in mm.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "warnings": {
        "description": "What was noticed, such as two files for one layer.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "source",
      "files",
      "name",
      "warnings"
    ],
    "title": "GerberFilesResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
