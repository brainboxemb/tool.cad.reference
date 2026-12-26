{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "library.entry.status — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-library.entry.status.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/library.entry.status.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Say whether each of this design's copies of library entries is up to date, compared with the\nlibraries the session holds. Reads no files and changes nothing.",
    "properties": {
      "looks": {
        "default": null,
        "description": "Also the looks on bodies, faces and components copied from a library. Default: true, or\nfalse when `materials` is given.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "materials": {
        "default": null,
        "description": "Only these design materials, by name (at most 1000), each one copied from a library.\nDefault: every design material copied from a library.",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      }
    },
    "title": "LibraryEntryStatusParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "LibraryCopy": {
        "description": "One copy of a library entry in the design, and how it compares with the entry now.",
        "properties": {
          "changed_here_too": {
            "description": "For `out_of_date`: whether the copy was changed in this design too.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "current_revision": {
            "description": "The entry's revision now, when its library has it.",
            "type": [
              "string",
              "null"
            ]
          },
          "entry": {
            "description": "The entry it was copied from, as its receipt says; none when the receipt was damaged.",
            "type": [
              "string",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "kind": {
            "description": "`material` (a design material) or `appearance` (a look on bodies, faces or components).",
            "type": "string"
          },
          "name": {
            "description": "The design material's name, or the look's.",
            "type": "string"
          },
          "revision": {
            "description": "The entry's revision when it was copied.",
            "type": [
              "string",
              "null"
            ]
          },
          "state": {
            "description": "`up_to_date`; `changed_here` (changed in this design since it was copied); `out_of_date`\n(the library has a newer revision); `entry_missing` (its library is used but no longer\nhas it); `library_unavailable`; `library_not_listed` (no listed place holds its library);\nor `receipt_damaged` (the file held a receipt in a shape no receipt has, so it isn't trusted).",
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
          "why": {
            "description": "Why it can't be compared with its entry, in words.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "kind",
          "name",
          "entry",
          "revision",
          "state"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `library.entry.status` returns.",
    "properties": {
      "copies": {
        "description": "Every copy asked about: the design materials, then each look copied from a library once\nwith the number of bodies, faces and components that show it.",
        "items": {
          "$ref": "#/$defs/LibraryCopy"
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
    "title": "LibraryCopiesStatus",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
