{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "solid.pattern.path — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-solid.pattern.path.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/solid.pattern.path.md)

[Current command](../commands/solid.pattern.path.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/start ` | See value pair 1 | See value pair 1 |
| ` /properties/start_fraction ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/NumberExpr"}, {"type": "null"}], "description": "The start point as a fraction, 0 to 1, of the path's length, kept as the path changes."} ` |

#### Value pair 1: ` /properties/start `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/LengthExpr"
    },
    {
      "type": "null"
    }
  ],
  "description": "The start point: how far along the path the original sits, the copies measured on from\nthere. Default 0, the path's start. Give this or `start_fraction`, not both."
}
```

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
