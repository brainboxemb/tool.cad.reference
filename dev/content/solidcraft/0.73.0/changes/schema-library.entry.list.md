{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "library.entry.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-library.entry.list.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/library.entry.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "List one library's entries, refused ones included. Reads no files: it answers from what the\nsession holds.",
    "properties": {
      "library": {
        "description": "The library's id, as `library.places.list` gives it.",
        "type": "string"
      }
    },
    "required": [
      "library"
    ],
    "title": "LibraryEntryListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ListedEntry": {
        "description": "One entry as its library lists it.",
        "properties": {
          "favorite": {
            "description": "A material entry the user starred (`library.entry.favorite`); absent otherwise. A starred\nappearance is a Render library favourite, by its look.",
            "type": "boolean"
          },
          "file": {
            "description": "Its file, from the library's folder.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "description": "Its id; none when the file can't be used.",
            "type": [
              "string",
              "null"
            ]
          },
          "kind": {
            "description": "`material` or `appearance`: the folder it is in.",
            "type": "string"
          },
          "name": {
            "type": [
              "string",
              "null"
            ]
          },
          "revision": {
            "description": "Its revision, as `library.entry.edit` and `.remove` take it.",
            "type": [
              "string",
              "null"
            ]
          },
          "why": {
            "description": "Why it can't be used.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "id",
          "revision",
          "kind",
          "name",
          "file",
          "why"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `library.entry.list` returns.",
    "properties": {
      "available": {
        "description": "Whether its entries are used.",
        "type": "boolean"
      },
      "entries": {
        "description": "Every entry file, refused ones included.",
        "items": {
          "$ref": "#/$defs/ListedEntry"
        },
        "type": "array"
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
      "why": {
        "description": "Why it isn't used.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "library",
      "available",
      "why",
      "entries"
    ],
    "title": "LibraryEntriesListed",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
