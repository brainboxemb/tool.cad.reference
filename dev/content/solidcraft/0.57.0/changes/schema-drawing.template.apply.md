{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "drawing.template.apply — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-drawing.template.apply.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/drawing.template.apply.md)

[Current command](../commands/drawing.template.apply.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/template/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/template/description `

**0.56.0**

```json
"A built-in's name, as `drawing.template.list` lists it, or a .json or .scdwg template file\n(`drawing.template.save`). Its sheet in each sheet's place is applied, its last for the\nsheets past its own."
```

**0.57.0**

```json
"A built-in's name, as `drawing.template.list` lists it, or a .scdwgt template file\n(`drawing.template.save`; a .scdwg drawing file or a .json template file is read too). Its sheet in each sheet's place is applied, its last for the\nsheets past its own."
```

Native metadata comparison only; runtime compatibility is not verified.
