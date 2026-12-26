{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "component.split_all — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-component.split_all.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.split_all.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"folder?: where the part files go (default: the design's folder); overwrite?: bool (default false: refused, with nothing written, when a part file is already there) → every component at the top of the design that is not linked becomes a part file named after it (.scprt) and a link to it, as component.save_part makes each, as one undo step; parts: [{component, name, path}], kept: [{component, name, why}] (the components that can't go, with the reason), assembly: the .scasm file to save this design as with file.save_as, so the split design is a Linked design, warnings"
```

**0.73.0**

```json
"folder?: where the part files go (default: the design's folder); overwrite?: bool (default false: refused, with nothing written, when a part file is already there; the design's own file and a file it links are never written over, that part gets a ` (2)` name) → every component at the top of the design that is not linked becomes a part file named after it (.scprt) and a link to it, as component.save_part makes each, as one undo step; parts: [{component, name, path}], kept: [{component, name, why}] (the components that can't go, with the reason), assembly: the .scasm file to save this design as with file.save_as, so the split design is a Linked design, warnings"
```

Native metadata comparison only; runtime compatibility is not verified.
