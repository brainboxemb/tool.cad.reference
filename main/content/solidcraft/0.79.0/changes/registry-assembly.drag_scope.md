{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "assembly.drag_scope — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-assembly.drag_scope.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/assembly.drag_scope.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"scope: assembly|subassembly|joint|none → scope. What a left drag on a part does: assembly moves every joint on its chain (the default); subassembly only the joints inside the subassembly it sits in, which stays put; joint only its own joint; none moves no part, and the drag selects with a rectangle. The Navigation Bar's Drag menu; kept by the window for the session; the design doesn't change. A part that no joint, rigid group or ground holds is only dragged in Assemble mode."
```

**0.79.0**

```json
"scope: assembly|subassembly|joint|active|none → scope. What a left drag on a part does: assembly moves every joint on its chain (the default); subassembly only the joints inside the subassembly it sits in, which stays put; joint only its own joint; active, in Assemble mode, what sits directly in the active component, a subassembly there as one group, and nothing outside it; none moves no part, and the drag selects with a rectangle. The Navigation Bar's Drag menu; kept by the window for the session; the design doesn't change. A part that no joint, rigid group or ground holds is only dragged in Assemble mode."
```

Native metadata comparison only; runtime compatibility is not verified.
