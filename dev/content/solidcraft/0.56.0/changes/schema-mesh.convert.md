{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "mesh.convert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-mesh.convert.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/mesh.convert.md)

[Current command](../commands/mesh.convert.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/MeshConvertMethodParam ` | See value pair 1 | See value pair 1 |
| ` /properties/method ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/MeshConvertMethodParam"}, {"type": "null"}], "description": "How the faces are found. Default: `standard`."} `` |
| ` /properties/repair ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/MeshConvertMethodParam `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "How Convert Mesh finds the mesh's faces.",
  "oneOf": [
    {
      "const": "standard",
      "description": "Planes and cylinders where the kernel can certify them (straight-extrusion parts and\nplanar shoulders), else the faceted solid the triangles describe.",
      "type": "string"
    },
    {
      "const": "reconstruct",
      "description": "Paint the mesh into face groups, fit each a plane, cylinder, cone, sphere or torus within\n`tolerance` (kept between 1e-5 and 1e-2 of the mesh's diagonal), and rebuild the solid on\nthose surfaces; a face no primitive holds stays planar facets. One closed body only.",
      "type": "string"
    }
  ]
}
```

#### Value pair 3: ` /properties/repair `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "default": null,
  "description": "Repair the mesh first, without moving it: corners a hair apart made one, doubled facets and\nfins taken out, faces that meet part way along an edge split there, edges of more than two\ntriangles left with two, every sheet turned outward, holes filled over their own corners,\nloose debris taken out. A mesh the repair cannot close is refused, with the edges left.\nDefault: false, the mesh as it is.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/note ` | **Not present** | ` {"description": "An informational message when a hole's start moved to the first face.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
