{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.dimension.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-drawing.dimension.inspect.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/FollowedResult ` | See value pair 1 | See value pair 1 |
| ` /$defs/RoleParam ` | **Not present** | ` {"description": "A dimension's role.", "enum": ["normal", "auxiliary", "exact"], "type": "string"} ` |
| ` /properties/followed ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/FollowedResult `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "What the sketch dimension a dimension follows says beside its value.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "role": {
      "$ref": "#/$defs/RoleParam",
      "description": "`normal`, `auxiliary` or `exact`."
    },
    "tolerance": {
      "description": "The tolerance beside the value this reads: deviations and limits in mm, or radians for an angle."
    }
  },
  "required": [
    "role"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /properties/followed `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/FollowedResult"
    },
    {
      "type": "null"
    }
  ],
  "description": "The tolerance and role of the sketch dimension it was brought in from (`record.tolerance_from`),\nwhen that one has any and this still reads its value: shown unless the record has its own."
}
```

Native metadata comparison only; runtime compatibility is not verified.
