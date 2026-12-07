{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "ruled_surface",
  "type": "reference",
  "url": "/mitcad/0.83.0/features/ruled_surface.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.83.0/features/ruled_surface.json)

Surface modelling \> ruled\_surface

## Native reference text

### ruled_surface

```json
{"type": "ruled_surface", "body": "F2.b0", "edges": ["E{…|…}"], "openings": [],
 "face": "F2:end(r{…})", "distance": 3, "mode": "tangent", "angle": 0.5,
 "direction": [0, 0, 1], "flip": false, "corners": "mitre"}
```

A new surface body: strips `distance` wide (more than 0) off chains of
the body's edges (`edges` and the free edges of `openings` together, each
run of them joined end to end a chain, open or closed; none branches).
Each edge leaves the
face beside it (`face` where an edge lies between two faces), and the
strip goes
- `normal` (the default): along that face's normal;
- `tangent`: continuing the face, square to the edge, away from it;
- `angle`: at `angle` (radians) from the face's normal (or from
  `direction` when given), turned towards the tangent mode's direction;
- `direction`: along the fixed `direction`;

and the other way with `flip`. At a sharp corner of the chain the
neighbouring strips are `mitre`d (their ends lean to meet along the
corner's bisector) or joined by a `round` sector turned about the corner.
Faces `<feature>:ruled(<edge>)`, for a free edge `<feature>:ruled(<face>)`
after the face it leaves (`#k` pieces), and `<feature>:corner(<vertex>)`;
the strips are sewn into one body. Refused: no edges, a distance of 0 or
less, the direction mode without `direction`, the angle mode without
`angle`, a direction of no length; the kernel fails edges that branch
(three at a vertex) and an edge between two faces without `face`.
