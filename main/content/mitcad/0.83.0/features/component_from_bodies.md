{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "component_from_bodies",
  "type": "reference",
  "url": "/mitcad/0.83.0/features/component_from_bodies.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.83.0/features/component_from_bodies.json)

Feature definitions \> Component features

## Native reference text

### Component features

```json
{"type": "component_from_bodies", "bodies": ["F2.b0"]}
{"type": "move_occurrence", "occurrences": ["O2"],
 "transform": {"type": "translate_xyz", "x": 0, "y": 0, "z": 30}}
{"type": "capture_position", "positions": [{"occurrence": "O2",
 "transform": [[1, 0, 0, 0], [0, 1, 0, -50], [0, 0, 1, 0]]}]}
```

`move_occurrence` takes the motions of `move` (rigid ones only) and is
named `Move<n>` like moves of bodies; its points and axes may be on
other components with the occurrence they were picked in
(`from_occurrence` …, [move, align, scale](#move-align-scale),
mitcad#699), a point on a moved occurrence where it was before the
move; its optional `parent_occurrence` is the occurrence of its
component (the moved occurrences' parent) they were picked through,
which root-level points are taken through (mitcad#2307); `capture_position` is
`Position<n>`. See [Components and occurrences](#components-and-occurrences).
