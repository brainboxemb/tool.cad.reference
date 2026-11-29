{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "component.metadata.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-component.metadata.set.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/component.metadata.set.md)

[Current command](../commands/component.metadata.set.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/bom_quantity ` | **Not present** | `` {"description": "What one placement means in a bill of materials, as an expression: a number of pieces\n(`4`) or a length (`2.5 m`), above 0. Empty text or null removes it (one piece).", "type": ["string", "null"]} `` |
| ` /properties/material ` | **Not present** | ` {"description": "A static material: what its bill of materials rows say it is made of, in place of its\nbodies' materials (the mass stays). Empty text or null clears it.", "type": ["string", "null"]} ` |
| ` /properties/virtual ` | **Not present** | ` {"description": "A component with no geometry (grease, a label): it can't be the active component or hold\nbodies, sketches or components.", "type": ["boolean", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
