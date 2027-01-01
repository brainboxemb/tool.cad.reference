{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "solid.convert_blend — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-solid.convert_blend.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.convert_blend.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"feature: id|name, target?: fillet|chamfer (default: the opposite blend type) → feature, name, from, to, recomputed, restored, failing?: converts a Fillet to a Chamfer or a Chamfer to a Fillet in place on the timeline, keeping its position, id, name, edges, body, tangent_chain and size expression(s); refuses features that do not map one-to-one"
```

**0.79.0**

```json
"feature: id|name, target?: fillet|chamfer (default: the opposite blend type) → feature, name, from, to, recomputed, restored, failing?, failing_joints?: converts a Fillet to a Chamfer or a Chamfer to a Fillet in place on the timeline, keeping its position, id, name, edges, body, tangent_chain and size expression(s); refuses features that do not map one-to-one"
```

Native metadata comparison only; runtime compatibility is not verified.
