{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "solid.extrude — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-solid.extrude.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/solid.extrude.md)

[Current command](../commands/solid.extrude.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/face/$ref ` | **Not present** | ` "#/$defs/Point3" ` |
| ` /properties/face/anyOf ` | ` [{"$ref": "#/$defs/Point3"}, {"type": "null"}] ` | **Not present** |
| ` /properties/to_body_apart ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /properties/to_body_apart `

**0.48.1**

Not present.

**0.49.0**

```json
{
  "description": "On a Join To Object, leave the body the `to` pick is on as its own body, so the join\nchanges only the bodies in `targets`. Needs a Join with `to`. Default: a call that names\nits targets leaves that body apart; a call that names none takes it too.",
  "type": "boolean"
}
```

Native metadata comparison only; runtime compatibility is not verified.
