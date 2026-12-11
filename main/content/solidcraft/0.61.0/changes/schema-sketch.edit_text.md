{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.edit_text — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.edit_text.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.edit_text.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/TextEdit/properties/vertical_align ` | See value pair 1 | See value pair 1 |
| ` /properties/vertical_align ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/TextEdit/properties/vertical_align `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "The block of lines against `at`, or the path: baseline (the first line's), top, middle (or\ncenter, centre) or bottom, either case. Default: baseline. When editing, kept when left out.",
  "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Bb][Aa][Ss][Ee][Ll][Ii][Nn][Ee]|[Tt][Oo][Pp]|[Mm][Ii][Dd][Dd][Ll][Ee]|[Cc][Ee][Nn][Tt][Ee][Rr]|[Cc][Ee][Nn][Tt][Rr][Ee]|[Bb][Oo][Tt][Tt][Oo][Mm])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
  "type": "string"
}
```

#### Value pair 2: ` /properties/vertical_align `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "The block of lines against `at`, or the path: baseline (the first line's), top, middle (or\ncenter, centre) or bottom, either case. Default: baseline. When editing, kept when left out.",
  "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Bb][Aa][Ss][Ee][Ll][Ii][Nn][Ee]|[Tt][Oo][Pp]|[Mm][Ii][Dd][Dd][Ll][Ee]|[Cc][Ee][Nn][Tt][Ee][Rr]|[Cc][Ee][Nn][Tt][Rr][Ee]|[Bb][Oo][Tt][Tt][Oo][Mm])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
  "type": "string"
}
```

Native metadata comparison only; runtime compatibility is not verified.
