{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "bounding_solid",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/bounding_solid.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/bounding_solid.json)

Feature definitions \> bounding\_solid

## Native reference text

### bounding_solid

A new body (`BoundingSolid<n>`): the box around bodies, grown by a margin
on every side.

```json
{"type": "bounding_solid", "bodies": ["F2.b0", "F4.b0"], "margin": 5}
{"type": "bounding_solid", "margin": 0}
```

- `bodies`: the bodies it holds, each listed once, all of the feature's
  component; empty or left out: every body of the feature's component at
  its point of the timeline (an earlier bounding solid too).
- `margin`: grows the box on every side; a negative margin shrinks it,
  and one that leaves no box fails the feature. It must be finite.

The box is aligned with the component's axes and holds the bodies' exact
geometry (the tight box of their faces, not of a display mesh). Its faces
are named as a box's: `<feature>:bottom` at the lowest z, `top` at the
highest, `side0` at the lowest y, `side1` at the highest x, `side2` at the
highest y and `side3` at the lowest x. The bodies are only read: the box is
built again from them on every recompute and follows their edits and the
margin's. No bodies at all fails the feature. Patterns and mirrors cannot
repeat it as a feature (it has no tool); its body is patterned, mirrored or
moved like any other.
