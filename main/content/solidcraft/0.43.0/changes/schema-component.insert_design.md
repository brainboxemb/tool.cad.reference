{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "component.insert_design — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-component.insert_design.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/component.insert_design.md)

[Current command](../commands/component.insert_design.md)

## Input: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /$defs/RowRef ` | **Not present** | `` {"anyOf": [{"type": "string"}, {"minimum": 0, "type": "integer"}], "description": "A configuration row: its name, or its id as `config.table` lists it."} `` |
| ` /properties/configuration ` | See value pair 2 | See value pair 2 |
| ` /properties/reuse/description ` | ` "Reuse an existing link to the same file when there is one, placing another occurrence of\nit. Default: false." ` | ` "Reuse an existing link to the same file and configuration when there is one, placing\nanother occurrence of it. Default: false." ` |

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
  "description": "Source configuration row, by name or stable id. Omitted or null follows the source's\nsaved state. The link stores the resolved id, so renaming the row keeps the selection."
}
```

Native metadata comparison only; runtime compatibility is not verified.
