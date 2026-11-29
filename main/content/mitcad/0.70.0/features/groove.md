{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "groove",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/groove.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/groove.json)

Plastic part features \> lip, groove

## Native reference text

### lip, groove

```json
{"type": "lip", "body": "F17.b0", "face": "F18:offset_cap(F17:top)", "width": 1, "height": 2}
{"type": "groove", "body": "F20.b0", "face": "F21:offset_cap(F20:top)", "width": 1,
 "depth": 2, "gap": 0.1, "outside": true, "rule": "F2"}
```

A band along a planar rim face: along its largest opening (an inner loop
with no material over the face just inside it: the open end of a shelled
body), or along its outer edge with `outside`. A lip raises the band
`width` into the face and `height` up. A groove cuts it `width + gap` into
the face and `depth + gap` down, `gap` defaulting to the rule's clearance
(else 0), the cutter reaching as far past the edge so that none of its
walls lies on the body's. Corners stay sharp; lines and arcs stay lines
and arcs. Faces (`Kernel::rim_band`): `band_side(<edge>)` along the
offset into the face and `band_edge(<edge>)` along the face's edge they
follow, `band_top` and `band_bottom`. Refused: a face that is not planar,
one with no inner loop, one whose inner loops are the feet of features
standing on it ("not an opening"), one with two openings alike in size
(the second more than half the first's area), a band that does not fit.
