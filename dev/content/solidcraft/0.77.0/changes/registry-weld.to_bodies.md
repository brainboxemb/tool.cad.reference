{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "weld.to_bodies — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/registry-weld.to_bodies.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/weld.to_bodies.md)

## Registry fields

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.76.0**

```json
"ids?: weld identities (else every weld) → converted: [{weld, feature, body}], a base feature per bead holding a copy of it, an ordinary body that does not follow the weld or its parts; skipped: [{id, name, why}]. The welds stay, their own beads not drawn while the bodies are there. One undo step; refused when none can be converted"
```

**0.77.0**

```json
"ids?: weld identities (else every weld) → converted: [{weld, feature, body, material?}], a base feature per bead holding a copy of it, an ordinary body that does not follow the weld or its parts; material: a design material of the weld's density now, left out for a weld with no density, whose bodies are given no material; skipped: [{id, name, why}]. The welds stay, their own beads not drawn while the bodies are there. One undo step; refused when none can be converted"
```

Native metadata comparison only; runtime compatibility is not verified.
