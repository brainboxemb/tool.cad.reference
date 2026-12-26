{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.helix — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sketch.helix.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.helix.md)

## Native metadata

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "helix",
  "id": "sketch.helix",
  "label": "Helix",
  "panel": "CREATE",
  "params": "face: [x,y,z] (a point on a cylindrical or conical face), body? (default: the body nearest the point); input?: turns|pitch|turns_and_pitch (default turns); turns?: number (> 0, at most 124; with turns and turns_and_pitch); pitch?: mm per turn (> 0; with pitch and turns_and_pitch); start?: {angle: degrees} | {point: [x,y,z]} (default {angle: 0}; angles are about the face's axis from the world axis X, Y or Z least aligned with it; a start at an angle is on the face's end along the axis); end?: {angle} | {point} (default {angle: 0}; turns_and_pitch needs an angle); direction?: clockwise|counterclockwise (default clockwise, seen from the start looking along the axis toward the end: a right-hand helix); link?: id (a helix's link in the active sketch: change it to these values, keeping its ids). The turns are a target: the helix makes the nearest number of turns that ends at the end angle. With turns the helix runs the face's height (or to the end point); with pitch, to the end point, or the most turns of that pitch that stay on the face (refused when not even the fewest that end at the end angle do). Needs an active sketch: a linked 3D curve that follows the face; the reply gives the turns, pitch, height, start and end made. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Helix",
      "tab": "Sketch"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
}
```

Native metadata comparison only; runtime compatibility is not verified.
