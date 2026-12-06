{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.equation_curve.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-sketch.equation_curve.edit.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sketch.equation_curve.edit.md)

[Current command](../commands/sketch.equation_curve.edit.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"curve: an equation curve's id; x?, y?, explicit?, start?, end?, tolerance?, variable_unit?: as in sketch.equation_curve, each kept when left out (explicit: true drops x; false needs x). Older curves keep their radians convention. The points are chosen again for the new formulas; the curve's start point (and the end point of an open curve) keeps its id, so geometry joined there stays joined. Returns curve, points, closed, deviation"
```

**0.56.0**

```json
"curve: an equation curve's id; x?, y?, z?, explicit?, start?, end?, tolerance?, variable_unit?: as in sketch.equation_curve, each kept when left out (explicit: true drops x and z; false needs x). Giving z makes a 3D curve; z: null (or \"\") drops z and makes the curve a plane one, and explicit: true turns a 3D curve back into a plane curve; such a change makes a new curve, whose id the reply names. Older curves keep their radians convention. The points are chosen again for the new formulas; the curve's start point (and the end point of an open curve) keeps its id, so geometry joined there stays joined. Returns curve, points, closed, deviation"
```

Native metadata comparison only; runtime compatibility is not verified.
