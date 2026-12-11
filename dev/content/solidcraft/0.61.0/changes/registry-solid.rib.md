{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "solid.rib — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-solid.rib.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.rib.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"sketch, curves: [open curve ids, in order]; thickness (across the sketch plane, or across the curves when normal); depth? (default: to the next face); flip?: bool (fill to the other side); direction?: in_plane|normal (grow across the sketch plane, the default, or along its normal); extend?: bool (run the curves' open ends on to the body; default false)"
```

**0.61.0**

```json
"sketch, curves: [open curve ids, in order]; thickness (across the sketch plane, or across the curves when normal); depth? (default: to the next face); flip?: bool (fill to the other side); direction?: in_plane|normal (grow across the sketch plane, the default, or along its normal); extend?: bool (run the curves' open ends on to the body; default false); whole_curves?: bool (default true: in the plane, the wall's side along the curves follows them exactly, one face per spline or ellipse, and the far side too with a depth the body does not cut short; along the normal, both sides are the curves' exact offsets, one face per spline or ellipse on each side; false: they follow samples of the curves, as ribs saved before it keep); symmetric?: bool (grow to both sides of the curves, or of the sketch plane with direction normal; default false)"
```

Native metadata comparison only; runtime compatibility is not verified.
