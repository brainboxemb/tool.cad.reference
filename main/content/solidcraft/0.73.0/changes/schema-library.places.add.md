{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "library.places.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-library.places.add.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/library.places.add.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Add a library place. The app keeps the list: the engine checks the change and echoes it.",
    "properties": {
      "at": {
        "description": "Where in the list it goes, from 0. Default: the end.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "kind": {
        "description": "`library`: the folder is one library folder. `folder`: its subfolders are library folders.",
        "enum": [
          "library",
          "folder"
        ],
        "type": "string"
      },
      "path": {
        "description": "The place's folder: an absolute path, at most 4096 bytes.",
        "type": "string"
      },
      "read_only": {
        "description": "Whether SolidCraft may not change the libraries there. Default: a network folder is\nread-only, any other is not.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "required": [
      "path",
      "kind"
    ],
    "title": "LibraryPlacesAddParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `library.places.add`, `.remove` and `.set` return: the change as checked, for the app\nto apply to its list.",
    "properties": {
      "at": {
        "description": "Where in the list the place is after the change, when it says.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "description": "`library` or `folder`, for an added place.",
        "type": [
          "string",
          "null"
        ]
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "description": "The place's folder.",
        "type": "string"
      },
      "read_only": {
        "description": "Whether the place is read-only after the change, when it says.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "required": [
      "path"
    ],
    "title": "LibraryPlaceChange",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
