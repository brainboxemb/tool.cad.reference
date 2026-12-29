{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "solid.hole — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-solid.hole.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.hole.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /properties/allowance ` | See value pair 1 | See value pair 1 |
| ` /properties/clearance/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /properties/allowance `

**0.75.0**

Not present.

**0.76.0**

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
  "description": "A print allowance added to the diameter the hole has without it (`diameter`, the\n`clearance` bolt's ISO 273 size or the `thread`'s drill), negative to drill smaller; kept as\ngiven, so the hole follows its parameters while it keeps its standard. A recess `head` sizes\ngrows by it too; one given keeps its size. Not with `modeled`. Blank text is the same as\nleft out. Default: none."
}
```

#### Value pair 2: ` /properties/clearance/description `

**0.75.0**

```json
"A clearance hole for a metric bolt size, `M1.6` to `M64` (or with its pitch, `M4x0.7`), its\ndiameter from ISO 273 for `fit`. Ignored for the size when `diameter` is given."
```

**0.76.0**

```json
"A clearance hole for a metric bolt size, `M1.6` to `M64` (or with its pitch, `M4x0.7`), its\ndiameter from ISO 273 for `fit`; or a text parameter or words expression that comes to one,\nwhich the hole follows. Ignored for the size when `diameter` is given."
```

Native metadata comparison only; runtime compatibility is not verified.
