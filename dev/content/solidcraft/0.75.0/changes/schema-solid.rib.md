{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "solid.rib — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-solid.rib.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.rib.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/fillet ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/fillet `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/LengthExpr"
    },
    {
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    {
      "type": "null"
    }
  ],
  "description": "Root fillet radius where the sides meet the part. Leave blank or set to zero for sharp roots."
}
```

Native metadata comparison only; runtime compatibility is not verified.
