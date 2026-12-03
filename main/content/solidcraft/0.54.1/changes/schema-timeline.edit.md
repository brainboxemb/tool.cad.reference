{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "timeline.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-timeline.edit.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/timeline.edit.md)

[Current command](../commands/timeline.edit.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/SetFields/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/SetFields/description `

**0.53.0**

```json
"The fields to change, merged into the feature's definition as `timeline.inspect` returns it, e.g. {\"extent\": {\"distance\": \"30\"}} for an extrude or {\"angle\": \"90 deg\"} for a revolve. A dotted key names a nested field ({\"plane.distance\": \"8 mm\"} is {\"plane\": {\"distance\": \"8 mm\"}}). Expressions are text, or a number in mm or degrees. A field the definition doesn't have is refused."
```

**0.54.1**

```json
"The fields to change, merged into the feature's definition as `timeline.inspect` returns it, e.g. {\"extent\": {\"distance\": \"30\"}} for an extrude or {\"angle\": \"90 deg\"} for a revolve. A dotted key names a nested field ({\"plane.distance\": \"8 mm\"} is {\"plane\": {\"distance\": \"8 mm\"}}). Expressions are text, or a number in mm or degrees. A hole's `direction` may be `null`: it clears the direction, and the hole drills along the normal of the face its position lies on again. A field the definition doesn't have is refused."
```

Native metadata comparison only; runtime compatibility is not verified.
