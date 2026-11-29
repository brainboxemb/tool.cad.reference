{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "plugin.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-plugin.check.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/plugin.check.md)

[Current command](../commands/plugin.check.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/Entry/properties/file_first ` | **Not present** | ` {"description": "Importers only: File > Open, a drop and the importer's menu entry choose the file first and\nthen show the options, so they can match it. Absent or false shows the options first.", "type": "boolean"} ` |
| ` /$defs/Entry/properties/input_property_order ` | See value pair 2 | See value pair 2 |
| ` /properties/extensions ` | **Not present** | ` {"additionalProperties": true, "description": "Optional metadata reserved for future hosts; never grants permissions.", "type": "object"} ` |
| ` /properties/granted_capabilities ` | **Not present** | ` {"description": "Required capabilities and the optional capabilities this host supports; grants no permissions.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/min_host_version ` | **Not present** | ` {"description": "Oldest SolidCraft version it supports, when declared.", "type": ["string", "null"]} ` |
| ` /properties/optional_capabilities ` | **Not present** | `` {"description": "Capabilities it uses when available, as `name@major.minor`.", "items": {"type": "string"}, "type": "array"} `` |

#### Value pair 2: ` /$defs/Entry/properties/input_property_order `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "additionalProperties": {
    "items": {
      "type": "string"
    },
    "type": "array"
  },
  "description": "Property names in declaration order, keyed by the object schema's JSON Pointer (the\nempty string for the root). Host metadata keeps that order across entry round trips;\nordinary JSON maps remain sorted. Missing keys use the dialog's usual field order.",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
