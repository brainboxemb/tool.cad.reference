{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "library.places.refresh — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-library.places.refresh.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/library.places.refresh.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Scan library places again: one place, or every place.",
    "properties": {
      "changed_only": {
        "default": false,
        "description": "Scan only the places whose files changed since their last scan, judged by each file's\nlength and time (opening the window, and its focus). Default: scan in full (the Refresh\nbutton), which also reads an edit that kept a file's length and time.",
        "type": "boolean"
      },
      "path": {
        "description": "The place's folder, as listed. Default: every place.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "LibraryPlacesRefreshParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `library.places.refresh` returns: which places the app scans again.",
    "properties": {
      "changed_only": {
        "description": "Only the places whose files changed.",
        "type": "boolean"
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
      "path": {
        "description": "The place's folder; none for every place.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "path"
    ],
    "title": "LibraryPlacesRefreshed",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
