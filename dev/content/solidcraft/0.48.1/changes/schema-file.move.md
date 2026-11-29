{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "file.move — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-file.move.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/file.move.md)

[Current command](../commands/file.move.md)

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
  "description": "Copy or move a saved design file, as `file.copy` and `file.move` read their parameters. The\ndesign that is open is not changed, and neither command makes an undo step.",
  "properties": {
    "destination": {
      "description": "Where to put it, which also renames the file when the folder stays the same. Nothing is\nreplaced: a call whose destination already exists is refused. Both ends must keep a\nsupported design extension, and a design whose components or drawings link other files\nkeeps those links pointing at the same originals in the new place.",
      "maxLength": 4095,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "path": {
      "description": "The saved design file to copy or move.",
      "maxLength": 4095,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    }
  },
  "required": [
    "path",
    "destination"
  ],
  "title": "FileTransferParams",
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
  "description": "What `file.copy` and `file.move` return: the design file and where it is now.",
  "properties": {
    "destination": {
      "description": "Where that file is now. For a copy this is a second file with the same contents; for a\nmove the original name is gone.",
      "type": "string"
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
      "description": "The design file that was copied or moved.",
      "type": "string"
    }
  },
  "required": [
    "path",
    "destination"
  ],
  "title": "FileTransferResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
