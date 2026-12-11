{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "form.prototype.set_surface_vertices — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-form.prototype.set_surface_vertices.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Previous command](../../0.57.0/commands/form.prototype.set_surface_vertices.md)

[Current command](../commands/form.prototype.set_surface_vertices.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/make_symmetric ` | **Not present** | ` {"description": "What Make Symmetric did: groups (mirrored pairs), fixed (points on the plane), moved,\nlargest_move, mismatched, deviation."} ` |
| ` /properties/repair ` | **Not present** | ` {"description": "Retained authoring data whose external support needs explicit reattachment (null when\nthere is none).", "type": ["string", "null"]} ` |
| ` /properties/symmetry/description ` | **Not present** | ` "The Form's own mirror plane through its origin (0 YZ, 1 XZ, 2 XY); null with symmetry off,\nbut also with a mirror about another plane, an offset one included." ` |
| ` /properties/symmetry_plane ` | **Not present** | ` {"description": "The mirror plane whenever the Form is mirrored: {origin, normal} in mm in the editor's\nframe."} ` |

Native metadata comparison only; runtime compatibility is not verified.
