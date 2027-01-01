{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "component.from_bodies — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-component.from_bodies.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.from_bodies.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"bodies: [names] → one new component per body in the active component, named after it; a Body Transfer feature moves each body into its component and keeps it where it is in the world. All or none, in one undo step; refused while the timeline is rolled back → components: [{component, body, feature}] in the order of bodies"
```

**0.79.0**

```json
"bodies: [names], history?: bool (default false) → one new component per body in the active component, named after it; a Body Transfer feature moves each body into its component and keeps it where it is in the world. With `history`, the features that built the body, and the sketches and construction geometry only they use, move into its component instead; a body whose history something else depends on moves as without it, and `notices` says why. All or none, in one undo step; refused while the timeline is rolled back → components: [{component, body, feature?, history?: [names]}] in the order of bodies, notices?"
```

Native metadata comparison only; runtime compatibility is not verified.
