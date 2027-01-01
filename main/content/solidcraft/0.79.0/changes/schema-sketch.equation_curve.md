{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.equation_curve — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-sketch.equation_curve.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.equation_curve.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/EquationCoordinates ` | See value pair 1 | See value pair 1 |
| ` /properties/coordinates ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/EquationCoordinates"}, {"type": "null"}], "description": "What `x`, `y` and `z` give: x, y and z themselves, or distances and angles. The explicit\nform takes only \"cartesian\". Default \"cartesian\"."} `` |

#### Value pair 1: ` /$defs/EquationCoordinates `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "What the formulas give. \"cartesian\": x, y and z. \"cylindrical\": `x` is rho, the distance from the z axis; `y` is phi, the angle about it from x; `z` is the height, or left out for a plane curve in polar coordinates. \"spherical\": `x` is r, the distance from the origin; `y` is theta, the angle from the z axis; `z` is phi, the angle about it from x. A plain angle is in degrees. Default \"cartesian\".",
  "enum": [
    "cartesian",
    "cylindrical",
    "spherical"
  ],
  "type": "string"
}
```

Native metadata comparison only; runtime compatibility is not verified.
