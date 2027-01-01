{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "view.normal_to — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-view.normal_to.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.normal_to.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"camera?: Camera (default: current session camera or home view) → camera; look along a straight edge or normal to a planar edge, flat face, cut face of a section, plane, finished sketch curve or profile; use the first supported pick and aim at the circle center for rims and arcs; section?: a plane's id in the Section Analysis, hidden or not, or a saved section's name (its first plane), faced from its open side instead of the selection and centered on what it cuts (`cuts`: whether it cuts a visible body; if not, the view keeps looking where it did); repeat while aligned to flip the side; preserves scale and projection"
```

**0.79.0**

```json
"camera?: Camera (default: current session camera or home view) → camera; look along a straight edge or normal to a planar edge, flat face, cut face of a section, plane, finished sketch curve or profile; use the first supported pick and aim at the circle center for rims and arcs; a flat face or straight edge picked right after it sets the top of the view: the face's outward normal or the edge's direction points up on the screen, on both sides (ignored when it runs along the view); section?: a plane's id in the Section Analysis, hidden or not, or a saved section's name (its first plane), faced from its open side instead of the selection and centered on what it cuts (`cuts`: whether it cuts a visible body; if not, the view keeps looking where it did); repeat while aligned to flip the side; preserves scale and projection"
```

Native metadata comparison only; runtime compatibility is not verified.
