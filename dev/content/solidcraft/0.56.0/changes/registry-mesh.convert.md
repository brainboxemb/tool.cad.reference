{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "mesh.convert — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-mesh.convert.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/mesh.convert.md)

[Current command](../commands/mesh.convert.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"body?: mesh body name (default: the selected mesh body); tolerance?: length expression (default 0.05 mm): rebuild a closed mesh as an editable solid — supported straight-extrusion parts and planar shoulders as planar and cylindrical faces, other closed meshes as the faceted solid their triangles describe — with a parametric timeline feature in the mesh body's owning component (the active component must be that component or an ancestor; otherwise activate the named component first); the active component is unchanged; for meshes over the conversion triangle limit, run Reduce Mesh (mesh.reduce) on the source and convert the reduced copy; name?"
```

**0.56.0**

```json
"body?: mesh body name (default: the selected mesh body); tolerance?: length expression (default 0.05 mm); method?: standard (default) or reconstruct (the mesh painted into faces, each fitted a plane, cylinder, cone, sphere or torus; others stay facets); repair?: bool (default false: repair the mesh first without moving it, filling holes over their own corners, putting doubled, flipped and stray facets right and leaving edges of more than two triangles with two; refused, naming the edges left, when it cannot close the mesh, before either method): rebuild a closed mesh as an editable solid — supported straight-extrusion parts and planar shoulders as planar and cylindrical faces, other closed meshes as the faceted solid their triangles describe — with a parametric timeline feature in the mesh body's owning component (the active component must be that component or an ancestor; otherwise activate the named component first); the active component is unchanged; for meshes over the conversion triangle limit, run Reduce Mesh (mesh.reduce) on the source and convert the reduced copy; name?"
```

Native metadata comparison only; runtime compatibility is not verified.
