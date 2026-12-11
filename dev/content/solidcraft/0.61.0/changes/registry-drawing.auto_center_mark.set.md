{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.auto_center_mark.set — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-drawing.auto_center_mark.set.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Previous command](../../0.57.0/commands/drawing.auto_center_mark.set.md)

[Current command](../commands/drawing.auto_center_mark.set.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"view: id; enabled: bool. Disabling removes the rule and its exclusions; one undo step. Enabling is refused on a view that draws another configuration or position (not supported yet); disabling is always allowed. With the rule on, the view also draws a chain-dashed bolt circle through each body's holes that lie evenly round one circle (three to 64 of them, of any sizes); it stays while any of its holes keeps its mark. The answer is inspect's."
```

**0.61.0**

```json
"view: id; enabled: bool. Disabling removes the rule and its exclusions; one undo step. Enabling is refused on a view that draws another configuration or position (not supported yet); disabling is always allowed. With the rule on, the view also draws a chain-dashed centre line along the axis of each round feature it sees from the side (a body's cylinder and cone faces on one axis, more than half a turn round it: one line over a stepped shaft or a counterbored hole), 2 mm past each end, which a rim's exclusion drops; and a chain-dashed bolt circle through each body's holes that lie evenly round one circle (three to 64 of them, of any sizes); it stays while any of its holes keeps its mark. The answer is inspect's."
```

Native metadata comparison only; runtime compatibility is not verified.
