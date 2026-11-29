{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.revision.tag.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.revision.tag.edit.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.revision.tag.edit.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "RevisionTagId": {
        "description": "A revision tag's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      },
      "TagSet": {
        "additionalProperties": false,
        "description": "A tag's place, size and text: each left out stays as it is.",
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
          "sheet": {
            "description": "The sheet, by id or name.",
            "type": "string"
          },
          "size_mm": {
            "format": "double",
            "type": "number"
          },
          "text": {
            "description": "Shown in place of its row's revision, or `null` to show the revision again.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.revision.tag.edit` takes.",
    "properties": {
      "set": {
        "$ref": "#/$defs/TagSet"
      },
      "tag": {
        "$ref": "#/$defs/RevisionTagId"
      }
    },
    "required": [
      "tag",
      "set"
    ],
    "title": "TagEditParams",
    "type": "object"
  },
  "output": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
