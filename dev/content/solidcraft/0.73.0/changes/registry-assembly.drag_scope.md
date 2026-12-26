{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "assembly.drag_scope — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-assembly.drag_scope.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.drag_scope.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "drag_scope_assembly",
  "id": "assembly.drag_scope",
  "label": "Drag Scope",
  "panel": "",
  "params": "scope: assembly|subassembly|joint|none → scope. What a left drag on a part does, in any workspace: assembly moves every joint on its chain (the default); subassembly only the joints inside the subassembly it sits in, which stays put; joint only its own joint; none moves no part, and the drag selects with a rectangle. The Navigation Bar's Drag menu; kept by the window for the session; the design doesn't change.",
  "ribbon": [
    {
      "group": "Drag",
      "in_menu": false,
      "label": "Drag",
      "tab": "Assemble Mode"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
