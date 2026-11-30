{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "solid.dogbone — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-solid.dogbone.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/solid.dogbone.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "dogbone",
  "id": "solid.dogbone",
  "label": "Dogbone",
  "panel": "MODIFY",
  "params": "edges?: [[x,y,z] point on an inside corner edge | {body, index}]; faces?: [[x,y,z] points on planar faces, or face names from model.faces] (a pocket's floor, a plate's face a slot runs through: every inside corner edge along the face's normal at its corners); give edges, faces or both; diameter: expr (the router bit's diameter; each relief is a round hole of it, running the corner's length: from a blind pocket's floor, never below it, out past an open end); style?: normal|minimal|t_bone (normal, the default: centred on the corner's bisector, the circle through the sharp corner; of all reliefs that reach the sharp corner, it removes the least material. minimal: on the bisector, stopping `gap` short of the corner, for mating parts with slightly broken corners. t_bone: centred on one wall's line, the longer or the shorter one; at a square corner it bites that wall only, at a sharper corner it also bites the other wall); gap?: expr (minimal only; default 5% of the diameter); side?: longer|shorter (t_bone only: which wall each relief bites; default longer); max_angle?: angle expr (corners more open are skipped; default 90 deg); along?: X|Y|Z|[x,y,z] (the bit's axis: picked edges not along it are skipped; default any; a face's corners are along its normal); body?. Only inside (concave) corners between planar faces are relieved: the reply's `relieved` counts them and `skipped` lists every other edge with its reason (convex, too_open, not_along_axis, not_straight, …); none relieved is refused.",
  "shortcut": null,
  "tab": "SOLID"
}
```

Native metadata comparison only; runtime compatibility is not verified.
