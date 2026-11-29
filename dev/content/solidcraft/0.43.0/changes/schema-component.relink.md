{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "component.relink — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-component.relink.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/component.relink.md)

[Current command](../commands/component.relink.md)

## Input: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /$defs/RowRef ` | **Not present** | `` {"anyOf": [{"type": "string"}, {"minimum": 0, "type": "integer"}], "description": "A configuration row: its name, or its id as `config.table` lists it."} `` |
| ` /properties/configuration ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/configuration `

**0.42.0**

Not present.

**0.43.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/RowRef"
    },
    {
      "type": "null"
    }
  ],
  "description": "Source configuration row, by name or stable id. Omitted preserves the selection for\nthe same source file; a different file follows its saved state. Null clears the selection."
}
```

Native metadata comparison only; runtime compatibility is not verified.
