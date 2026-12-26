{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.pick — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-view.pick.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.pick.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"rays: [{origin: [x,y,z], dir: [x,y,z]}] (at most 1024); all?: bool (every body and point cloud each ray meets, nearest first); bodies?: [names] (only these of the shown bodies; default every shown body; a name that is no body is refused; [] meets no body; the running app takes it too); clouds?: bool (pick visible point-cloud points too; default: only when cloud_radius or point_px is given), cloud_radius?: mm (default 1.0, 0 disables point-cloud picks on rays), sketch?: id (each point-cloud hit also gets sketch_point [x, y], where it projects straight onto that sketch's plane, and off_plane mm) → frame: \"rays\", hits: one per ray, null where it meets nothing, else for a body {pixel (the ray, echoed as the app echoes it), body, face, point, normal, depth} with edge or vertex (record index) where the ray passes through one and occurrence, occurrence_name, component for a placed part's body, or for a point cloud {pixel, body: null, face: null, cloud, cloud_name, point_index, point, depth, distance_mm}; warnings?: [string] (bodies skipped when ray casting fails on them; without all, a body behind a ray's nearest hit is not tried, so its failure does not warn); decided on exact geometry, the same answer headless as with the app. pixels, frame, width, height, edges, edge_px, point_px, include_ghosted: answered only by the running app"
```

**0.73.0**

```json
"rays: [{origin: [x,y,z], dir: [x,y,z]}] (at most 1024); all?: bool (every body and point cloud each ray meets, nearest first); bodies?: [names] (only these of the shown bodies; default every shown body; a name that is no body is refused; [] meets no body; the running app takes it too); clouds?: bool (pick visible point-cloud points too; default: only when cloud_radius or point_px is given), cloud_radius?: mm (default 1.0, 0 disables point-cloud picks on rays), sketch?: id (each point-cloud hit also gets sketch_point [x, y], where it projects straight onto that sketch's plane, and off_plane mm) → frame: \"rays\", hits: one per ray, null where it meets nothing, else for a body {pixel (the ray, echoed as the app echoes it), body, face, point, normal, depth} with edge or vertex (record index) where the ray passes through one and occurrence, occurrence_name, component for a placed part's body, or for a section's cut face {pixel, body, face: null, section_cap: true, section_plane: the plane's id, point, normal: the plane's, depth} (under a Section Analysis a ray passes over what the section cuts away, as the viewport draws it), or for a point cloud {pixel, body: null, face: null, cloud, cloud_name, point_index, point, depth, distance_mm}; warnings?: [string] (bodies skipped when ray casting fails on them; without all, a body behind a ray's nearest hit is not tried, so its failure does not warn); decided on exact geometry, the same answer headless as with the app. pixels, frame, width, height, edges, edge_px, point_px, include_ghosted: answered only by the running app"
```

Native metadata comparison only; runtime compatibility is not verified.
