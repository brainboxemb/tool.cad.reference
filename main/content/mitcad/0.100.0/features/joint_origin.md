{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "joint_origin",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/joint_origin.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/joint_origin.json)

Joints \> Joint features \> Joint origin feature: joint\_origin

## Native reference text

#### Joint origin feature: joint_origin

```json
{"type": "joint_origin", "geometry": {"body": "F2.b0", "face": "F2:end(r{…})"},
 "frame_override": {"origin": [5, 5, 10]}, "offset": 0, "angle": 0, "flip": false}
```

- Named `JointOrigin<n>`: construction geometry of its component, a frame
  on `geometry` (as an [origin](#joint-origins)'s) with `frame_override`,
  then moved by `angle` about and `offset` along its z axis and turned
  over by `flip`. `offset` and `angle` are its only offsets.
- Its datum is a plane with that frame (the `datums` query; a sketch can
  be placed on it); joints use it as `"F9"`. Where a feature wants a line
  or a point (a construction axis or point, a pattern's axis, a Flex item's
  node, a Curve on Face's end), `"F9"` is its z axis through its origin, or
  its origin, as a derived part's mount frame is. It has a light bulb like
  construction geometry (`set_feature_visible`), not a joint's eye.
- With `mount` it is a mount frame of the part ([Mount
  frames](linked-designs.md#mount-frames)); its `pitch`, `cells` and
  `footprint` are numbers or values of the parameters.
