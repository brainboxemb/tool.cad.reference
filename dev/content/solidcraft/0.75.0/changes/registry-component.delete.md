{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "component.delete — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-component.delete.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.delete.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"component: deletes it, its subcomponents, their placements and features, the joints and motion records on those placements, and the components' images and decals; a part that a component outside it still places stays. Timeline folders it empties go too, and the design becomes active when the active component went. Refused for the design itself, for a component a linked design keeps, and for one that supplies a body transfer recorded outside it → deleted: component ids, features: feature ids"
```

**0.75.0**

```json
"component: id or name, or components: [ids or names] (deleted together: the design is computed once, not once for each); deletes it, its subcomponents, their placements and features, the joints and motion records on those placements, and the components' images and decals; a part that a component outside it still places stays. Timeline folders it empties go too, and the design becomes active when the active component went. Refused for the design itself, for a component a linked design keeps, and for one that supplies a body transfer recorded outside it → deleted: component ids, features: feature ids"
```

Native metadata comparison only; runtime compatibility is not verified.
