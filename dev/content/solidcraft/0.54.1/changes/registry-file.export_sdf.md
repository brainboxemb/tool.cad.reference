{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "file.export_sdf — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-file.export_sdf.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/file.export_sdf.md)

[Current command](../commands/file.export_sdf.md)

## Registry fields

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.53.0**

```json
"path: the model folder (made if missing; a `.sdf` ending is dropped); name? (default: the folder's name); static?: bool (default true; false gives the link the bodies' mass and inertia); model_uris?: bool (default false: files named relative to model.sdf; true: model://<name>/<file>); bodies?: [names] (default: every body); quality?: standard|fine|finest; chord?: mm, 0.001 to 1000 (instead of quality: the farthest a facet may stand off a curved face, the same for every body; coarser gives fewer triangles); → {path, format, name, files, bodies, decals, warnings}: a Gazebo model folder with model.config, model.sdf, an STL per body and each shown decal's image on a textured COLLADA quad, the image also the visual's PBR albedo map; docs/sdf.md"
```

**0.54.1**

```json
"path: the model folder (made if missing; a `.sdf` ending is dropped); name? (default: the folder's name); static?: bool (default true; false gives the link the bodies' mass and inertia); model_uris?: bool (default false: files named relative to model.sdf; true: model://<name>/<file>); bodies?: [names] (default: every body; quality?: standard|fine|finest; chord?: mm, 0.001 to 1000 (instead of quality: the farthest a facet may stand off a curved face, the same for every body; coarser gives fewer triangles); kinematics?: bool (default false: one link; true: every link and joint of the assembly with its limits and dynamics, an STL per link, no decals; static then defaults to false; not with bodies); expand_linked?: bool (default false; true: the links, joints, joint dynamics and mass overrides of the designs linked components name are read, through the folders you may use, and put in the model, each element named behind its placement path; implies kinematics; motion links are not written, SDFormat 1.9 has none); pose?: current|reference (with kinematics or expand_linked; default current: the links as the design has them now; reference: every joint at its zero moved into its limits; limits are written relative to the pose) → {path, format, name, files, bodies, decals, warnings, links?, joints?, report?}: a Gazebo model folder with model.config, model.sdf, an STL per body and each shown decal's image on a textured COLLADA quad, the image also the visual's PBR albedo map; docs/sdf.md"
```

Native metadata comparison only; runtime compatibility is not verified.
