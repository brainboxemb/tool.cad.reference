{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "storage.get — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-storage.get.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/storage.get.md)

[Current command](../commands/storage.get.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/len ` | ` {"default": null, "description": "The most document bytes to return, 1 to 524288 (512 KiB). Default 524288.", "format": "uint32", "minimum": 0, "type": ["integer", "null"]} ` | **Not present** |
| ` /properties/offset ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/offset `

**0.45.0**

```json
{
  "default": null,
  "description": "Read the serialized main document in parts: supplying `offset` or `len` returns a\nDocumentRead instead of StorageData. Byte offset; default 0.",
  "format": "uint64",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

**0.48.1**

Not present.

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/BlobInfo/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/DocumentRead ` | See value pair 2 | See value pair 2 |
| ` /$defs/StorageData ` | See value pair 3 | See value pair 3 |
| ` /anyOf ` | ` [{"$ref": "#/$defs/StorageData"}, {"$ref": "#/$defs/DocumentRead"}] ` | **Not present** |
| ` /description ` | ` "Either the complete plugin data or a bounded read of its serialized main document." ` | ` "A plugin's data in the open design." ` |
| ` /properties ` | See value pair 6 | See value pair 6 |
| ` /required ` | **Not present** | ` ["plugin", "name", "plugin_version", "format", "read_only", "document", "blobs"] ` |
| ` /title ` | ` "StorageGetResult" ` | ` "StorageData" ` |
| ` /type ` | **Not present** | ` "object" ` |

#### Value pair 2: ` /$defs/DocumentRead `

**0.45.0**

```json
{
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
}
```

**0.48.1**

Not present.

#### Value pair 3: ` /$defs/StorageData `

**0.45.0**

```json
{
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
```

**0.48.1**

Not present.

#### Value pair 6: ` /properties `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "blobs": {
    "items": {
      "$ref": "#/$defs/BlobInfo"
    },
    "type": "array"
  },
  "document": {
    "description": "The main document; `null` when there is none."
  },
  "finished_sketch": {
    "description": "Name of the sketch finished before this edit started.",
    "type": "string"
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
