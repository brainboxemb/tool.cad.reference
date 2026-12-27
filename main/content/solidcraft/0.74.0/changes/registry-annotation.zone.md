{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "annotation.zone — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/registry-annotation.zone.html"
}

**Added** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.zone.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "annotation.zone",
  "label": "Inspect Tolerance Zone",
  "panel": "",
  "params": "frame: id; occurrence?: [occurrence ids from the top down] a placement of the frame's component (default: where the frame's face stands) → the tolerance zone the frame asks for, read off the exact model: {frame, status, why?, datums, shape: between_two_planes, width_mm (the whole width, half on each side of the middle), middle: {point, normal} in the design's frame, angle_deg? (angularity: the model's angle between the face and the first datum), covers: {body, face, path?}, held, free}. held and free say what the datums fix: direction (which way the zone faces), angle (only its angle to the datum), turn (about the datum's normal), position (along the zone's normal). For flatness, parallelism, perpendicularity and angularity of a flat face against flat datum faces. Otherwise there is no zone, and status and why say the reason: lost|ambiguous|suppressed|failed|unmeasurable (the face or a datum isn't found as one face), invalid (the frame can't have a zone as it is, such as perpendicularity whose first datum isn't at 90°), not_yet (not described yet). Read-only.",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
