{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "bounding_solid",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/bounding_solid.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/bounding_solid.json)

Feature definitions \> bounding\_solid

## Native reference text

### bounding_solid

```json
{"type": "bounding_solid", "bodies": ["F2.b0", "F4.b0"], "margin": 5}
{"type": "bounding_solid", "margin": 0}
```

A new body (`BoundingSolid<n>`, mitcad#460): the box around the bodies,
grown by `margin` on every side (a negative margin shrinks it; one that
leaves no box fails the feature). `bodies` empty or left out: every body
of the feature's component at its point of the timeline (an earlier
bounding solid too). The box is aligned with the component's axes and
holds the bodies' exact geometry (`Kernel::bounding_box`, the tight box
of their faces, not of a display mesh); it is built with the box
primitive (`Kernel::primitive`), so its faces are named as a box's:
`<feature>:bottom` at the lowest z, `top` at the highest, `side0` at the
lowest y, `side1` at the highest x, `side2` at the highest y and `side3`
at the lowest x. The bodies are only read: the box is built again from
them on every recompute and follows their edits and the margin's. A body
is listed once and must be of the feature's component; no bodies at all
fails the feature. Patterns and mirrors cannot repeat it as a feature (it
has no tool); its body is patterned, mirrored or moved like any other.

Tests: `core.model` (`features::bounding_solid`, mock kernel),
`cli.bounding_solid` (OCCT) and the `.solidcraft` import's
`bounding-solid` test design.
