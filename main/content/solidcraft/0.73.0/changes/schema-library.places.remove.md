{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "library.places.remove — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-library.places.remove.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/library.places.remove.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Remove a library place from the list. Its files are left as they are.",
    "properties": {
      "path": {
        "description": "The place's folder, as listed.",
        "type": "string"
      }
    },
    "required": [
      "path"
    ],
    "title": "LibraryPlacesRemoveParams",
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
