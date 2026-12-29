{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.line3d — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-sketch.line3d.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.line3d.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/DrawIds ` | See value pair 1 | See value pair 1 |
| ` /properties/ids ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/DrawIds `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "anyOf": [
    {
      "type": "string"
    },
    {
      "items": {
        "type": "string"
      },
      "maxItems": 10000,
      "type": "array"
    }
  ],
  "description": "Ids for the lines, in order: the first for the first segment and so on. One id is a list of one. Segments past the end of the list get an id of the sketch's own. An id may not hold `|`, `,`, `~`, `#` or `]`."
}
```

#### Value pair 2: ` /properties/ids `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/DrawIds"
    },
    {
      "type": "null"
    }
  ],
  "description": "One name or a list in segment order, at most one per segment. The sketch names the rest.\nEach name must be unique in the sketch and fit in 512 UTF-8 bytes. As well as the 2D\nrestrictions, 3D names exclude whitespace and the reference separators `.`, `:` and `@`."
}
```

Native metadata comparison only; runtime compatibility is not verified.
