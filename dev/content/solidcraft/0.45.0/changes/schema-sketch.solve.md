{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.solve — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.solve.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.solve.md)

[Current command](../commands/sketch.solve.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/planar_dof ` | **Not present** | ` {"description": "The planar sketch's own degrees of freedom, its drawn 3D curves' left out (#10608).", "format": "uint", "minimum": 0, "type": "integer"} ` |
| ` /properties/wires_solve ` | **Not present** | `` {"additionalProperties": true, "description": "The 3D constraints' solve (#10608): `{ok, dof, failing, ...}`, or null for a sketch with no\ndrawn 3D curves. Its freedoms are counted in `dof`.", "type": ["object", "null"]} `` |
| ` /required ` | ` ["status", "dof", "failing", "profiles"] ` | ` ["status", "dof", "planar_dof", "failing", "wires_solve", "profiles"] ` |

Native metadata comparison only; runtime compatibility is not verified.
