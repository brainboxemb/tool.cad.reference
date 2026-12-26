{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "library.entry.picks — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-library.entry.picks.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/library.entry.picks.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "List the user's starred material entries and the entries copied into a design most recently,\neach with whether the session's libraries can use it now. Reads no files.",
    "title": "LibraryEntryPicksParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "LibraryPick": {
        "description": "One kept pick. One that can't be used now is listed with why, never left out.",
        "properties": {
          "entry": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "kind": {
            "description": "`material` or `appearance`, when the entry can be used.",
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
          "state": {
            "description": "`usable`, `entry_missing`, `library_unavailable` or `library_not_listed`, as\n`library.entry.status` words them.",
            "type": "string"
          },
          "why": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "entry",
          "kind",
          "name",
          "state",
          "why"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `library.entry.picks` returns.",
    "properties": {
      "favorites": {
        "description": "The starred material entries, by id.",
        "items": {
          "$ref": "#/$defs/LibraryPick"
        },
        "type": "array"
      },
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
      "recent": {
        "description": "The entries copied into a design (`material.assign`, `appearance.assign` with `entry`),\nnewest first.",
        "items": {
          "$ref": "#/$defs/LibraryPick"
        },
        "type": "array"
      }
    },
    "required": [
      "favorites",
      "recent"
    ],
    "title": "LibraryPicksListed",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
