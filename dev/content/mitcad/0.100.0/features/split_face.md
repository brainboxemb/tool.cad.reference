{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "split_face",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/split_face.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/split_face.json)

Feature definitions \> split\_face

## Native reference text

### split_face

```json
{"type": "split_face", "body": "F2.b0", "faces": ["F2:end(…)"], "tool": {"sketch": "F6"},
 "direction": [0, 0, 1], "extend": true}
```

Splits faces of one body along a tool: a plane (`offset` moves it), a face
(grown along its surface with `extend`), a body or sketch curves swept
along `direction`, as [`split_body`](#split_body) takes them (open sketch
curves lengthened with `extend` as there). The shape does not change: the
pieces keep the face's name with `#k`. Every face must be split ("the tool
does not split one of the faces", the face its place); a tool body that is
the faces' own body is refused ("a body cannot split its own faces"). A
region that crosses a cylinder's or a cone's seam is one face: the pieces
the split leaves on either side of the seam are joined, every other edge
kept. A region split out of a face can be moved alone by
[`offset_face`](#offset_face) or closed over by [`delete_face`](#delete_face).

```json
{"type": "split_face", "body": "F1.b0", "faces": ["F1:side0"], "tool": {"feature": "F3"}}
```

The tool may also be a [curve feature](sketch-3d.md#curve-features)'s
curve lying on the faces, `{"feature": "F3"}`, as
[`trim_surface`](sweeps-surfaces.md#trim_surface) takes it: the named faces
are split where it lies, with no sweep (`Kernel::split_faces_along_curves`,
`geometry/src/surface_edits.cpp`: the curve first cut where it crosses the
named faces' edges and only its parts on them imprinted, so other faces
stay whole), an open curve lengthened with `extend` along the surface to the
boundary of the face it ends on, a curve farther than 0.01 mm from the body
refused in words. A face the curve does not divide fails with `the curve
does not split one of the faces: it must run across the face from edge to
edge or close on itself` (the face painted), a curve on none of the named
faces with `the curve does not lie on the faces to split`. A region that
crosses a cylinder's or a cone's seam is one face here too, as with the other
tools, and a curve that runs along the seam stays an edge there (`named_split`,
`geometry/src/split_pieces.cpp`, which both ways of splitting share). One line
along a cylinder divides its side only together with the seam, which then
stays. `split_body`'s tool
stays a plane, a face, a body or sketch curves.
