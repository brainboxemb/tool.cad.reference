{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "surface.trim — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-surface.trim.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/surface.trim.md)

[Current command](../commands/surface.trim.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/curves/properties/direction/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/curves/properties/direction/description `

**0.45.0**

```json
"`normal`, along the sketch's normal (the default), or a direction [x, y, z] to sweep the curves onto the surface along."
```

**0.48.1**

```json
"`normal`, along the sketch's normal (the default), or a direction [x, y, z] to sweep the curves onto the surface along; or `face_normal`, to project them along the surface's own normal (each point of a curve to its nearest point of the surface)."
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FeatureNotice/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/NoticeAction/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
