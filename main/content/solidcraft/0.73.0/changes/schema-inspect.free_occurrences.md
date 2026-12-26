{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.free_occurrences — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.free_occurrences.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.free_occurrences.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DrivenOccurrence ` | See value pair 1 | See value pair 1 |
| ` /properties/driven ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/DrivenOccurrence `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "An occurrence the joints leave free but that another one places, so it moves only with it.",
  "properties": {
    "by": {
      "description": "How it follows it: `mirror` (a mirror image kept following its source) or `pattern` (a\ncomponent-pattern copy, placed from its seed).",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "follows": {
      "description": "The occurrence it follows.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "follows_name": {
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "occurrence": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "occurrence",
    "name",
    "follows",
    "follows_name",
    "by"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /properties/driven `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The occurrences the joints leave free that another one places (a mirror image, a\ncomponent-pattern copy): not in `occurrences`, not counted as free. Left out when empty.",
  "items": {
    "$ref": "#/$defs/DrivenOccurrence"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
