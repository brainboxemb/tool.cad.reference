{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "component.delete — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-component.delete.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.delete.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"component: deletes it, its subcomponents, occurrences and features"
```

**0.73.0**

```json
"component: deletes it, its subcomponents, their placements and features, the joints and motion records on those placements, and the components' images and decals; a part that a component outside it still places stays. Timeline folders it empties go too, and the design becomes active when the active component went. Refused for the design itself, for a component a linked design keeps, and for one that supplies a body transfer recorded outside it → deleted: component ids, features: feature ids"
```

Native metadata comparison only; runtime compatibility is not verified.
