{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "component.from_bodies — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-component.from_bodies.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.from_bodies.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Components", "in_menu": false, "label": "From Bodies", "tab": "Assemble"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"bodies: [names] → one new component per body, named after it"
```

**0.73.0**

```json
"bodies: [names] → one new component per body in the active component, named after it; a Body Transfer feature moves each body into its component and keeps it where it is in the world. All or none, in one undo step; refused while the timeline is rolled back → components: [{component, body, feature}] in the order of bodies"
```

Native metadata comparison only; runtime compatibility is not verified.
