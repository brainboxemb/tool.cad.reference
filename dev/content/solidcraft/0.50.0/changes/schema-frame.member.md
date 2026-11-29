{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "frame.member — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-frame.member.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/frame.member.md)

[Current command](../commands/frame.member.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/UpParam ` | **Not present** | ` {"description": "The world axis that is up for a member's profile: Z (the default), or another axis for a part drawn with that axis up.", "enum": ["X", "-X", "Y", "-Y", "Z", "-Z"], "type": "string"} ` |
| ` /properties/up ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/up `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/UpParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "The world axis that is up for the profile: its y points that way as far as each line\nallows, and lines along it are vertical members (their x along world X, or world Y when X\nis up). Default: Z."
}
```

Native metadata comparison only; runtime compatibility is not verified.
