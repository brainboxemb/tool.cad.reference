{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "document.units — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-document.units.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/document.units.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/warning ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/warning `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "The lengths of features, each with its feature's name, that read otherwise in the new unit and that the old one\ncould not be written into (`round(w)`), so their size may have changed; and the sketches with an equation curve\nwhose plain numbers follow the unit. Absent when there is none.",
  "type": [
    "string",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
