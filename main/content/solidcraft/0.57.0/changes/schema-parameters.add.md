{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "parameters.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-parameters.add.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/parameters.add.md)

[Current command](../commands/parameters.add.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/unit/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/unit/description `

**0.56.0**

```json
"The unit: a unit expressions know (`mm`, `in`, `deg`, `kg`, `mm³`, `m²`…; each is listed in\ndocs/book/src/guide/parameters.md), `\"\"` (no unit) or `text` (a text parameter, whose\nexpression is its text). Default: the expression's own unit, a length in the design's units."
```

**0.57.0**

```json
"The unit: a unit expressions know (`mm`, `in`, `deg`, `kg`, `mm³`, `m²`…; each is listed in\ndocs/book/src/guide/parameters.md), `\"\"` (no unit) or `text` (a text parameter, whose\nexpression is its text, or a words expression it is built from, such as\n`'STRIP-' + number(k, 0)`). Default: the expression's own unit, a length in the design's units."
```

Native metadata comparison only; runtime compatibility is not verified.
