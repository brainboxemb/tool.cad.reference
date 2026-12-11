{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "component.mirror — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-component.mirror.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/component.mirror.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "mirror",
  "id": "component.mirror",
  "label": "Mirror Components",
  "panel": "",
  "params": "components: [component or occurrence names]; plane: XY|XZ|YZ|construction plane|{origin, normal}; as?: instance (default: the same part, for a part symmetric about one of its own mid-planes) | opposite_hand (a new `<name> (mirror)` part, the exact mirror image); symmetry?: auto|X|Y|Z (the part's own mid-plane); follow?: bool (default true: follows the source and the plane). Joints are not copied",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
