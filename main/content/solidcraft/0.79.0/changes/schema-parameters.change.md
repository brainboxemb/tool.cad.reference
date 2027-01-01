{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "parameters.change — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-parameters.change.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/parameters.change.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/unit/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/unit/description `

**0.77.0**

```json
"The unit: a unit expressions know (`mm`, `in`, `deg`, `kg`, `mm³`, `m²`…; each is listed in\ndocs/book/src/guide/parameters.md), `\"\"` (no unit) or `text`. Default: the parameter's own,\nor for a new one its value's kind's unit, a length in the design's units."
```

**0.79.0**

```json
"The unit: a unit expressions know (`mm`, `in`, `deg`, `kg`, `mm³`, `m²`…; each is listed in\ndocs/book/src/guide/parameters.md), `\"\"` (no unit) or `text`. Default: the parameter's own,\nor for a new one its value's kind's unit, a length in the design's units. A sketch\ndimension keeps the one given, as a user parameter does. A feature's size has no unit of its\nown: a plain number is read in the one given, and another expression that would change with\nit is refused."
```

Native metadata comparison only; runtime compatibility is not verified.
