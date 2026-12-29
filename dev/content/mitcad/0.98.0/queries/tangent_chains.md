{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "tangent_chains",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/tangent_chains.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/tangent_chains.json)

Queries \> Tangent chains

## Native reference text

Queries > Tangent chains

| Query | Fields | Result |
|---|---|---|
| `tangent_chains` | `body`; `faces` (default false); `edge` or `face` (optional) | `body` alone: `kind` `edges`, `chains`: the groups of two or more edges (names) that a fillet or chamfer with a tangent chain rounds together when one of them is selected. With `faces: true`: `kind` `faces`, `chains`: the groups of two or more faces (each by its first name) that a shell, draft, replace face or offset face with a tangent chain takes together. With `edge` (or `face`): `chain`, the chain that holds the edge (face), or the edge (face) alone, and `count`, its length. An edge or face the body lacks is an error; a missing edge's error lists existing edges that share a face with it ([Suggestions for an edge that is not found](#suggestions-for-an-edge-that-is-not-found)) |

### Identities and names > Suggestions for an edge that is not found

An edge name that finds no edge by these rules fails.
Its error (`the body has no edge E{…}`, `edge E{…} no longer exists after
Chamfer1`, `edge E{…} does not exist because Fillet1 failed`) is followed
by at most five existing edges of the body that share one of the name's
faces as rules 1 and 2 find them, each with the face it has in place of
the name's other face, and how many more there are:

- The `tangent_chains` query's error for an edge the body lacks lists
  them the same way.

## Queries

Other queries: `sketch` ([Sketch queries](sketch-geometry.md#sketch-queries)),
[analysis](construction-measure.md), [components](assemblies.md#component-commands-and-queries),
`dxf_info` ([DXF](import-export.md#dxf-into-sketches)), `cache` ([Caches](#caches)),
`tangent_chains` ([Tangent chains](#tangent-chains)), `placement_features`
([The features that insert, move or join
picks](#the-features-that-insert-move-or-join-picks)), `discard_history`
([Discard History](#discard-history)), `feature_inputs` ([Feature
inputs](#feature-inputs)), `policy`, `policies`, `sketch_supports`
([Design policy](#design-policy)), `project_policy` ([A project's design
policy and own presets](#a-projects-design-policy-and-own-presets)), `measurements` and
`annotations`
([Measurement objects](construction-measure.md#measurement-objects), [Annotations](drawing-annotations.md#annotations)).

#### Feature definitions > Patterns > path_pattern

Copies placed along a path, with the fields of [Patterns](#patterns):

- `path`: one sketch curve (`{"sketch": "F9", "curve": "c1"}` or
  `{"type": "sketch_curve", "sketch": …, "curve": …}`), a chain of sketch
  lines and arcs (`{"sketch": "F9", "curves": ["c1", "c2"]}`) or a body's
  edges (`{"body": "F2.b0", "edges": ["E{…}", …]}`); Intersection Curves
  and 3D sketch curves are paths too.
  - A chain of sketch curves is joined end to end as a sweep's path
    ([Paths](core.md#paths): from the free end of the first listed curve);
    distances are arc lengths along the whole chain. Before the start and
    past the end the first and the last curve go on (straight, or around
    their circle); a closed chain (its last curve ends where the first
    starts, from the first listed curve's start) goes round again
    instead. Ellipses and splines in a chain are refused.
  - A body's edges, in any order, are joined end to end as a sweep's path
    of edges is (open, or closed when the last ends where the first
    starts) and measured along their exact curves, as an Intersection
    Curve is. `tangent_chain` (default true; saved only when false) also
    takes the edges joined to each listed one through smooth joints (the
    `tangent_chains` query's chains, what a fillet with a tangent chain
    rounds together): one bottom edge of a box with rounded vertical
    edges brings its whole bottom outline; the chain stops at sharp
    corners, past which further edges are listed one by one. The edges
    keep their topological names, so the pattern follows the body's
    edits; an edge that is gone is an error placed at the edge (`an edge
    no longer exists after …`).

#### Feature definitions > What roundings and bevels share > Tangent chains of the dressups

With `tangent_chain` (default true) the edges that continue an edge
smoothly are rounded or bevelled too: every edge that meets an edge of the
set end to end in the same direction (within 0.01 rad) and lies between
two faces at an angle, convex where the edge is convex and concave where
it is concave (a dressup vanishes where a concave edge runs on into a
convex one), and so on from those (MitCad's own chain: constant and chord
length sets and chamfers; variable, asymmetric, weighted and G2 sets keep
the kernel's chain), besides the edges the kernel follows itself where
the faces at a vertex go on tangentially. The `tangent_chains` query
gives the same chains ([Tangent chains](core.md#tangent-chains)).

- MitCad's chain does not turn through a fading crease between two edges
  where the faces of one meet at the vertex at less than a quarter of the
  angle the other's faces meet at, either way round, so a chain grown from
  the flat crease does not take the edge on either
  (`EdgeContinuations::across_fading_crease`,
  `geometry/src/face_select.cpp`; a block's underside meeting the bottom
  at 2 degrees at the end of a rounding stays sharp). This holds for the
  `tangent_chains` query too.

### Feature definitions > offset_face

| Field | Value |
|---|---|
| `body`, `faces` | the faces of one body to move |
| `distance` | a value, mm, not zero ("the offset distance must not be zero"): positive out of the material |
| `tangent_chain` | default false (left out when false): also moves the faces joined to a listed one through smooth edges, grown as Replace Face grows its faces (the faces the `tangent_chains` query groups): the front of a block with a rounded corner takes the rounding and the side beyond it, and all three move by the distance. The Offset Face and Press Pull panels write it on |
| `carry_tangent` | default false (left out when false): the roundings along the faces are kept at their radius (below); the `.f3d` import writes it on for the file's offsets of faces |
