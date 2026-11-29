{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "file.export_mjcf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-file.export_mjcf.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/file.export_mjcf.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Export the whole assembly as a MuJoCo model (MJCF, docs/mjcf.md), with an STL mesh for each\nbody written next to it.",
    "properties": {
      "path": {
        "description": "The `.xml` file to write; the meshes go in its folder.",
        "type": "string"
      }
    },
    "required": [
      "path"
    ],
    "title": "ExportMjcfParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `file.export_mjcf` returns.",
    "properties": {
      "bodies": {
        "description": "How many bodies (not counting the world), joints and equality constraints the model has.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "equalities": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "files": {
        "description": "Every file written, the meshes first and the `.xml` last.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "format": {
        "description": "Always Mjcf.",
        "type": "string"
      },
      "joints": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "description": "The `.xml` file written.",
        "type": "string"
      },
      "warnings": {
        "description": "What the export could not carry over as it is in the design.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "path",
      "format",
      "files",
      "bodies",
      "joints",
      "equalities",
      "warnings"
    ],
    "title": "MjcfExportResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
