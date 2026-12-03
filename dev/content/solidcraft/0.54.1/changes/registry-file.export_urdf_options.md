{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "file.export_urdf_options — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-file.export_urdf_options.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/file.export_urdf_options.md)

[Current command](../commands/file.export_urdf_options.md)

## Registry fields

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.53.0**

```json
"path; mesh_prefix? (before each mesh file name); place_meshes? (default false: the meshes next to the .urdf; true: where mesh_prefix points, its folder made); effort? (default 1000), velocity? (default 10): for joints with none saved; quality?: standard|fine|finest (default standard: the link meshes, as file.export_stl); chord?: mm, 0.001 to 1000 (instead of quality: the farthest a facet may stand off a curved face, the same for every body; coarser gives fewer triangles); mimic? (default false; true: motion links as <mimic>); images?: bool (default false) → {path, format, files, links, joints, warnings}: the whole assembly as a robot, with STL meshes written next to it, or where mesh_prefix points with place_meshes; called from a script or MCP it exports as file.export_urdf does; in the app it opens the export's options (mesh prefix, limits, mimic, where the meshes go) first; docs/urdf.md"
```

**0.54.1**

```json
"path; mesh_prefix? (before each mesh file name); place_meshes? (default false: the meshes next to the .urdf; true: where mesh_prefix points, its folder made); effort? (default 1000), velocity? (default 10): for joints with none saved; quality?: standard|fine|finest (default standard: the link meshes, as file.export_stl); chord?: mm, 0.001 to 1000 (instead of quality: the farthest a facet may stand off a curved face, the same for every body; coarser gives fewer triangles); mimic? (default false; true: motion links as <mimic>); images?: bool (default false); expand_linked?: bool (default false: each linked component is one welded link; true: the links, joints, <mimic> links, joint dynamics and mass overrides of the designs linked components name are read, through the folders you may use, and put in the robot, each element named behind its placement path such as Arm_Elbow; a design that cannot be read, links back to one being expanded or is nested more than 8 levels deep stays one welded link, with its reason in report); pose?: current|reference (default current; a URDF has no starting pose, its joints are at their zero, so both give the same file) → {path, format, files, links, joints, warnings, report?: {expanded, skipped, welded} (with expand_linked or pose)}: the whole assembly as a robot, with STL meshes written next to it, or where mesh_prefix points with place_meshes; called from a script or MCP it exports as file.export_urdf does; in the app it opens the export's options (mesh prefix, limits, mimic, where the meshes go) first; docs/urdf.md"
```

Native metadata comparison only; runtime compatibility is not verified.
