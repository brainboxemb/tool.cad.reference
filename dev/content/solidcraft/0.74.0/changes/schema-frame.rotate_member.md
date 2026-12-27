{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "frame.rotate_member — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-frame.rotate_member.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/frame.rotate_member.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/LengthExpr ` | See value pair 1 | See value pair 1 |
| ` /properties/line_1 ` | See value pair 2 | See value pair 2 |
| ` /properties/line_2 ` | **Not present** | `` {"default": null, "description": "A second line to touch, as `line_1`."} `` |
| ` /properties/move_across ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "How far the member stands from where the Frame Member laid it, along its profile's x as it lies before this\nturn (default 0)."} ` |
| ` /properties/move_up ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "The same along its profile's y (default 0)."} ` |

#### Value pair 1: ` /$defs/LengthExpr `

**0.73.0**

Not present.

**0.74.0**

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
  "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
}
```

#### Value pair 2: ` /properties/line_1 `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "default": null,
  "description": "Then move the turned member square to its line until its outside just touches this straight edge, sketch\nline or axis, seen along the member, from the side its centre is on. With `line_2`, both; alone with\n`parallel_to`, that line too. The move is worked out once and stored, the line is not. It wins over\n`move_across` and `move_up`."
}
```

Native metadata comparison only; runtime compatibility is not verified.
