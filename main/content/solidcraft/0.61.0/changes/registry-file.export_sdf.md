{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "file.export_sdf — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-file.export_sdf.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export_sdf.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"path: the model folder (made if missing; a `.sdf` ending is dropped); name? (default: the folder's name); static?: bool (default true; false gives the link the bodies' mass and inertia); model_uris?: bool (default false: files named relative to model.sdf; true: model://<name>/<file>); bodies?: [names] (default: every body; quality?: standard|fine|finest; chord?: mm, 0.001 to 1000 (instead of quality: the farthest a facet may stand off a curved face, the same for every body; coarser gives fewer triangles); kinematics?: bool (default false: one link; true: every link and joint of the assembly with its limits and dynamics, an STL per link, no decals; static then defaults to false; not with bodies); expand_linked?: bool (default false; true: the links, joints, joint dynamics and mass overrides of the designs linked components name are read, through the folders you may use, and put in the model, each element named behind its placement path; implies kinematics; motion links are not written, SDFormat 1.9 has none); pose?: current|reference (with kinematics or expand_linked; default current: the links as the design has them now; reference: every joint at its zero moved into its limits; limits are written relative to the pose) → {path, format, name, files, bodies, decals, warnings, links?, joints?, report?}: a Gazebo model folder with model.config, model.sdf, meshes/ with an STL per body and an OBJ quad per shown decal, and textures/ with each decal's image, the visual's PBR albedo map;docs/sdf.md"
```

**0.61.0**

```json
"path: the model folder (made if missing; a `.sdf` ending is dropped); name? (default: the folder's name); static?: bool (default true; false gives the link the bodies' mass and inertia); gravity?: bool (default true; false writes <gravity>false</gravity> on every link, so Gazebo does not pull them down; File > Export SDF Model asks, unticked by default); model_uris?: bool (default false: files named relative to model.sdf; true: model://<name>/<file>); bodies?: [names] (default: every body; quality?: standard|fine|finest; chord?: mm, 0.001 to 1000 (instead of quality: the farthest a facet may stand off a curved face, the same for every body; coarser gives fewer triangles); kinematics?: bool (default false: one link; true, as File > Export SDF Model writes it: a link per placement and every joint of the assembly with its limits and dynamics, each copy of a sub-assembly with joints of its own, one STL per component and each mesh or image written once, each decal on every link of its component; static then defaults to false; not with bodies); expand_linked?: bool (default false; true: the links, joints, joint dynamics and mass overrides of the designs linked components name are read, through the folders you may use, and put in the model, each element named behind its placement path; implies kinematics; motion links are not written, SDFormat 1.9 has none); pose?: current|reference (with kinematics or expand_linked; default current: the links as the design has them now; reference: every joint at its zero moved into its limits; limits are written relative to the pose) → {path, format, name, files, bodies, decals, warnings, links?, joints?, report?}: a Gazebo model folder with model.config, model.sdf, meshes/ with an STL per body and an OBJ quad per shown decal, and textures/ with each decal's image, the visual's PBR albedo map;docs/sdf.md"
```

Native metadata comparison only; runtime compatibility is not verified.
