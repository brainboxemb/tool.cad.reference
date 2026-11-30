{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "construct.plane.at_angle — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-construct.plane.at_angle.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/construct.plane.at_angle.md)

[Current command](../commands/construct.plane.at_angle.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/base/$ref ` | ` "#/$defs/PlaneOrFace" ` | **Not present** |
| ` /properties/base/anyOf ` | **Not present** | ` [{"$ref": "#/$defs/PlaneOrFace"}, {"type": "null"}] ` |
| ` /properties/base/description ` | ` "The plane to turn." ` | `` "The plane to turn. Omitted with a body edge as `axis`: a flat face that meets the edge, so\nthe plane goes through the edge and `angle` is measured from that face (#20233)." `` |
| ` /properties/through_axis ` | See value pair 4 | See value pair 4 |
| ` /required ` | ` ["base", "axis", "angle"] ` | ` ["axis", "angle"] ` |

#### Value pair 4: ` /properties/through_axis `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "default": null,
  "description": "Bring `base` onto the axis first (moved along its normal, tilted when the axis is not\nparallel to it), so the plane goes through the whole axis even when it is off the base.\nNot with `direction_only`. Default false: `base` turns about the axis where it is.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
