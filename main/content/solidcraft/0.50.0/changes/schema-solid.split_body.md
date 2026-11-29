{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "solid.split_body — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-solid.split_body.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/solid.split_body.md)

[Current command](../commands/solid.split_body.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/tool_bodies ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/tool_bodies `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "default": null,
  "description": "With `tool_sheet` `body`: more surface bodies, by name, that cut with the tool's body,\neach whole and exactly as it is. Each cuts the pieces it crosses through and must cut one.",
  "items": {
    "type": "string"
  },
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
