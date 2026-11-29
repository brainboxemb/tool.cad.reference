{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "tangent_chains",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/tangent_chains.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/tangent_chains.json)

Identities and names \> Suggestions for an edge that is not found

## Native reference text

### Suggestions for an edge that is not found

An edge name that finds no edge by these rules still fails (mitcad#1187).
Its error (`the body has no edge E{…}`, `edge E{…} no longer exists after
Chamfer1`, `edge E{…} does not exist because Fillet1 failed`) is followed
by at most five existing edges of the body that share one of the name's
faces as rules 1 and 2 find them, each with the face it has in place of
the name's other face, and how many more there are:

```text
edge E{F2:end(r{…})|F2:side(c1[c4,c2])} no longer exists after Chamfer1;
existing edges of body F2.b0 that share a face with it (suggestions only,
not applied): E{F2:end(r{…})|F3:chamfer(E{…})} (F3:chamfer(E{…}) instead
of F2:side(c1[c4,c2])), E{F2:side(c1[c4,c2])|F3:chamfer(E{…})}
(F3:chamfer(E{…}) instead of F2:end(r{…})), … and 3 more
```

- They are suggestions only: the feature fails, its stored reference is
  not changed and no feature takes a suggested edge. Pick one and edit
  the feature. A name found again by rule 3 (one edge) is used with its
  warning, and a tie fails with its candidates, as above.
- Best first: edges between the same two faces (another `#k`), then, for
  a missing piece of a modelled thread, the edges between another piece
  of that thread and the name's other face (mitcad#1231: the thread's
  pieces renumbered, before the edges that keep the piece number), then
  edges whose other face was made on the name's other face (a chamfer or
  fillet of the edge, an offset of the face), then edges whose other face
  is like it by rule 2, then the rest; each group in text order.
- None when neither face of the name is found (a face found only as a
  tie counts as not found), when the faces found have no edges, or when
  the geometry kernel cannot list edges.
- The lookup reads the body's edge list once, reads only the names that
  hold a found face, and keeps only the best five: a large body's edges
  never fill the message.
- The `tangent_chains` query's error for an edge the body lacks lists
  them the same way.


### Feature definitions > Patterns

- A path pattern along a body's edges (mitcad#2105, `"path": {"body":
  "F2.b0", "edges": ["E{…}", …]}`): the edges, in any order, joined end to
  end as a sweep's path of edges is (open, or closed when the last ends
  where the first starts), measured along their exact curves as an
  Intersection Curve is; `along_path` turns the copies as the tangent
  turns. `tangent_chain` (default true; saved only when false) also takes
  the edges joined to each listed one through smooth joints, the edges a
  fillet with a tangent chain rounds together (the `tangent_chains`
  query's chains): one bottom edge of a box with rounded vertical edges
  brings its whole bottom outline, and the chain stops at sharp corners,
  past which further edges are listed one by one. The edges keep their
  topological names, so the pattern follows the body's edits; an edge
  that is gone is an error placed at the edge ("an edge no longer exists
  after …"). Tests: `cli.f4_pattern_edge_path` (a box's bottom edges with
  sharp corners listed one by one, open and closed; a filleted box's
  bottom outline from one edge, with and without the chain; the edit of
  the box's size).

## Queries

Other queries: [analysis](#analysis-queries), [components](#component-commands-and-queries),
`dxf_info` ([DXF](#dxf-into-sketches)), `cache` ([Caches](#caches)),
`tangent_chains` ([Tangent chains](#tangent-chains)), `measurements` and
`annotations`
([Measurement objects](#measurement-objects), [Annotations](#annotations)).
