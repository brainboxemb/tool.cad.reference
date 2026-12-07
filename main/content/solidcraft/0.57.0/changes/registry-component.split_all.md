{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "component.split_all — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-component.split_all.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/component.split_all.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "component.split_all",
  "label": "Split into Part Files",
  "panel": "",
  "params": "folder?: where the part files go (default: the design's folder); overwrite?: bool (default false: refused, with nothing written, when a part file is already there) → every component at the top of the design that is not linked becomes a part file named after it (.scprt) and a link to it, as component.save_part makes each, as one undo step; parts: [{component, name, path}], kept: [{component, name, why}] (the components that can't go, with the reason), assembly: the .scasm file to save this design as with file.save_as, so the split design is a Linked design, warnings",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
