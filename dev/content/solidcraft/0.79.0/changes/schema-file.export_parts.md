{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "file.export_parts — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-file.export_parts.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/file.export_parts.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "ComponentRef": {
        "description": "A component's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "One STEP file for each part the bill of materials counts, in the part's own coordinates.",
    "properties": {
      "components": {
        "description": "Only these components, by id or name (default: every part).",
        "items": {
          "$ref": "#/$defs/ComponentRef"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "dry_run": {
        "default": null,
        "description": "Write nothing and list what would be written (default false).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "folder": {
        "description": "Where the files go; made when it is missing.",
        "type": "string"
      },
      "name": {
        "default": null,
        "description": "The file name without extension (default `{part_number}_rev{revision}`): `{component}`, `{design}`\nand the part properties in braces stand for their values.",
        "type": [
          "string",
          "null"
        ]
      },
      "overwrite": {
        "default": null,
        "description": "Replace files that are already there (default false: refused, nothing written).",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "required": [
      "folder"
    ],
    "title": "ExportPartsParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "PartFile": {
        "description": "A part and its file.",
        "properties": {
          "bytes": {
            "description": "The size of the file written; none in a dry run.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "component": {
            "description": "The component, by id.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "name": {
            "type": "string"
          },
          "part_number": {
            "type": "string"
          },
          "path": {
            "type": "string"
          },
          "quantity": {
            "description": "How many the bill of materials counts.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "revision": {
            "type": "string"
          }
        },
        "required": [
          "component",
          "name",
          "quantity",
          "path"
        ],
        "type": "object"
      },
      "SkippedPart": {
        "description": "A component without a file, and why.",
        "properties": {
          "component": {
            "description": "The component, by id (0: the design itself).",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "name": {
            "type": "string"
          },
          "reason": {
            "type": "string"
          }
        },
        "required": [
          "component",
          "name",
          "reason"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `file.export_parts` returns.",
    "properties": {
      "dry_run": {
        "description": "Nothing was written.",
        "type": "boolean"
      },
      "files": {
        "items": {
          "$ref": "#/$defs/PartFile"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "folder": {
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "problems": {
        "description": "In a dry run: why the export would be refused.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "skipped": {
        "items": {
          "$ref": "#/$defs/SkippedPart"
        },
        "type": "array"
      },
      "warnings": {
        "description": "What a file leaves out or changes, each after its component's name.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "folder",
      "dry_run",
      "files",
      "skipped"
    ],
    "title": "ExportPartsResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
