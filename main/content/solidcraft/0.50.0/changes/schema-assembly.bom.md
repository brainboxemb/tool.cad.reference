{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "assembly.bom — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-assembly.bom.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/assembly.bom.md)

[Current command](../commands/assembly.bom.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/BomRow/properties/finish ` | **Not present** | `` {"description": "The part's finish: its finish property, else a free property named `finish`; empty when it\nhas none.", "type": "string"} `` |
| ` /$defs/BomRow/required ` | ` ["item", "part_number", "description", "revision", "bom_type", "count", "definition", "material"] ` | ` ["item", "part_number", "description", "revision", "bom_type", "count", "definition", "material", "finish"] ` |

Native metadata comparison only; runtime compatibility is not verified.
