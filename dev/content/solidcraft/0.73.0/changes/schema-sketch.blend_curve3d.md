{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.blend_curve3d — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.blend_curve3d.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.blend_curve3d.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/BlendContinuity ` | See value pair 1 | See value pair 1 |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/continuity ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/BlendContinuity `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "How the blend meets the two curves: g1 (the default, a tangent spline), g2, g3 or g4 (the curvature, its rate and the 4th derivative match too, as one Bézier of degree 5, 7 or 9). Either case; blank is g1.",
  "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([gG][1-4][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*)?$",
  "type": "string"
}
```

#### Value pair 2: ` /description `

**0.61.0**

```json
"Join an end of one 3D curve to an end of another with one curve that is tangent to both where\nit meets them. The ends are those of curves drawn in the 3D sketch (3D Line, 3D Arc, 3D\nSpline, 3D Control Point Spline) or of model edges included in it with `sketch.include_3d`.\nThe new curve is a 3D control point spline of four control points. Needs 3D Sketch on for the\nsketch (`sketch.options` with `sketch_3d: true`). One undo step."
```

**0.73.0**

```json
"Join an end of one 3D curve to an end of another with one curve that is tangent to both where\nit meets them, or curvature continuous and more with `continuity`. The ends are those of\ncurves drawn in the 3D sketch (3D Line, 3D Arc, 3D Spline, 3D Control Point Spline) or of\nmodel edges included in it with `sketch.include_3d`. The new curve is a 3D control point\nspline of 4, 6, 8 or 10 control points (g1 to g4); with `continuity` given it follows the\ncurves when they move or turn. Needs 3D Sketch on for the sketch (`sketch.options` with `sketch_3d: true`). One undo\nstep."
```

#### Value pair 3: ` /properties/continuity `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/BlendContinuity"
    },
    {
      "type": "null"
    }
  ],
  "description": "g1 (the default), g2, g3 or g4: how far the new curve matches each curve where it meets\nit (tangent, then curvature, then its rate and the torsion, then the next derivative).\nGiven, the new curve follows the curves when they move or turn."
}
```

Native metadata comparison only; runtime compatibility is not verified.
