{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "blend_surface",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/blend_surface.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/blend_surface.json)

Feature definitions \> blend\_surface

## Native reference text

### blend_surface

```json
{"type": "blend_surface",
 "from": {"body": "F2.b0", "openings": [{"opening": {"faces": ["F2:side(c1)"]}, "at": [[10, 0, 5]]}],
          "continuity": "g1", "bulge": 0},
 "to": {"body": "F4.b0", "edges": ["E{F4:bottom|F4:side0}"], "face": "F4:side0", "continuity": "g2"},
 "stitch": false, "reverse_pairing": false}
```

A new surface body of one face `<feature>:blend` bridging the chains `from`
and `to` ([Chains of edges](#chains-of-edges); both open or both closed; a
closed pair starts the second where it is nearest the first's start).

- Each end leaves its chain through the edges (`g0`: straight towards the
  other end), tangent to the face beside it (`g1`, the default) or also
  curved as it (`g2`), with a speed of the chord between the chains times
  `1 + bulge` (`bulge` 0, the default, the plain bridge, more fuller, down
  to -0.9 flatter; less is refused: `the blend's from bulge must be -0.9 or
  more, got …`).
- The chains are sampled by length (about a station a millimetre, 16 to
  200) and the surface, cubic across (quintic with a `g2` end), is fitted
  through the stations: its edges lie within a few micrometres of the
  chains.
- `stitch` (default false): the blend is sewn onto both bodies within
  0.01 mm, into `from`'s body, which keeps its id; `to`'s body (when
  another) is consumed and no new body is made.
- `reverse_pairing` (default false): two open chains meet at the other
  corners than the automatic pairing gives (the pair of ends whose
  distances add up to less); each end keeps its own face and continuity.
  Closed chains keep their seam matching.
- A side's chain is checked as a chain of edges; its refusals start with
  `the blend's from side: …` or `the blend's to side: …`.

Inputs, code and tests: [Surface modelling](#surface-modelling).
