{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "assembly.constraint.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-assembly.constraint.edit.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/assembly.constraint.edit.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/center_faces ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/center_faces `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "A mate between two planar faces: true brings the two faces' centres together (b moves\nsideways as well as across the gap), false leaves b where it is in the plane. Default: as\nit is. Any other rule or reference is refused.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/name ` | **Not present** | ` {"description": "The joint's new name, when its automatic name followed its new type.", "type": ["string", "null"]} ` |
| ` /properties/warnings ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/warnings `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Both sides moved to other faces with `flip` left out while the joint has `flip: true`: that\nflip was set for the old faces and may turn b over on the new ones. Left out when there is\nnone.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
