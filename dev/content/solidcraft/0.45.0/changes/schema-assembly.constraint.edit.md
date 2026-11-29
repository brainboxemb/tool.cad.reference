{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "assembly.constraint.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-assembly.constraint.edit.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/assembly.constraint.edit.md)

[Current command](../commands/assembly.constraint.edit.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/name/description ` | ` "The constraint's new name." ` | ` "The constraint's new name, at most 128 characters once surrounding spaces are cut (the\nconstraint's own name is taken whatever its length). Blank text changes nothing." ` |

Native metadata comparison only; runtime compatibility is not verified.
