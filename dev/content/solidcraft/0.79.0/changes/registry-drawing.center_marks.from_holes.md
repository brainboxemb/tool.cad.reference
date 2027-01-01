{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.center_marks.from_holes — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.center_marks.from_holes.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.center_marks.from_holes.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"view: saved view id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); holes: 1 to 1024 face-on rim picks (one or two picks may also be open model arcs seen obliquely); overshoot_mm: on paper, how far each centre mark and radial line runs past its hole's rim, and a centre line past each hole's centre (its mark's arm already reaches past the rim) → made (mark, line or circle) and the new ids. One hole makes a centre mark; two make a mark on each and a centre line between them; three or more make a pitch circle, as drawing.center_circle.add does. One undo step."
```

**0.79.0**

```json
"view: saved view id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); holes: 1 to 1024 face-on rim picks (one or two picks may also be open model arcs seen obliquely); overshoot_mm: on paper, how far each centre mark and radial line runs past its hole's rim, and a centre line past each hole's centre (its mark's arm already reaches past the rim); from_centre: true starts a pitch circle's radial lines at its centre (default false; no effect on one or two holes) → made (mark, line or circle) and the new ids. One hole makes a centre mark; two make a mark on each and a centre line between them; three or more make a pitch circle, as drawing.center_circle.add does. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
