{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "library.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-library.create.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/library.create.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Make a new library in a listed place.",
    "properties": {
      "name": {
        "description": "The library's name: 1 to 128 bytes, without surrounding spaces or control characters.",
        "type": "string"
      },
      "place": {
        "description": "A listed place's folder, as `library.places.list` gives it. In a folder place the library\ngets a new subfolder named after it; a library place's own folder must be empty.",
        "type": "string"
      },
      "provenance": {
        "additionalProperties": false,
        "default": {
          "license": "LicenseRef-User-Provided"
        },
        "description": "Where its entries come from, saved in the library's manifest. Default: user-provided.",
        "properties": {
          "author": {
            "description": "Who made it: 1 to 256 bytes, without surrounding spaces or control characters.",
            "type": "string"
          },
          "license": {
            "description": "Its licence, such as an SPDX expression: 1 to 128 bytes, without surrounding spaces or control characters.",
            "type": "string"
          },
          "source_url": {
            "description": "Where it was published: 1 to 2048 bytes, without surrounding spaces or control characters.",
            "type": "string"
          }
        },
        "required": [
          "license"
        ],
        "type": "object"
      }
    },
    "required": [
      "place",
      "name"
    ],
    "title": "LibraryCreateParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `library.create` and the `library.entry.*` writes return.",
    "properties": {
      "entry": {
        "description": "The entry's id, for an entry's write.",
        "type": [
          "string",
          "null"
        ]
      },
      "file": {
        "description": "The file written, from the library's folder, with `/` between names (for a removal: where\nit moved).",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "library": {
        "description": "The library's id.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "revision": {
        "description": "The entry's revision after the write (for a removal: the one removed).",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "library",
      "file"
    ],
    "title": "LibraryWritten",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
