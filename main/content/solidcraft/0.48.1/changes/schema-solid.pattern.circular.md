{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "solid.pattern.circular — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-solid.pattern.circular.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/solid.pattern.circular.md)

[Current command](../commands/solid.pattern.circular.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FeatureNotice/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/FeatureResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/NoticeAction/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /anyOf ` | See value pair 4 | See value pair 4 |

#### Value pair 4: ` /anyOf `

**0.45.0**

```json
[
  {
    "$ref": "#/$defs/FeatureResult",
    "description": "With `features` or `bodies`."
  },
  {
    "description": "With `components`.",
    "properties": {
      "occurrences": {
        "description": "The new occurrences' ids.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "occurrences"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "$ref": "#/$defs/FeatureResult",
    "description": "With `features` or `bodies`."
  },
  {
    "description": "With `components`.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "occurrences": {
        "description": "The new occurrences' ids.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "occurrences"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
