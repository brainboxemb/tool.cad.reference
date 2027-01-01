{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.trim.path — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-sketch.trim.path.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.trim.path.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/warnings ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/warnings `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "The features the cut left on one piece of the line, and what each has now: a Frame Member that\ndoes not follow the other pieces, or gets new members on them, and an edge flange or hem on\nthe side of a sheet. Left out when there is none.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
