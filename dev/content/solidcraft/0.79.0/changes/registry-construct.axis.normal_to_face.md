{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "construct.axis.normal_to_face — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-construct.axis.normal_to_face.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.axis.normal_to_face.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"face: ref (a face, or a construction or origin plane, #23006); point: ref (the axis goes through it, square to the face or plane); reverse?: bool (Reverse direction: the axis points the other way; default false); name?"
```

**0.79.0**

```json
"face: ref (a face, or a construction or origin plane, #23006); point?: ref (the axis goes through it, square to the face or plane; default: the middle of the face, for a flat face of a body); reverse?: bool (Reverse direction: the axis points the other way; default false); name?"
```

Native metadata comparison only; runtime compatibility is not verified.
