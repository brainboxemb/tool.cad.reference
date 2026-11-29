{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "view.pick — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-view.pick.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/view.pick.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "view.pick",
  "label": "Pick by Ray",
  "panel": "",
  "params": "rays: [{origin: [x,y,z], dir: [x,y,z]}] (at most 1024); all?: bool (every body each ray meets, nearest first) → frame: \"rays\", hits: one per ray, null where it meets nothing, else {pixel (the ray, echoed as the app echoes it), body, face, point, normal, depth} with edge or vertex (record index) where the ray passes through one and occurrence, occurrence_name, component for a placed part's body; decided on the exact faces, the same answer headless as with the app. pixels, frame, width, height, edges, edge_px, include_ghosted: answered only by the running app",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
