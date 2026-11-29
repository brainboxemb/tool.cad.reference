{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "storage.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-storage.list.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/storage.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "List the plugins that keep data in the open design (takes nothing).",
    "title": "StorageListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "DataStatus": {
        "description": "Whether the plugin that keeps some data can change it here.",
        "oneOf": [
          {
            "const": "ready",
            "description": "The plugin is installed, on, and writes this format.",
            "type": "string"
          },
          {
            "const": "migrate",
            "description": "The plugin is installed and on, and writes a newer format: it migrates the data when it next\nwrites it.",
            "type": "string"
          },
          {
            "const": "missing",
            "description": "The plugin isn't installed: the data is kept and saved back unchanged.",
            "type": "string"
          },
          {
            "const": "disabled",
            "description": "The plugin is installed but turned off.",
            "type": "string"
          },
          {
            "const": "older",
            "description": "The installed plugin keeps no data in designs, or keeps an older format than this data's.",
            "type": "string"
          }
        ]
      },
      "StoredPlugin": {
        "description": "One plugin's data in the open design, and whether that plugin can change it here.",
        "properties": {
          "bytes": {
            "description": "The bytes it keeps, its main document and files together.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "format": {
            "description": "The data's format number as saved; 0 when unknown.",
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "installed_version": {
            "description": "The installed plugin's version, when it is installed.",
            "type": [
              "string",
              "null"
            ]
          },
          "name": {
            "description": "The plugin's name: the installed plugin's, else the one its data records, else its id.",
            "type": "string"
          },
          "plugin": {
            "type": "string"
          },
          "plugin_version": {
            "description": "The version of the plugin that last wrote the data (\"\" when unknown).",
            "type": "string"
          },
          "read_only": {
            "description": "Whether the data is only kept, not changed, here (every status but ready and migrate).",
            "type": "boolean"
          },
          "status": {
            "$ref": "#/$defs/DataStatus"
          }
        },
        "required": [
          "plugin",
          "name",
          "plugin_version",
          "format",
          "status",
          "read_only",
          "bytes"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The plugins that keep data in the open design.",
    "properties": {
      "plugins": {
        "items": {
          "$ref": "#/$defs/StoredPlugin"
        },
        "type": "array"
      }
    },
    "required": [
      "plugins"
    ],
    "title": "StorageList",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
