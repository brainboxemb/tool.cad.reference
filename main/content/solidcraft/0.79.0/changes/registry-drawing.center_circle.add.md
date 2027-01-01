{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.center_circle.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.center_circle.add.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.center_circle.add.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"view: saved view id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); holes: 3 to 1024 rim edge picks, each a circle seen face-on; overshoot_mm: how far each radial line runs past its hole on paper. The hole centres must lie on one circle within the bodies' tolerance: never a best fit. The view must draw the parts and show the assembled design. One undo step."
```

**0.79.0**

```json
"view: saved view id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); holes: 3 to 1024 rim edge picks, each a circle seen face-on; overshoot_mm: how far each radial line runs past its hole on paper; from_centre: true starts each radial line at the circle's centre, out through its hole (default false: across the hole alone). The hole centres must lie on one circle within the bodies' tolerance: never a best fit. The view must draw the parts and show the assembled design. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
