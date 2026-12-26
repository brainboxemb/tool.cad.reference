{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "component.save_part — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-component.save_part.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.save_part.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"component: id or name of a component that is not linked; path?: the part file to write (default: the component's name with .scprt, in the design's folder; any design file name, .scprt as a rule) → its history, sketches, the parameters it uses, its materials and looks, its subcomponents and their joints move to that file, and the component links it at the same placement, so joints and references to its faces and edges keep working (a Linked design). One undo step; the file written stays. Returns as component.extract"
```

**0.73.0**

```json
"component: id or name of a component that is not linked; path?: the part file to write (default: the component's name with .scprt, in the design's folder, refused when that file is already there; any design file name, .scprt as a rule) → its history, sketches, the parameters it uses, its materials and looks, its subcomponents and their joints move to that file, and the component links it at the same placement, so joints and references to its faces and edges keep working (a Linked design). One undo step; the file written stays. Returns as component.extract"
```

Native metadata comparison only; runtime compatibility is not verified.
