{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "file.save_mesh — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-file.save_mesh.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.save_mesh.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/FlatFacesParam ` | See value pair 1 | See value pair 1 |
| ` /properties/flat_faces ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FlatFacesParam"}, {"type": "null"}], "description": "How the faces on a plane are meshed: shaped (as every curved face) or compact (from the\nface's boundary alone; a box is 12 triangles). Default: shaped."} ` |

#### Value pair 1: ` /$defs/FlatFacesParam `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "How a mesh export meshes the faces that lie on a plane (#24520).",
  "oneOf": [
    {
      "const": "shaped",
      "description": "As every curved face: points a set side apart, shaped to a smallest angle of 25 degrees.",
      "type": "string"
    },
    {
      "const": "compact",
      "description": "From the face's boundary alone, as few triangles as it allows: a box is 12. Curved faces\nare meshed as with `shaped`, and the mesh stays closed.",
      "type": "string"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
