{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "inspect.interference — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-inspect.interference.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/inspect.interference.md)

[Current command](../commands/inspect.interference.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/envelopes ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/envelopes `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "default": null,
  "description": "Component envelopes (`solid.bounding_solid` with `component`) are left out unless named\n(the default, false); true checks each one instead of the bodies inside it, and a body\nnamed inside one means it. An envelope is never paired with a body inside it.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
