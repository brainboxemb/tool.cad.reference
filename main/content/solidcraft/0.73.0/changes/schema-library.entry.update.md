{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "library.entry.update — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-library.entry.update.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/library.entry.update.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Replace copies' values with their library entries' current ones, in one undo step. A copy\nchanged in this design is replaced only with `discard_changes`; one whose entry can't be read\nis refused with the reason.",
    "properties": {
      "all": {
        "default": false,
        "description": "Every copy in the design. Default: false.",
        "type": "boolean"
      },
      "discard_changes": {
        "default": false,
        "description": "Replace the changes made in this design too. Default: false, so a copy changed here is refused.",
        "type": "boolean"
      },
      "looks": {
        "default": [],
        "description": "Looks copied from a library, by the entry's id (at most 1000): every body, face and\ncomponent that shows a copy of it gets the entry's look now.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "materials": {
        "default": [],
        "description": "Design materials copied from a library, by name (at most 1000). Their names, bodies and\nuses stay.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "title": "LibraryEntryUpdateParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "UpdatedCopy": {
        "description": "One copy `library.entry.update` looked at.",
        "properties": {
          "entry": {
            "description": "The entry it is a copy of.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "kind": {
            "description": "`material` or `appearance`.",
            "type": "string"
          },
          "name": {
            "description": "The design material's name, or the look's.",
            "type": "string"
          },
          "revision": {
            "description": "The entry's revision the copy holds now.",
            "type": "string"
          },
          "targets": {
            "description": "How many bodies, faces and components show the look (looks only).",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "updated": {
            "description": "Whether its values changed; false when it was up to date already.",
            "type": "boolean"
          }
        },
        "required": [
          "kind",
          "name",
          "entry",
          "revision",
          "updated"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `library.entry.update` returns.",
    "properties": {
      "copies": {
        "description": "Every copy asked about, updated or already up to date.",
        "items": {
          "$ref": "#/$defs/UpdatedCopy"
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
      }
    },
    "required": [
      "copies"
    ],
    "title": "LibraryCopiesUpdated",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
