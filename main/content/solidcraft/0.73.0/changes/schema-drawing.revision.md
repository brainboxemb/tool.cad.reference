{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.revision — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.revision.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.revision.md)

## Input: introduced

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.61.0**

```json
null
```

**0.73.0**

```json
{
  "$defs": {
    "RowSet": {
      "additionalProperties": false,
      "description": "A row's texts as typed, and whether the table hides it: each left out stays as it is.",
      "properties": {
        "checker": {
          "type": "string"
        },
        "date": {
          "type": "string"
        },
        "description": {
          "type": "string"
        },
        "designer": {
          "type": "string"
        },
        "hidden": {
          "description": "Hidden from the revision table; still the newest revision while it is the last row.",
          "type": "boolean"
        },
        "revision": {
          "description": "One line: a number, or letters when the drawing letters its revisions.",
          "type": "string"
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.revision.add` takes.",
  "properties": {
    "set": {
      "$ref": "#/$defs/RowSet",
      "description": "The new row's texts (when not given, only the next revision)."
    }
  },
  "title": "RevisionAddParams",
  "type": "object"
}
```

## Output: introduced

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.61.0**

```json
null
```

**0.73.0**

```json
{
  "$defs": {
    "RowResult": {
      "description": "One row, as the revision table shows it.",
      "properties": {
        "checker": {
          "type": "string"
        },
        "date": {
          "type": "string"
        },
        "description": {
          "type": "string"
        },
        "designer": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hidden": {
          "type": "boolean"
        },
        "revision": {
          "type": "string"
        },
        "row": {
          "type": "string"
        },
        "version": {
          "anyOf": [
            {
              "$ref": "#/$defs/VersionResult"
            },
            {
              "type": "null"
            }
          ],
          "description": "An issued copy's: the design it was issued from, when there is a version to name."
        }
      },
      "required": [
        "row",
        "revision",
        "description",
        "designer",
        "checker",
        "date",
        "hidden"
      ],
      "type": "object"
    },
    "TagResult": {
      "description": "One revision tag.",
      "properties": {
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "lost": {
          "description": "Its row was deleted.",
          "type": "boolean"
        },
        "row": {
          "type": "string"
        },
        "sheet": {
          "type": "string"
        },
        "shows": {
          "description": "What it shows: its row's revision, its own text, or, its row deleted, the revision it had.",
          "type": "string"
        },
        "size_mm": {
          "format": "double",
          "type": "number"
        },
        "tag": {
          "type": "string"
        }
      },
      "required": [
        "tag",
        "row",
        "sheet",
        "at",
        "size_mm",
        "shows",
        "lost"
      ],
      "type": "object"
    },
    "VersionResult": {
      "description": "The design a revision was issued from: both parts opaque text from the version history.",
      "properties": {
        "change": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "type": "string"
        }
      },
      "required": [
        "path",
        "change"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the revision commands return.",
  "properties": {
    "changed": {
      "description": "What an edit changed.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "issued": {
      "description": "The issued history, the oldest first: each copy as it read when issued.",
      "items": {
        "$ref": "#/$defs/RowResult"
      },
      "type": "array"
    },
    "next": {
      "description": "The revision the next row gets, or none when nothing follows the highest.",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "row": {
      "description": "The row added, changed or deleted.",
      "type": [
        "string",
        "null"
      ]
    },
    "rows": {
      "description": "Every row, the oldest first: the newest is the drawing's revision.",
      "items": {
        "$ref": "#/$defs/RowResult"
      },
      "type": "array"
    },
    "tag": {
      "description": "The tag added, changed or deleted.",
      "type": [
        "string",
        "null"
      ]
    },
    "tags": {
      "description": "Every revision tag on the drawing's sheets.",
      "items": {
        "$ref": "#/$defs/TagResult"
      },
      "type": "array"
    },
    "tags_lost": {
      "description": "The tags a deleted row leaves showing the revision they had, marked lost.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "version": {
      "anyOf": [
        {
          "$ref": "#/$defs/VersionResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "What `drawing.revise` issued against, when there is a version to name."
    },
    "warnings": {
      "description": "A revision in letters with a letter the lettering skips, kept as typed.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "rows",
    "next"
  ],
  "title": "RevisionsResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
