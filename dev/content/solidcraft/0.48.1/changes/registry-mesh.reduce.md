{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "mesh.reduce — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-mesh.reduce.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/mesh.reduce.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "mesh_reduce",
  "id": "mesh.reduce",
  "label": "Reduce Mesh",
  "panel": "",
  "params": "body?: mesh body name (default: selected body); exactly one of triangle_count: positive integer or percentage: retained percent strictly between 0 and 100; name?: feature name. Creates a separate mesh in the source component, preserving the original. Reports actual triangle count and warns when the target cannot be reached.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
