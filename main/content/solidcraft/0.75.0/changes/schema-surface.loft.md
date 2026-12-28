{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "surface.loft — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-surface.loft.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.loft.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/sampled_sections/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/sampled_sections/description `

**0.74.0**

```json
"Open sections drawn in a 3D sketch, with both ends g0 and no guide rails, are blended\nthrough points sampled along each section, which rounds their corners, as surface lofts\nsaved before #32055 build them. Default: false, the loft runs through the sections' own\ncurves, exactly, as it does with guide rails; where it cannot (a section of more than 4096\npieces, or a strip with no area) it is blended, with a warning saying why. Closed sections\nare always lofted exactly, whatever this says (the blend never built them), and so is a loft\nwith `connectors`."
```

**0.75.0**

```json
"Open sections drawn in a 3D sketch, with both ends g0 and no guide rails, are blended\nthrough points sampled along each section, which rounds their corners, as surface lofts\nsaved before #32055 build them. Default: false, the loft runs through the sections' own\ncurves, exactly, as it does with guide rails; where it cannot (a section of more than 4096\npieces, or a strip with no area) it is blended, with a warning saying why. Where every\nsection is a sketch's, closed ones are always lofted exactly, whatever this says, and so is\na loft with `connectors`. A loft with a body's edges is always blended through sampled\npoints, open or closed, and may round its sections' corners."
```

Native metadata comparison only; runtime compatibility is not verified.
