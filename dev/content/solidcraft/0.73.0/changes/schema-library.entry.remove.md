{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "library.entry.remove — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-library.entry.remove.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/library.entry.remove.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Move an entry's file to its library's `.removed` folder, when it still holds the revision\nread. Nothing is deleted.",
    "properties": {
      "entry": {
        "description": "The entry's id, as `library.entry.list` gives it.",
        "type": "string"
      },
      "revision": {
        "description": "The revision read with it: 64 hex digits.",
        "type": "string"
      }
    },
    "required": [
      "entry",
      "revision"
    ],
    "title": "LibraryEntryRemoveParams",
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
