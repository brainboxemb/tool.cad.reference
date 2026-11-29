{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "frame.rotate_member — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-frame.rotate_member.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/frame.rotate_member.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rotate_member",
  "id": "frame.rotate_member",
  "label": "Rotate Member",
  "panel": "MODIFY",
  "params": "face: {face:[x,y,z],body,index,path?} a face of the frame member to turn, picked in world mm; angle: the angle the member is turned to about its own line, counter-clockwise looking back from the line's end (an angle or a parameter expression; 0 = as the Frame Member laid it, turned about the profile's centre). Adds a step after the Frame Member. parallel_to?: a straight edge, a sketch line ({sketch, curve}) or an axis: the angle is worked out once so the picked flat side ends up parallel to it (the nearest turn, within a quarter turn of the member's current one), and only that angle is stored, not the line; it wins over `angle` when both are given. Common name field supported.",
  "shortcut": null,
  "tab": "WELDMENTS"
}
```

Native metadata comparison only; runtime compatibility is not verified.
