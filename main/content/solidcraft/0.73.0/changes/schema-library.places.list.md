{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "library.places.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-library.places.list.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/library.places.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "List the library places: the built-in library, My Library and the user's places, in the\norder their libraries are used. Reads no files: it answers from what the session holds.",
    "title": "LibraryPlacesListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ListedLibrary": {
        "description": "One library of a place.",
        "properties": {
          "available": {
            "description": "Whether its entries are used.",
            "type": "boolean"
          },
          "entries": {
            "description": "Entries listed, refused ones included.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "folder": {
            "description": "Its own folder; none for the built-in library.",
            "type": [
              "string",
              "null"
            ]
          },
          "id": {
            "type": [
              "string",
              "null"
            ]
          },
          "name": {
            "type": [
              "string",
              "null"
            ]
          },
          "refused": {
            "description": "Entries listed but refused, each for its own reason.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "why": {
            "description": "Why it isn't used, or why it can't be changed.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "id",
          "name",
          "folder",
          "available",
          "why",
          "entries",
          "refused"
        ],
        "type": "object"
      },
      "ListedPlace": {
        "description": "One place as the session holds it.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "kind": {
            "description": "`built_in`, `library` (one library folder) or `folder` (a folder of library folders).",
            "type": "string"
          },
          "libraries": {
            "description": "Its libraries as the scan found them, each with its status among all places.",
            "items": {
              "$ref": "#/$defs/ListedLibrary"
            },
            "type": "array"
          },
          "my_library": {
            "description": "Whether it is My Library, where new libraries are saved.",
            "type": "boolean"
          },
          "path": {
            "description": "Its folder; none for the built-in library.",
            "type": [
              "string",
              "null"
            ]
          },
          "read_only": {
            "description": "Whether SolidCraft may not change the libraries there.",
            "type": "boolean"
          },
          "scan": {
            "description": "How far its scan has got: `scanned`, `scanning` or `not_scanned`.",
            "type": "string"
          },
          "why": {
            "description": "Why the place can't be read, or why its scan couldn't start.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "kind",
          "path",
          "read_only",
          "my_library",
          "scan",
          "why",
          "libraries"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `library.places.list` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "places": {
        "description": "Every place, in the order libraries are used: the built-in library first.",
        "items": {
          "$ref": "#/$defs/ListedPlace"
        },
        "type": "array"
      }
    },
    "required": [
      "places"
    ],
    "title": "LibraryPlacesListed",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
