{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "match_surface",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/match_surface.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/match_surface.json)

Feature definitions \> match\_surface

## Native reference text

### match_surface

```json
{"type": "match_surface", "body": "F5.b0", "face": "F5:side(c1)", "target": "F7.b0",
 "edges": ["E{F7:bottom|F7:side2}"], "target_face": "F7:side2", "continuity": "g2"}
```

A face of a surface body (`face`; left out: the body's only face) rebuilt
against a chain of `target`'s edges (another body; [Chains of
edges](#chains-of-edges), `target_face` the face beside the chain): the
side of the face nearest the chain moves onto it, meeting the face beside
the chain through it (`g0`), tangent (`g1`) or also curved as it (`g2`, the
default), while the opposite side stays where it was. The face is resampled
with the changes fading across it (quintic blends, no change at the
opposite side) and fitted again, its slopes across held at both sides. The
face must be bounded by its surface's parameter range alone (four sides, no
holes; `unsupported: …` otherwise); a closed chain is not supported. The
body keeps its id and the face its name; its faces are sewn again within
0.001 mm (neighbours along the moved sides come apart). Refused: the body
as its own target (`body … cannot be matched to itself`), a solid (`body …
is a solid; Match Surface rebuilds a face of a surface body`). Inputs, code
and tests: [Surface modelling](#surface-modelling).
