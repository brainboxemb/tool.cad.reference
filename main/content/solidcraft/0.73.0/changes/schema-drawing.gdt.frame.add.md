{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.gdt.frame.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.gdt.frame.add.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.gdt.frame.add.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ControlsParam/description ` | See value pair 1 | See value pair 1 |
| ` /$defs/DrawingViewId/description ` | ` "A view's id: 13 characters of lowercase Crockford base32." ` | ` "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms." ` |
| ` /$defs/DrawingViewId/pattern ` | ` "^[0-9a-hjkmnp-tv-z]{13}$" ` | **Not present** |
| ` /properties/view/description ` | **Not present** | ` "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms." ` |

#### Value pair 1: ` /$defs/ControlsParam/description `

**0.61.0**

```json
"What a frame controls, or what a datum feature is: `{edge}` a model edge of the view (a face seen\nedge-on shows as one), `{face, end}` a curved face by its outline with the leader's end on paper\nfrom the view's centre, or `{dimension}` a size dimension of the same view."
```

**0.73.0**

```json
"What a frame controls, or what a datum feature is: `{edge}` a model edge of the view (a face seen\nedge-on shows as one), `{face, end}` a curved face by its outline with the leader's end on paper\nfrom the view's centre, or `{dimension}` a size dimension of the same view. Runout goes on a\ncylinder's or a circular edge's diameter dimension: it controls the surface the diameter measures.\nFor a position or concentricity frame, a rim or the wall of a whole round hole or boss controls its\naxis: the record then shows `{\"axis\": {\"edge\": …}}` or `{\"axis\": {\"face\": {\"face\": …, \"end\": […]}}}`.\n`drawing.gdt.choices` with `pick: surface` doesn't know a pick is such a rim or wall."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/status/description ` | ` "Its reference's status: ok, lost, ambiguous, suppressed or failed." ` | ` "Its reference's status: ok, lost, ambiguous, suppressed or failed; unmeasurable for an\naxis whose hole or boss is no longer whole." ` |

Native metadata comparison only; runtime compatibility is not verified.
