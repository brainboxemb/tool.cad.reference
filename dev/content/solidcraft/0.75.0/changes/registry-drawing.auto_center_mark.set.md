{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.auto_center_mark.set — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.auto_center_mark.set.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.auto_center_mark.set.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); enabled: bool. Disabling removes the rule and its exclusions; one undo step. Enabling is refused on a view that draws another configuration or position (not supported yet); disabling is always allowed. With the rule on, the view also draws a chain-dashed centre line along the axis of each round feature it sees from the side (a body's cylinder and cone faces on one axis, more than half a turn round it: one line over a stepped shaft or a counterbored hole), 2 mm past each end, which a rim's exclusion drops; and a chain-dashed bolt circle through each body's holes that lie evenly round one circle (three to 64 of them, of any sizes); it stays while any of its holes keeps its mark. The answer is inspect's."
```

**0.75.0**

```json
"view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); enabled: bool. Disabling removes the rule and its exclusions; one undo step. Enabling is refused on a view that draws another configuration or position (not supported yet); disabling is always allowed. With the rule on, the view also draws a chain-dashed centre line along the axis of each round feature it sees from the side (a body's cylinder and cone faces on one axis, more than half a turn round it: one line over a stepped shaft or a counterbored hole), the drawing's centre style's extension past each end (2 mm unless drawing.center_style.set sets another), which a rim's exclusion drops; and a chain-dashed bolt circle through each body's holes that lie evenly round one circle (three to 64 of them, of any sizes); it stays while any of its holes' marks isn't hidden. kinds?: {holes?, rounds?, axes?, bolt_circles?, patterns? (off unless set: a chain-dashed centre line through each row and column of a body's holes laid out as a full rectangular grid, or along a row of three or more evenly spaced, drawn while any of its holes' marks isn't hidden): bool; min_radius_mm?, max_radius_mm? (0: no upper limit): model mm; min_arc_deg? (360: whole circles only; less also marks the centres of arcs that aren't a hole's, a fillet's quarter at 90)}: the view's own kinds, those left out kept from what it follows now; inherit?: true drops them, so it follows its nearest parent's, then the drawing's (drawing.auto_center_mark.defaults). Both need enabled true and aren't given together. The answer is inspect's."
```

Native metadata comparison only; runtime compatibility is not verified.
