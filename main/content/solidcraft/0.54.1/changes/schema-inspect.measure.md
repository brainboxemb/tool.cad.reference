{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "inspect.measure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-inspect.measure.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/inspect.measure.md)

[Current command](../commands/inspect.measure.md)

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/MeasuredBodies/properties/unmeasured_bodies ` | See value pair 1 | See value pair 1 |
| ` /$defs/MeasuredBodies/properties/warnings ` | **Not present** | ` {"description": "What the reply says of itself, such as bodies left out of the totals. Omitted when empty.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/UnmeasuredBody ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/MeasuredBodies/properties/unmeasured_bodies `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "The bodies that could not be measured at all, with why. They are in none of the totals\n(not in `open_bodies_skipped` either, which counts bodies that enclose no volume).\nOmitted when every body measured.",
  "items": {
    "$ref": "#/$defs/UnmeasuredBody"
  },
  "type": "array"
}
```

#### Value pair 3: ` /$defs/UnmeasuredBody `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "A body `inspect.measure` could not measure.",
  "properties": {
    "body": {
      "description": "Its name.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "reason": {
      "description": "Why it has no measurement.",
      "type": "string"
    }
  },
  "required": [
    "body",
    "reason"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
