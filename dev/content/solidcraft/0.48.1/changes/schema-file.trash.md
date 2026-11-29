{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "file.trash — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-file.trash.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/file.trash.md)

[Current command](../commands/file.trash.md)

## Input: introduced

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.45.0**

```json
null
```

**0.48.1**

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move a saved design file to the system Trash, as `file.trash` reads its parameters. What is\nopen, and what its components link, is never trashed.",
  "properties": {
    "path": {
      "description": "The saved design file to move to the system Trash.",
      "maxLength": 4095,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "title": "FileTrashParams",
  "type": "object"
}
```

## Output: introduced

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.45.0**

```json
null
```

**0.48.1**

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.trash` returns.",
  "properties": {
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
      "description": "The design file that was moved to the system Trash.",
      "type": "string"
    },
    "trashed": {
      "description": "Always true: the file is in the system Trash, where the operating system can put it back.\nSolidCraft never deletes a design file for good.",
      "type": "boolean"
    }
  },
  "required": [
    "path",
    "trashed"
  ],
  "title": "FileTrashResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
