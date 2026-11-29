{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "storage.get — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-storage.get.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/storage.get.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Read a plugin's data in the open design. A plugin reads its own and leaves `plugin` out.",
    "properties": {
      "len": {
        "default": null,
        "description": "The most document bytes to return, 1 to 524288 (512 KiB). Default 524288.",
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "offset": {
        "default": null,
        "description": "Read the serialized main document in parts: supplying `offset` or `len` returns a\nDocumentRead instead of StorageData. Byte offset; default 0.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "plugin": {
        "default": null,
        "description": "The plugin id. Required outside a plugin's run; inside one, only the plugin's own id.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "StorageGetParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "BlobInfo": {
        "description": "One of a plugin's files in the design.",
        "properties": {
          "bytes": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "cache": {
            "description": "A file the plugin can make again, which a save may drop.",
            "type": "boolean"
          },
          "name": {
            "type": "string"
          }
        },
        "required": [
          "name",
          "cache",
          "bytes"
        ],
        "type": "object"
      },
      "DocumentRead": {
        "description": "Part of a plugin's serialized main document, without the file list or metadata.",
        "properties": {
          "bytes": {
            "description": "The whole serialized document's size; 0 when there is none.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "data": {
            "description": "Raw JSON bytes from `offset`, base64; empty past the end or when there is no document.",
            "type": "string"
          },
          "offset": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "plugin": {
            "type": "string"
          }
        },
        "required": [
          "plugin",
          "data",
          "offset",
          "bytes"
        ],
        "type": "object"
      },
      "StorageData": {
        "description": "A plugin's data in the open design.",
        "properties": {
          "blobs": {
            "items": {
              "$ref": "#/$defs/BlobInfo"
            },
            "type": "array"
          },
          "document": {
            "description": "The main document; `null` when there is none."
          },
          "format": {
            "description": "The data's format number as saved; `null` when the design has none of this plugin's data.",
            "format": "uint32",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "name": {
            "description": "The plugin's name as its data records it (\"\" when unknown).",
            "type": "string"
          },
          "plugin": {
            "type": "string"
          },
          "plugin_format": {
            "description": "The format the running plugin writes, inside a plugin's run. A saved `format` lower than\nthis is data to migrate (the plugin's next `storage.set` saves it in this format); higher\nis data from a newer version of the plugin, which this one only reads.",
            "format": "uint32",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "plugin_version": {
            "description": "The version of the plugin that last wrote the data (\"\" when unknown).",
            "type": "string"
          },
          "read_only": {
            "description": "Whether the data can't be changed from here: written by a newer version of the plugin.",
            "type": "boolean"
          }
        },
        "required": [
          "plugin",
          "name",
          "plugin_version",
          "format",
          "read_only",
          "document",
          "blobs"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "anyOf": [
      {
        "$ref": "#/$defs/StorageData"
      },
      {
        "$ref": "#/$defs/DocumentRead"
      }
    ],
    "description": "Either the complete plugin data or a bounded read of its serialized main document.",
    "title": "StorageGetResult"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
