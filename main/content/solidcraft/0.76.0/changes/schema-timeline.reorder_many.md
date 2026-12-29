{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "timeline.reorder_many — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-timeline.reorder_many.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.reorder_many.md)

## Output: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/ReplyWarning ` | See value pair 1 | See value pair 1 |
| ` /$defs/WarnedFeature ` | See value pair 2 | See value pair 2 |
| ` /properties/warnings ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/ReplyWarning `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/WarnedFeature",
      "description": "A feature whose warning is another one now, or ended. One that is not built now\n(suppressed, or after the history marker) is not listed."
    },
    {
      "description": "A text about the design.",
      "type": "string"
    }
  ],
  "description": "An entry of a reply's `warnings`."
}
```

#### Value pair 2: ` /$defs/WarnedFeature `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "A feature whose warning a change changed: its name and its warning now.",
  "properties": {
    "feature": {
      "description": "The feature's name.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "warning": {
      "description": "Its warning after the change; `null` when the change ended the warning it had.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "warning"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /properties/warnings `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "The features whose warning the move gave, changed or ended, such as a joined wall left\nfloating. The entries that are a text are about the design: a body kept as it was saved, or the\npieces of a body to check. Absent when there is nothing to say.",
  "items": {
    "$ref": "#/$defs/ReplyWarning"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
