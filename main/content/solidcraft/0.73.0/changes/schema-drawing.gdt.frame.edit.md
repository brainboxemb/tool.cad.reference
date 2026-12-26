{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.gdt.frame.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.gdt.frame.edit.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.gdt.frame.edit.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ControlsParam/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/ControlsParam/description `

**0.61.0**

```json
"What a frame controls, or what a datum feature is: `{edge}` a model edge of the view (a face seen\nedge-on shows as one), `{face, end}` a curved face by its outline with the leader's end on paper\nfrom the view's centre, or `{dimension}` a size dimension of the same view."
```

**0.73.0**

```json
"What a frame controls, or what a datum feature is: `{edge}` a model edge of the view (a face seen\nedge-on shows as one), `{face, end}` a curved face by its outline with the leader's end on paper\nfrom the view's centre, or `{dimension}` a size dimension of the same view. Runout goes on a\ncylinder's or a circular edge's diameter dimension: it controls the surface the diameter measures.\nFor a position or concentricity frame, a rim or the wall of a whole round hole or boss controls its\naxis: the record then shows `{\"axis\": {\"edge\": …}}` or `{\"axis\": {\"face\": {\"face\": …, \"end\": […]}}}`.\n`drawing.gdt.choices` with `pick: surface` doesn't know a pick is such a rim or wall."
```

Native metadata comparison only; runtime compatibility is not verified.
