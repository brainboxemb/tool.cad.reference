{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "simulation_element",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/simulation_element.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/simulation_element.json)

Simulation: averaged, unaveraged and one element's nodes

## Upstream example (not replay-verified)

```json
{
  "averaging": "unaveraged",
  "element": 12,
  "quantity": "von_mises",
  "query": "simulation_element",
  "study": "Static1"
}
```

## Native reference text

## Simulation: averaged, unaveraged and one element's nodes

A solve keeps each element's own stress and strain at its ten nodes. Several
elements meet at a node, and there they disagree by as much as the mesh is too
coarse for the stress. `simulation_field` and `simulation_path_curve` take
`averaging`:

- `averaged` (the default): at each node the mean of the tensors of the body's
  elements there, from which the shown quantity is worked out.
- `unaveraged`: each element's own. In `points` an element has a vertex of its
  own at each of its nodes, so that `values` may jump from one triangle to the
  next. `min`, `max`, `min_at`, `max_at`, `hidden`, `probes`, `iso` and the
  `section`'s cut face are of the same values. `hidden` also tells of a value that
  only an element inside has at a node of the outside. A probe reads the element
  it lies in.

Both are read from the same results: nothing is solved and the results' key
stays. The answer's `averaging` says which it is; it is null for a quantity with
one value at each node. A displacement is one of those and is given as it is.
Other such quantities (safety factors, contact results, infill, temperatures, a
member's diagram) and the studies without solid elements' stresses, a drop
study among them, refuse `unaveraged`: `Static1 has nothing unaveraged of this
quantity: …`. Beams and shells keep one value at each point of their surface and
have it either way.

With `"elements": true` the answer of a structural study also has `elements`,
for each triangle the number of the element it is of, and `results`, the key of
the results it was made from (`beside` has its own `results`). A triangle of a
beam's or a shell's surface has a number from -1 down. Both are left out for
temperatures, a member's diagram and a drop study's bodies after something broke.

**`simulation_element`** `{study, element, results, load_case, quantity,
averaging, scale, time, so_far}` reads the nodes of one of these elements:

```json
{"query": "simulation_element", "study": "Static1", "element": 12, "quantity": "stress_xx", "load_case": "Service", "averaging": "unaveraged"}
```

- `at` has each node's place and `drawn` where the picture at this `scale` has it,
  three numbers each (mm).
- `von_mises` (MPa), `equivalent_strain` and `displacement` (mm) have one number
  for each node, and `values` the shown `quantity`'s in `unit`. They do not depend
  on `scale`. With `unaveraged` the stresses and strains are this element's.
- A beam's or a shell's triangle has its three corners, and `equivalent_strain` is
  null: their strains are not kept.
- `results` is the field's: when the study has other results by now, the query is
  refused, since the numbers may name other elements.

Code: `core/fea/src/surface.rs` (`Averaging`, `Values`, `values_of`, `node_field`,
`SurfaceField::owners`), `core/fea/src/cut.rs`, `core/fea/src/iso.rs`,
`core/fea/src/probe.rs` (`read_at`, `values_at_nodes`),
`core/model-api/src/simulation_element.rs`. Tests:
`a_probe_reads_the_averages_the_colors_show` (two elements of 100 and 200 MPa)
and `simulation_averaging_8205_tests` (a solved bar).
