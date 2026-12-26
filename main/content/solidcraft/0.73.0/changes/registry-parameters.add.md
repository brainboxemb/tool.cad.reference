{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parameters.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-parameters.add.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/parameters.add.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "name, expression, unit?: as parameters.change (text: a text parameter, its expression the text), comment?, favorite?: bool" ` | ` "name, expression, value?: another name for expression (read when expression is not given as a number or text), unit?: as parameters.change (text: a text parameter, its expression the text), comment?, favorite?: bool" ` |
| ` ribbon ` | **Not present** | ` [] ` |

Native metadata comparison only; runtime compatibility is not verified.
