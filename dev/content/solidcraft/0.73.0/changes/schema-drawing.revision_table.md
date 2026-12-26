{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.revision_table — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.revision_table.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.revision_table.md)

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
  "description": "What `drawing.revision_table` takes.",
  "properties": {
    "first": {
      "anyOf": [
        {
          "$ref": "#/$defs/RowSet"
        },
        {
          "type": "null"
        }
      ],
      "description": "The texts of a first revision, added with the table when the drawing has no revision yet\n(its revision the drawing's first number unless given)."
    },
    "sheet": {
      "description": "The sheet, by id or name.",
      "type": "string"
    }
  },
  "required": [
    "sheet"
  ],
  "title": "RevisionTableParams",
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
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A table on a sheet.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "record": {
      "description": "The record, as the drawing saves it."
    },
    "sheet": {
      "type": "string"
    },
    "table": {
      "type": "string"
    },
    "warnings": {
      "description": "Its view's item numbers couldn't be saved, so they can still move, and why; an override just\ngiven that names no row.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "table",
    "sheet",
    "record"
  ],
  "title": "TableResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
