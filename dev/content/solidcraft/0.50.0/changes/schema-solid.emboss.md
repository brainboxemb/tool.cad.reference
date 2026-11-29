{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "solid.emboss — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-solid.emboss.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/solid.emboss.md)

[Current command](../commands/solid.emboss.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/AngleExpr ` | See value pair 1 | See value pair 1 |
| ` /properties/angle ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/AngleExpr"}, {"type": "null"}], "description": "A turn of the profiles, counter-clockwise in the sketch, about the middle of their bounds.\nThe offsets are not turned with them. Default: none."} ` |
| ` /properties/offset_x ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "A shift of the profiles along the sketch's x before they are laid on the face. The sketch\nis not changed. Default: none."} ` |
| ` /properties/offset_y ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "A shift of the profiles along the sketch's y. Default: none."} ` |

#### Value pair 1: ` /$defs/AngleExpr `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "anyOf": [
    {
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    },
    {
      "maxLength": 4096,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    }
  ],
  "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
}
```

Native metadata comparison only; runtime compatibility is not verified.
