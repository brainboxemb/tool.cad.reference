{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "component.save_part — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-component.save_part.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/component.save_part.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "component.save_part",
  "label": "Save as Part File",
  "panel": "",
  "params": "component: id or name of a component that is not linked; path?: the part file to write (default: the component's name with .scprt, in the design's folder; any design file name, .scprt as a rule) → its history, sketches, the parameters it uses, its materials and looks, its subcomponents and their joints move to that file, and the component links it at the same placement, so joints and references to its faces and edges keep working (a Linked design). One undo step; the file written stays. Returns as component.extract",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
