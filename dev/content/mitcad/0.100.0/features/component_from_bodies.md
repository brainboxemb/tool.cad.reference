{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "component_from_bodies",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/component_from_bodies.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/component_from_bodies.json)

Components and occurrences \> Component features: component\_from\_bodies, capture\_position

## Native reference text

### Component features: component_from_bodies, capture_position

```json
{"type": "component_from_bodies", "bodies": ["F2.b0"]}
{"type": "move_occurrence", "occurrences": ["O2"],
 "transform": {"type": "translate_xyz", "x": 0, "y": 0, "z": 30}}
{"type": "capture_position", "positions": [{"occurrence": "O2",
 "transform": [[1, 0, 0, 0], [0, 1, 0, -50], [0, 0, 1, 0]]}]}
```

- `component_from_bodies`: `bodies` (body uids of its own component). It
  makes a new component, placed where the bodies are, and the bodies move
  into it with their ids and names; `components_from_bodies` adds one per
  body. Its name is `ComponentFromBodies<n>`; the component is named after
  the body.
- `capture_position`: `positions`, each `occurrence` (an occurrence of the
  feature's component) and `transform` (3 or 4 rows of 4 numbers, in the
  occurrence's parent's coordinates). It puts each occurrence at its
  captured placement and is named `Position<n>`; `set_occurrence_transform`
  with `"capture": true` adds one at the marker.
- `move_occurrence` (a feature of [move, align,
  scale](solid-features.md#motions-of-a-move), shown here as context) takes
  the motions of `move` (rigid ones only) and is named `Move<n>` like moves
  of bodies; its points and axes may be on other components with the
  occurrence they were picked in (`from_occurrence` …), a point on a moved
  occurrence where it was before the move; its optional
  `parent_occurrence` is the occurrence of its component (the moved
  occurrences' parent) they were picked through, which root-level points
  are taken through. Its free move by values and its pivot: [Free Move by
  values](#free-move-by-values), [Free Move's Pivot](#free-moves-pivot).
