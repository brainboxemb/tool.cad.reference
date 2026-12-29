{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "constraint_row",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/constraint_row.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/constraint_row.json)

Assembly constraints \> Constraint set commands and queries

## Upstream example (not replay-verified)

```json
{
  "a": {
    "geometry": {
      "body": "F2.b0",
      "face": "F2:end_b"
    },
    "occurrence": "O1"
  },
  "b": {
    "geometry": {
      "body": "F2.b0",
      "face": "F2:end_a"
    },
    "occurrence": "O2"
  },
  "query": "constraint_row"
}
```

## Native reference text

Assembly constraints > Constraint set commands and queries

| Query | Fields | Result |
|---|---|---|
| `constraint_row` | `a`, `b` (references {`occurrence`, `geometry`, `frame_override`}; `occurrence` a path from `component`, uids or names), `a2`, `b2`, `type` (optional), `parallel` (a center's, default false), `component` (the active one when left out) | `kinds` {`a`, `b`: `point`, `plane`, `axis`, `circle`, `cylinder`, `sphere`}, `types` (those the references fit, the likeliest first: two circles an insert, a circle and a cylinder an axis insert, a cylinder or sphere with a plane, or spheres, a tangent, else an align), `type` (the first), `measures` (in the component at the marker: `offset` a's origin above b's plane or circle, or two points' distance; `angle` between the z axes; `twist` a's x axis about b's z); with `type`: `fits` and `error`, and `reference` (`a`, `a2`, `b` or `b2`) when a center's error is about one reference |

## Assembly constraints

Assembly constraints hold geometry of one occurrence against geometry of
another, each taking away only some motions, and are solved together with
the joints. A `constraint_set` feature holds rows, each one constraint;
one row is a constraint, several are solved together. Code:
`core/model/src/constraints.rs` (what each type holds, references,
`center_spec`, `bisector`, `parallel_directions`, `share_turns`,
`check_within`), `features/constraint_set.rs` (the definition), recompute
in `joints.rs` (`apply`, `solve_new`, `solve_in`, `solve_own_sides`,
`solve_cluster`), the `constraint_row` query in
`core/model-api/src/joints.rs`, the solver's partial equations
`core/solver/src/rigid.rs` ([README](../../../solver/README.md#assembly-constraints));
tests `core/model-tests/sketch-refs/src/constraint_tests.rs`,
`core/solver/tests/rigid/rigid_constraints.rs`,
`tools/cli/tests/constraints.json`, `tools/ui-constraint-test.sh`.

### Assembly constraints > Constraint references and types

- **Lock rotation.** An insert (either) with `lock_rotation` also holds
  the turn about the axis: a's x axis at `angle` about b's z axis from
  b's x axis. The application records the turn where the picks are
  (the `constraint_row` query's `twist`); without `angle` it is 0.

- **References that do not fit the type** fail the row at recompute,
  named, saying what the type takes (`an angle row takes planes and
  axes`, `a tangent row takes planar, cylindrical and spherical faces`,
  `an insert's a must be a circle (a circular edge or a sketch circle)`);
  the `constraint_row` query with `type` gives the same `error`.

### Assembly constraints > Center rows

- **Refusals.** The row fails at recompute, named (`row 1 (center): …`);
  the `constraint_row` query with `type` `center` (and `parallel`) gives
  the same `error` and the `reference` it is about (`a`, `a2`, `b` or
  `b2`), which the panels show at that field:
  - with `parallel`, a point or a sphere as `a`, or as `b` without `b2`:
    `a point or a sphere has no direction to hold parallel: pick a planar
    or cylindrical face, a circular edge or an axis` (at `a` or `b`);
  - with `parallel`, `a2` not of `a`'s kind: `held parallel, the two
    moving faces of a center are both planar or both cylindrical` (at
    `a2`);
  - `a` and `a2` not parallel, with `parallel`, and without it for two
    planar moving faces: `the two moving faces of a center are not
    parallel` (at `a2`);
  - with or without `parallel`, `b` or `b2` not planar: `a center between
    two faces takes two planar faces` (at the one that is not);
  - with or without `parallel`, `b` and `b2` in one plane (the same face
    twice, or two faces in one plane facing either way): `the two faces
    of a center lie in one plane, so there is no width between them` (at
    `b2`).
  Other `a2` kinds without `parallel`, and centers without `a2`, load
  and solve.

Code: `center_spec`, `bisector`, `parallel_directions` and `share_turns`
in `core/model/src/constraints.rs`; the earlier rows' directions
(`ActiveJoint::parallel`, also checked by `holds`) in
`core/model/src/joints.rs`; the field in
`core/model/src/features/constraint_set.rs`; the query in
`core/model-api/src/joints.rs`. Tests:
`core/model-tests/sketch-refs/src/constraint_tests.rs` (an insert turned
two ways centred and held parallel in a slot, three degrees of freedom,
dragged down the slot; the same without `parallel`; a box in a box by two
rows; a pin between planes by its round face and by its rim; the
refusals at their references;
`two_width_centers_at_right_angles_are_not_redundant`: one set and two
constraints, one degree of freedom, then a third center for the heights,
none, nothing redundant, and the second holding both turns when the first
is suppressed;
`a_center_refuses_pairs_that_give_no_parallel_at_their_field`: the
coincident faces and the planar moving faces across each other at their
fields, with and without `parallel`;
`a_center_between_faces_across_each_other_is_on_the_plane_halving_their_angle`:
a point centred on a wedge ends on its middle plane, one equation; the
`constraint_row` query takes a wall and a floor, with `parallel` or not)
and the UI test `tools/ui-constraint-width-test.sh` (app/COMMANDS.md,
"Center between two faces, held parallel").

### Assembly constraints > Constraint set commands and queries

- The application asks `constraint_row` before it adds a row: the types
  to offer, the measures to start from, and the error to show at a field.
