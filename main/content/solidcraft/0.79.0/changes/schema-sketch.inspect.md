{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-sketch.inspect.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/profiles_3d/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/profiles_3d/description `

**0.77.0**

```json
"Planar closed loops the 3D sketch curves take part in, in planes of their own (#741):\neach has `index`, `area_mm2`, `plane` (origin and unit normal), `centroid`, `curves`, `holes`."
```

**0.79.0**

```json
"Planar closed loops the 3D sketch curves take part in, in planes of their own (#741):\neach has `index`, `area_mm2`, `plane` (origin and unit normal), `centroid`, `curves`, `holes`;\nthen the closed loops that lie in no plane (#34059), each `index`, `planar: false`, `curves`."
```

Native metadata comparison only; runtime compatibility is not verified.
