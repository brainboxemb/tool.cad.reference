{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.revision.tag.add",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.revision.tag.add.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.revision.tag.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.revision.tag.add.json)

## Input JSON Schema

What \`drawing.revision.tag.add\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | Its centre, in paper millimetres from the sheet's lower-left corner. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` row ` | [` RevisionRowId `](#input-json-schema-type-revisionrowid) | Yes |  |  |
| ` sheet ` | ` string ` | Yes | The sheet, by id or name. |  |
| ` size_mm ` | ` number ` | No | The length of its side, 1 to 50 mm (default 8.3, which shows a revision 2.5 mm high). | format: ` "double" ` |
| ` text ` | ` string ` | No | Shown in place of its row's revision. |  |


### Structure: ` at `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Input JSON Schema type RevisionRowId

` string `

A revision row's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "RevisionRowId": {
      "description": "A revision row's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.revision.tag.add` takes.",
  "properties": {
    "at": {
      "description": "Its centre, in paper millimetres from the sheet's lower-left corner.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "row": {
      "$ref": "#/$defs/RevisionRowId"
    },
    "sheet": {
      "description": "The sheet, by id or name.",
      "type": "string"
    },
    "size_mm": {
      "description": "The length of its side, 1 to 50 mm (default 8.3, which shows a revision 2.5 mm high).",
      "format": "double",
      "type": "number"
    },
    "text": {
      "description": "Shown in place of its row's revision.",
      "type": "string"
    }
  },
  "required": [
    "row",
    "sheet",
    "at"
  ],
  "title": "TagAddParams",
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
row: a row's id; sheet: id or name; at: [x, y] on paper; size_mm?: its side, 1 to 50 (default 8.3, for a 2.5 mm revision); text?: shown in place of the row's revision → {tag, rows, next, tags: [{tag, row, sheet, at, size_mm, shows, lost}]}. Drawn on the sheet as a triangle round what it shows, its place the centroid.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.revision.tag.add",
  "label": "Add Revision Tag",
  "panel": "",
  "params": "row: a row's id; sheet: id or name; at: [x, y] on paper; size_mm?: its side, 1 to 50 (default 8.3, for a 2.5 mm revision); text?: shown in place of the row's revision → {tag, rows, next, tags: [{tag, row, sheet, at, size_mm, shows, lost}]}. Drawn on the sheet as a triangle round what it shows, its place the centroid.",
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
| [0.61.0](../../0.61.0/commands/drawing.revision.tag.add.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.revision.tag.add.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.revision.tag.add.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.revision.tag.add.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.revision.tag.add.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.revision.tag.add.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.revision.tag.add.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.revision.tag.add.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.revision.tag.add.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
