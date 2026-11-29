{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "plugin.grants — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-plugin.grants.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/plugin.grants.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "title": "GrantsParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "FileGrant": {
        "additionalProperties": false,
        "description": "A named folder resolved by the app after user approval, never a guest-supplied root.",
        "properties": {
          "folder": {
            "type": "string"
          },
          "name": {
            "type": "string"
          },
          "read": {
            "type": "boolean"
          },
          "write": {
            "type": "boolean"
          }
        },
        "required": [
          "name",
          "folder",
          "read",
          "write"
        ],
        "type": "object"
      },
      "GrantStatus": {
        "description": "Whether a stored approval still applies to the installed plugin.",
        "oneOf": [
          {
            "const": "current",
            "description": "It was approved for the installed manifest and component.",
            "type": "string"
          },
          {
            "const": "changed",
            "description": "The installed plugin changed since: it runs only after it is installed and approved again.",
            "type": "string"
          },
          {
            "const": "not_installed",
            "description": "No plugin of this id is installed.",
            "type": "string"
          },
          {
            "const": "unreadable",
            "description": "The installed plugin could not be read (the caller's file scope, a damaged package).",
            "type": "string"
          }
        ]
      },
      "StoredGrant": {
        "description": "What the user approved for one plugin.",
        "properties": {
          "command_groups": {
            "items": {
              "type": "string"
            },
            "type": "array",
            "uniqueItems": true
          },
          "folders": {
            "items": {
              "$ref": "#/$defs/FileGrant"
            },
            "type": "array"
          },
          "id": {
            "type": "string"
          },
          "input_folder": {
            "description": "Whether an importer may read the files beside the one it opens.",
            "type": "boolean"
          },
          "memory_mib": {
            "description": "Memory in MiB approved above the app's ceiling for plugins.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "package_hash": {
            "description": "The exact manifest and component approved (`approval` of `plugin.install`); none for a\nrecord from before approvals were bound to a package, which needs approval again.",
            "type": [
              "string",
              "null"
            ]
          },
          "status": {
            "$ref": "#/$defs/GrantStatus"
          }
        },
        "required": [
          "id",
          "status",
          "package_hash",
          "command_groups",
          "folders"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "grants": {
        "items": {
          "$ref": "#/$defs/StoredGrant"
        },
        "type": "array"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "grants"
    ],
    "title": "GrantsResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
