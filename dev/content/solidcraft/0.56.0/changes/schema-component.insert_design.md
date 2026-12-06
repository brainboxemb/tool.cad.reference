{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "component.insert_design — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-component.insert_design.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/component.insert_design.md)

[Current command](../commands/component.insert_design.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/parameters ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/parameters `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "additionalProperties": true,
  "description": "Values to build the design with on top of the selected row: its parameter names to\nexpressions (`{\"length\": \"600 mm\"}`; a number is in the design's unit). The link keeps\nthem, so Update Links builds the part with them again. A value outside the limits the\ndesign declares (a range or allowed-values rule) is refused, naming the rule. Not with a\nfile an importer reads.",
  "type": [
    "object",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
