{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.revise",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.revise.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.revise.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.revise.json)

## Input JSON Schema

What \`drawing.revise\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` row ` | [` RevisionRowId `](#input-json-schema-type-revisionrowid) | No | The row to issue, as it reads. Left out, a new revision is added and issued. |  |
| ` set ` | [` RowSet `](#input-json-schema-type-rowset) | No | A new revision's texts: not given with \`row\`, which changes nothing in it. |  |


### Referenced types

#### Input JSON Schema type RevisionRowId

` string `

A revision row's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type RowSet

` object `

A row's texts as typed, and whether the table hides it: each left out stays as it is.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` checker ` | ` string ` | No |  |  |
| ` date ` | ` string ` | No |  |  |
| ` description ` | ` string ` | No |  |  |
| ` designer ` | ` string ` | No |  |  |
| ` hidden ` | ` boolean ` | No | Hidden from the revision table; still the newest revision while it is the last row. |  |
| ` revision ` | ` string ` | No | One line: a number, or letters when the drawing letters its revisions. |  |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "RevisionRowId": {
      "description": "A revision row's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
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
  "description": "What `drawing.revise` takes.",
  "properties": {
    "row": {
      "$ref": "#/$defs/RevisionRowId",
      "description": "The row to issue, as it reads. Left out, a new revision is added and issued."
    },
    "set": {
      "$ref": "#/$defs/RowSet",
      "description": "A new revision's texts: not given with `row`, which changes nothing in it."
    }
  },
  "title": "ReviseParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the revision commands return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` next ` | ` string \| null ` | Yes | The revision the next row gets, or none when nothing follows the highest. |  |
| ` rows ` | ` array ` of ([` RowResult `](#output-json-schema-type-rowresult)) | Yes | Every row, the oldest first: the newest is the drawing's revision. |  |
| ` changed ` | ` array ` of (` string `) | No | What an edit changed. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` issued ` | ` array ` of ([` RowResult `](#output-json-schema-type-rowresult)) | No | The issued history, the oldest first: each copy as it read when issued. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` row ` | ` string \| null ` | No | The row added, changed or deleted. |  |
| ` tag ` | ` string \| null ` | No | The tag added, changed or deleted. |  |
| ` tags ` | ` array ` of ([` TagResult `](#output-json-schema-type-tagresult)) | No | Every revision tag on the drawing's sheets. |  |
| ` tags_lost ` | ` array ` of (` string `) | No | The tags a deleted row leaves showing the revision they had, marked lost. |  |
| ` version ` | [` VersionResult `](#output-json-schema-type-versionresult) \| ` null ` | No | What \`drawing.revise\` issued against, when there is a version to name. |  |
| ` warnings ` | ` array ` of (` string `) | No | A revision in letters with a letter the lettering skips, kept as typed. |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` issued `

- ` Array item ` — [` RowResult `](#output-json-schema-type-rowresult)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` rows `

- ` Array item ` — [` RowResult `](#output-json-schema-type-rowresult)

### Structure: ` tags `

- ` Array item ` — [` TagResult `](#output-json-schema-type-tagresult)

### Structure: ` tags_lost `

- ` Array item ` — ` string `

### Structure: ` version `

- ` anyOf 1 ` — [` VersionResult `](#output-json-schema-type-versionresult)
- ` anyOf 2 ` — ` null `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type RowResult

` object `

One row, as the revision table shows it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` checker ` | ` string ` | Yes |  |  |
| ` date ` | ` string ` | Yes |  |  |
| ` description ` | ` string ` | Yes |  |  |
| ` designer ` | ` string ` | Yes |  |  |
| ` hidden ` | ` boolean ` | Yes |  |  |
| ` revision ` | ` string ` | Yes |  |  |
| ` row ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` version ` | [` VersionResult `](#output-json-schema-type-versionresult) \| ` null ` | No | An issued copy's: the design it was issued from, when there is a version to name. |  |


#### Output JSON Schema type TagResult

` object `

One revision tag.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` lost ` | ` boolean ` | Yes | Its row was deleted. |  |
| ` row ` | ` string ` | Yes |  |  |
| ` sheet ` | ` string ` | Yes |  |  |
| ` shows ` | ` string ` | Yes | What it shows: its row's revision, its own text, or, its row deleted, the revision it had. |  |
| ` size_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` tag ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type VersionResult

` object `

The design a revision was issued from: both parts opaque text from the version history.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` change ` | ` string ` | Yes |  |  |
| ` path ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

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

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
row?: a row's id, issued as it reads; set?: without `row`, the texts of a new revision to add and issue (as drawing.revision.add takes them) → {row, rows, next, issued: the issued history, the oldest first, version?: {path, change}, what it was issued against}. One undo step. A row is issued once; its copy keeps what it read when the row is edited, hidden or deleted. Nothing is filled in for you: no date, checker or approval.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.revise",
  "label": "Issue Revision",
  "panel": "",
  "params": "row?: a row's id, issued as it reads; set?: without `row`, the texts of a new revision to add and issue (as drawing.revision.add takes them) → {row, rows, next, issued: the issued history, the oldest first, version?: {path, change}, what it was issued against}. One undo step. A row is issued once; its copy keeps what it read when the row is edited, hidden or deleted. Nothing is filled in for you: no date, checker or approval.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/drawing.revise.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.revise.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.revise.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.revise.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.revise.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.revise.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.revise.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.revise.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.revise.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
