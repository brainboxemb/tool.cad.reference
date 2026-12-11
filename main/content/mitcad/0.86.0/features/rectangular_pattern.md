{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "rectangular_pattern",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/rectangular_pattern.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/rectangular_pattern.json)

Feature definitions \> Patterns

## Native reference text

### Patterns

```json
{"type": "rectangular_pattern",
 "objects": {"type": "features", "features": ["F4"]},
 "direction1": {"axis": "x", "quantity": 3, "distance": 20},
 "direction2": {"axis": "y", "quantity": 2, "distance": 20, "symmetric": false},
 "distance_type": "spacing", "compute": "adjust", "suppressed_elements": [4]}
{"type": "circular_pattern", "objects": {"type": "bodies", "bodies": ["F2.b0"]},
 "axis": "z", "quantity": 4, "angle": 6.283185307179586, "symmetric": false,
 "axis2": {"axis": "x", "quantity": 3, "angle": 3.141592653589793, "symmetric": true}}
{"type": "path_pattern", "objects": {"type": "faces", "body": "F2.b0", "faces": ["F4:side(c1)"]},
 "path": {"sketch": "F9", "curve": "c1"}, "quantity": 4, "distance": 15,
 "distance_type": "spacing", "start": 0, "flip": false, "along_path": false, "symmetric": false}
```

Patterns, mirrors, combine, moves and primitives: modules `pattern.rs`,
`mirror.rs`, `combine.rs`, `moves.rs`, `align.rs`, `scale.rs`,
`primitive.rs`. Examples: `tools/cli/tests/f4_*.json`.

- `objects`: `bodies` (each copy a new body), `features` (their tool
  bodies combined with the bodies again by the feature's operation; only
  features that leave a tool, see [Adding to the API](commands-2.md#adding-to-the-api),
  and fillets and chamfers, below)
  or `faces` of one body (with planar caps where they meet the body they
  bound a boss, joined, or a pocket, cut). A pattern or mirror of
  features among the `features` (a pattern of patterns) stands for its
  originals at each of its elements (the original's too, not the
  suppressed ones): the copies go to every product of the inner and the
  outer elements, the inner one applied first. A feature that the
  `features` reach at the same place more than once (a mirror of a
  feature and of a mirror or pattern whose original it is) is copied once
  there. A pattern or mirror of bodies among the `features` (mitcad#547)
  stands for its bodies as they were before it, at each of its elements:
  the copies of those bodies go to every product of the elements, new
  bodies `<pattern>.b<k>` (k counting them in order) or, with `combine`,
  joined to the body (as the patterns before left it) where they touch —
  FreeCAD's MultiTransform of the whole body, each copy of the body
  scaled and skipped on its own. Such patterns cannot be mixed with
  features. Patterns of faces cannot be patterned again.
- `direction3` (optional, rectangular patterns; mitcad#1446): a third
  direction as `direction2` (`axis`, `quantity`, `distance`, `symmetric`),
  for a 3D grid of copies in one feature: the elements are the product
  of the three quantities, numbered along direction 1 first, then 2,
  then 3 (*Elements* below), and `scale`, `scale_groups`, `scale_copies`,
  `scales`, `combine`, `skipped_copies` and `suppressed_elements` count
  them as they count the elements of two directions. Without it a
  pattern reads and saves as before (the key is left out). The
  Rectangular Pattern panel's Direction 3 sets it (app/COMMANDS.md).
  Tests: `core.model.features-solid`'s
  `a_third_direction_makes_a_grid_of_bodies`,
  `a_third_direction_makes_a_grid_of_features`,
  `a_third_direction_counts_in_the_scale_runs` and
  `an_old_document_without_a_third_direction_loads_unchanged`.
- `axis2` (optional, circular patterns; mitcad#1588): a second axis,
  `{"axis": …, "quantity": …, "angle": …, "symmetric": false}` (any axis
  `axis` takes; `quantity`, `angle` and `symmetric` as the first axis's,
  the slots `axis2.quantity` and `axis2.angle`). Every copy about `axis`
  is turned again about `axis2`: the elements are every product of the two
  turns, numbered about `axis` first (element = k1 + n1 · k2, the turn
  about the first axis applied first, as an inner pattern of a pattern of
  patterns), and `scale`, `scale_groups`, `scale_copies`, `scales`,
  `combine`, `skipped_copies` and `suppressed_elements` count them as a
  rectangular pattern's two directions. Without it a pattern reads and
  saves as before (the key is left out). The Circular Pattern panel's
  Axis 2 sets it (app/COMMANDS.md). Tests: `core.model.features-patterns`'s
  `a_second_axis_turns_every_copy_about_it_again` and
  `an_old_circular_pattern_without_a_second_axis_loads_unchanged`,
  `cli.f4_pattern_two_axes`, `cli.f4_pattern_lattice`.
- Copies that add nothing (rectangular, circular and path patterns;
  mitcad#1588): a copy that is the same solid at the same place as its
  original, or as a copy made before it at the same place of the
  pattern's originals (a body of revolution turned about its own axis;
  two products of a two-axis pattern on one place), is left out instead
  of joined, so that no boolean meets the faces both have: the copies of
  the features with a tool at each place (not fillets, chamfers, sheet
  features or scoped cuts), every compute option, and the copies of
  bodies with `combine` (and `combine_any`, and patterns of bodies among
  the features with them). Only a copy that turns or mirrors its object
  can land there: its centre of mass must land within 1e-5 mm of the
  other's, their tight boxes agree (`Kernel::bounding_box`), then the points the kernel spreads over the faces of each
  (`Kernel::face_points`) must lie within 1e-5 mm of the faces of the
  other (`Kernel::boundary_distances`), whatever their surfaces'
  parametrizations. A left-out copy has no faces (`<pattern>:inst<e>(…)`
  names nothing); copies that overlap only partly are joined as before.
  Mirrors, scale patterns and Pattern at Points keep every copy. Tests:
  `copies_that_land_on_the_original_or_on_each_other_are_left_out`,
  `joined_copies_of_bodies_that_add_nothing_are_left_out`,
  `cli.f4_pattern_two_axes` (a ball's rod turned about X and Z) and
  `cli.f4_pattern_lattice` (a cubic lattice of one revolve with its
  centre ball, one pipe and one pattern about two axes, filleted at all
  40 joints).
- Quantities include the original. `distance_type`: `spacing` between
  neighbours or `extent` from the first element to the last. A negative
  distance or angle goes the other way. A full turn spaces a circular
  pattern by angle / quantity, a partial angle by angle / (quantity − 1).
  `symmetric`: the quantity's elements lie on both sides of the original
  (⌊quantity / 2⌋ before it, the rest after; the spacing as without; a
  full turn is not affected). Path distances are arc lengths along the path; `start` (0…1)
  is where the original sits on the path; `along_path` turns the copies
  with the path. `start_point` (optional, `[x, y, z]` mm; mitcad#673)
  gives that place as a point instead of `start`: the path's point
  nearest to it (the `.f3d` import passes the patterned objects' centre,
  which the file keeps).
- A path pattern along a chain of sketch lines and arcs (mitcad#464,
  `"path": {"sketch": "F9", "curves": ["c1", "c2"]}`): the curves joined
  end to end as for a sweep's path ([Paths](#paths): from the free end of
  the first listed curve), the distances arc lengths along the whole
  chain. Each copy moves from the original's place on the chain to its
  own; with `along_path` it also turns about the sketch's normal through
  the original's place by the angle the chain's tangent turns between the
  two (at a vertex between two curves the first curve's tangent). Before
  the start and past the end the first and the last curve go on
  (straight, or around their circle); a closed chain (its last curve ends
  where the first starts, from the first listed curve's start) goes round
  again instead (mitcad#673). Ellipses and splines in the chain are
  refused.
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
- A path pattern's `combine` (mitcad#673) also takes `features`: the
  bodies its copies make (copies of a feature that made a new body, with
  the fillets and chamfers patterned with it) join, in one operation, the
  one body the patterned features made or changed, where they touch it;
  other patterns refuse `combine` with features.
- Signed distances (mitcad#447): a rectangular pattern's direction keeps
  one signed `distance` (spacing or extent); a negative one puts the
  copies against its axis, and a symmetric direction then has the copies
  of the positive distance (an even quantity's extra element on the other
  side). Zero is refused when there are copies. The panel's Flip of a
  direction negates the distance it builds (`-(expression)` for an
  expression); an edited pattern shows its stored signed distance with
  Flip off. The arrows in the view follow the sign. A direction the panel
  makes Symmetric hides its Flip (mitcad#545, app/COMMANDS.md *Pattern
  options*).
- `scale` (optional, a factor; mitcad#59): the copies grow (or shrink)
  element by element up to that factor: element e of n is scaled by
  1 + (scale − 1) · e / (n − 1) about the centre of mass of the first
  object (a feature's tool, the first body; not for faces) carried to the
  copy (FreeCAD's Scaled transformation after a pattern). In a pattern of
  patterns each copy of an inner pattern's copy is scaled about its own
  centre: the first original's centre carried through the inner elements
  too (mitcad#539). Not with fillets, chamfers or sheet features among the
  features.
- `scale_groups` (optional, with `scale`; mitcad#539): the copies of the
  originals, numbered j = p + P · e (p the copy's number among the P
  copies the patterns among the features make, the innermost pattern's
  element turning fastest; e the element), fall into this many runs of
  equal length: run g = ⌊j · groups / (P · n)⌋ is scaled by
  1 + (scale − 1) · g / (groups − 1) (FreeCAD's Scaled transformation of
  fewer occurrences than the copies before it). From 2 to n; the runs
  must divide the P · n copies. Default n: each element a run.
- `combine` (bodies, and patterns of bodies among the features,
  mitcad#547; mitcad#539): each copy that touches its
  original is joined to it, one after another (a copy that touches the
  original joined with the copies before), as a [mirror](#mirror)'s
  `combine`; the body keeps its id, a copy that touches nothing stays a
  body of its own. A pattern of that body then copies it with the copies
  joined to it (FreeCAD's MultiTransform of the whole body).
- `combine_any` (optional, with `combine`; bodies and patterns of bodies,
  as `combine`; rectangular, circular, path and scale patterns and
  mirrors; mitcad#1006): a copy joins every body of the pattern it
  touches, not only the body it is a copy of: the patterned bodies as
  the copies before left them (of a pattern of patterns of bodies, those
  of the inner patterns' bodies still there) and the copies before it
  that stayed bodies of their own. The copies are made of the bodies as
  they were before the pattern, the bodies in their order, each at every
  element. The bodies a copy reaches are found by their boxes and, where
  the boxes of several meet, by the kernel's contact test
  (`Kernel::tool_contacts`). A copy that touches one body is joined with
  it as `combine` joins it (a mirror image's near-copy join too); one
  that touches several joins them in one join (of their lumps, as a join
  of a body of several solids), into the first of them, the patterned
  bodies first: the bodies merged into it are removed. A copy that
  touches none is the body it is without `combine`
  (`<pattern>.b<k>`, k = (element − 1) · (number of bodies) + (body's
  position); of a pattern of patterns, k counting such bodies in order);
  solids of a copy that touch nothing while the rest of it joins are new
  bodies after those. The FreeCAD import sets it on the transformations
  of the whole shape of a Body of several solids, as FreeCAD fuses a copy
  with whichever solid it reaches. `combine_any` without `combine` is
  refused (`combine_any needs combine`).
- `scale_copies` (optional, with `scale`; mitcad#542): the N copies the
  runs are counted over, run g = ⌊j · groups / N⌋ (default P · n, the
  pattern's own copies; at least those): a pattern inside a pattern of
  patterns whose runs an outer pattern's scale continues, so that runs
  may split the copies of the patterns among the features (groups up to
  N). Each copy of an inner copy is scaled relative to that copy: to the
  factor of its run over the factor of the inner copy's run, so that it
  ends up at its own run's factor whatever the inner pattern scaled it
  by (with the default N and at most n groups the inner copies are the
  first run, factor 1, and nothing changes).
- `scales` (optional; mitcad#542): more scales, `[{"scale": f,
  "groups": m, "copies": N}]` (groups and copies optional, as
  `scale_groups` and `scale_copies`); the factors of all scales multiply
  (FreeCAD's MultiTransform with several Scaled transformations).
- `scale_center` (optional, a point reference; mitcad#542): the copies
  are scaled about this point carried to each copy instead of the first
  object's centre of mass (FreeCAD scales a whole body's copies about the
  Body's origin).
- `skipped_copies` (features and bodies, not faces; mitcad#542, bodies
  mitcad#547: the body of a skipped element is not made, the others keep
  their ids): copies the pattern does
  not make, by their numbers j = p + P · e (as for `scale_groups`; never
  0, the original). Unlike `suppressed_elements` a pattern of the pattern
  still places the originals there: the inner pattern's copy left out at
  its own element and copied at the outer ones (FreeCAD 1.0 and 1.1 leave
  out the copies a Scaled transformation does not change).
- Elements: element 0 is the original. Along a direction the positions
  are 0, 1, …, q − 1; when symmetric 0, 1, …, q − 1 − ⌊q / 2⌋, then −1,
  …, −⌊q / 2⌋ (q elements again); a rectangular pattern numbers
  direction 1 first, element = k1 + n1 · k2 (+ n1 · n2 · k3 with a third
  direction).
  `suppressed_elements` leaves elements out (not 0).
- `compute` (features and faces): `adjust` (default) applies the elements
  one after another, rebuilding a feature's tool in place where the
  feature can (a primitive; an extrusion up to an object or through all
  bodies: its profile moved, its end found again; a face the feature
  itself took away, as a join up to a face of the body it joins does, is
  found in the body as it was before the feature; a side through all
  reaches past the bodies as the pattern has made them so far, the
  copies of the features before it in them, mitcad#2380: a hole through
  all of a flange the pattern copies goes through that copy of the
  flange, also where the bodies before the pattern end short of it), and skips elements that reach no body (a cut or join
  applies them in one boolean when that gives the same bodies: nothing
  split apart); `identical` and `optimized` move the feature's tool to
  every element and combine all at once; `optimized` with fillets or
  chamfers among the features copies the faces the features made instead
  ([Optimized: copying the faces](#optimized-copying-the-faces)). The
  pattern fails if no copy reaches a body. Consecutive features whose
  copies all join, or all cut, the same one body, with the copies of
  different features more than 0.1 mm apart (their boxes), are applied
  in one boolean (mitcad#855) when that gives the bodies and face names
  the features give one after another: no body split apart or new, each
  feature's copies in the result, and a face split into pieces near the
  copies of one feature only; otherwise one after another.
  `MITCAD_NO_PATTERN_RUNS=1` turns it off, for comparisons.
- `original_bodies` (features; default false, mitcad#74): the copies of a
  feature without participants of its own act only on the bodies that
  feature changed (still there), as in `.f3d` designs, where a pattern of
  a hole leaves another body its copies reach alone; by default they act
  on the feature's participants, every body without them. The `.f3d`
  import sets it for patterns and mirrors of features.
- Participants the feature itself consumed (mitcad#406): the copies act on
  the bodies there are at the pattern. A join that touched several of its
  participants merged them into the first of them it touched (the others
  are removed), and its copies join that body instead of the removed ones
  (a post joined to two rings of one revolve, `participants: ["F2.b0",
  "F2.b1"]`, leaves `F2.b0`, and a circular pattern of the post joins its
  copies to `F2.b0`). When the join made several merged bodies, a removed
  participant went into the one (of the participants before it) whose box
  after the join holds its box before it, the smallest such. A
  participant the feature removed otherwise (a cut that left nothing of
  it) fails the pattern with `participant F4.b0 of Extrude3 was consumed by
  Extrude3 itself`; one that a later feature removed with `body … does not
  exist at this point of the timeline`.
- Names: copied faces are `<pattern>:inst<element>(<original face>)`,
  e.g. `F5:inst4(F4:side(c1))`; their edges follow. A pattern of a
  pattern names its copies of the inner copies around the inner names
  (`F6:inst1(F5:inst2(F4:side(c1)))`). A grid's copies are named by their
  cells ([Copies of a grid named by their cells](#copies-of-a-grid-named-by-their-cells)). Copies of bodies are
  bodies `<pattern>.b<k>`, k = (element − 1) · (number of bodies) +
  (position of the body), so suppressing an element keeps the other ids.
- The `preview` of a pattern lists `elements` (see [Preview](#preview)).

#### Fillets and chamfers among the features

A `fillet` or `chamfer` may be among the `features` of a pattern or mirror,
usually with the features whose edges it rounds (mitcad#105):

```json
{"type": "rectangular_pattern",
 "objects": {"type": "features", "features": ["F4", "F5", "F6"]},
 "direction1": {"axis": "x", "quantity": 3, "distance": 20}, "distance_type": "spacing"}
```

- It leaves no tool body, so it is not copied but applied again at each
  element, on the copies of its edges, with its own sizes (parameters)
  and options. The features go in timeline order then: a fillet after
  the copies of the features before it, whatever the order of `features`.
- The copies' edges are found by their names: in an edge name, a face
  that a copied feature made becomes that face's copy at the element
  (`<pattern>:inst<element>(…)`, inner instances of a pattern of patterns
  inside), a face of another feature stays. A chamfer between a copied
  boss `F4` and the plate `F2` it stands on, `E{F2:end(r{…})|F4:side(c1)}`,
  is repeated on `E{F2:end(r{…})|F7:inst1(F4:side(c1))}`.
- An edge whose copy no body has by that name (none of its faces copied,
  as for a fillet patterned alone over holes an earlier pattern made, or
  its other face is another face at the copy's place) is found by its
  place: the edge whose middle (within 1e-4 mm), direction and length are
  those of the original edge, on the body before the fillet, moved by the
  element's transform. An edge found neither way (a copy that reaches no
  body) is left out with the warning `<fillet> is not repeated where the
  copies lack its edges (elements …)`; faces (`faces` sets) are found by
  name only.
- The copies' new faces are the pattern's: `<pattern>:fillet(<the copy's
  edge>)`, `<pattern>:chamfer(…)`, `<pattern>:corner(…)` (e.g.
  `F7:chamfer(E{F7:inst1(F4:end(r{c1}))|F7:inst1(F4:side(c1))})`). A fillet
  among the objects that rounds a copied chamfer's edges is repeated on the
  copy of that chamfer's face the same way.
- A two-distance or distance-angle chamfer or an asymmetric fillet without
  a reference face measures its first distance on the first face of each
  edge's name; where the copy's name puts the other face first, the copy
  takes it with `flip` swapped, so that the distances stay on the faces the
  original measured them on (also with a mirror). Sets by `faces`, and
  edges found by their place, keep the sorted order of the copies' names.
- The copies go on the body that has their edges (the fillet's own body
  first), all elements in one operation; when that fails, one element after
  another. When that fails too, the pattern starts again with the features
  of one element after another (each element's copies of all the objects,
  then the next element's): where copies overlap (pockets around a hub),
  the rounding of one copy otherwise ends at the edges of the next. A
  fillet whose copies fail even so fails the pattern (`Fillet1 at
  element 2: …`), as does one whose copies find no edge at all (`no copy
  of the edges of Fillet1 is on a body`) and one that failed itself.
  `scale` with fillets or chamfers is unsupported.
- A `thread` among the features (mitcad#719: a tapped hole's thread on
  its wall) is repeated alike on the copies of the faces it threads. Its
  faces' copies are found by name; where none was copied (a pattern of
  the thread alone, mitcad#733), on the cylindrical faces at their places:
  the same radius, the moved axis and ends (within 1e-4 mm). A modelled
  copy is turned as the original moved there (its helix where the moved
  helix lies, not the original's `angle` about the copy's own axis), and a
  mirror's modelled image is left-handed. A cosmetic copy keeps the
  designation, also in a mirror (a tapped size; mitcad#733).
- A `draft` among the features (mitcad#3069: a boss with drafted sides
  mirrored) is repeated alike on the copies of the faces it drafts, found
  by name, with the copies of its `fixed_edges` (by name, else by place as
  a fillet's edges). Each copy turns about the draft's fixed plane moved as
  the original moved there and pulls along the moved pull direction (a
  face's from the face into the material, measured where the face is, on
  the body before the draft for a face of its own body), with the draft's
  angles and `flip`: a mirror's image of a boss drafted from its base
  narrows away from the base as the original does. The copies of one
  element are drafted in one operation, element after element (each has a
  plane of its own); a draft whose faces no copy has fails the pattern
  (`no copy of the faces Draft1 drafts is on a body`). A draft adds no
  faces: the drafted copies keep their names. Before, a draft among the
  features was refused (`a draft has no tool body`).

#### Optimized: copying the faces

With `"compute": "optimized"` a pattern or mirror of features that has
fillets or chamfers among them does not work them out on each copy (above):
it copies the faces the features made, as the `.f3d` option of the same
name does. Without a fillet or chamfer the features' tools are the faces
they made, and `optimized` is `identical`.

- What the features did to a body is what lies between the body before
  the first of them and the body after the last: the material they added
  (a boss with the roundings at its foot and on its top) and the material
  they removed (a pocket with its chamfer), each a closed solid bounded by
  the faces the features made (`Kernel::feature_changes`). The solids are
  moved to every element, as a feature's tool is, the removed ones are cut
  from the body and the added ones joined to it, each in one operation:
  no fillet or chamfer is evaluated at an element, so one that the
  geometry kernel fails on at some copy (the roundings of a thousand pins
  on a large body) does not fail the pattern.
- The features are taken in runs of consecutive features of the timeline
  (no other body-changing feature between them), one pair of bodies per
  body a run changes. Features that make or remove bodies, or that do not
  stand at the same places (a pattern of patterns that copies only some of
  them), are repeated as the other options do.
- A copy of added material stands on the faces under its seam (the planar
  faces of the solid that lay on the body, such as the disc a boss's foot
  rounding ends on): the material over the part of a seam face that no
  planar face of the body lies under (coplanar, facing it) is cut off
  along the seam's normal, a copy with nothing under its seam is left out
  (`Kernel::supported_copies`). A seam on a curved face is not clipped.
- The copies' faces are named `<pattern>:inst<element>(<original face>)`
  (the chamfers' and fillets' faces too, not `<pattern>:fillet(…)`). The
  removed material keeps the names of the faces the features made (a
  pocket's walls and floor, its chamfer), as the copies of added material
  do; until mitcad#2888 those faces of a pocket's copies had no names. A
  failure of the kernel is the pattern's: the roundings are not tried
  copy by copy. `original_bodies` and the features' own participants do
  not apply: the copies act on the bodies the features changed.

#### Identical copies built once

A rectangular, circular or path pattern of features with fillets or
chamfers among them (`adjust` or `identical`; a chamfered pocket or boss:
a sketch, an extrude, a chamfer) is built once and copied where every copy
has the same geometry relative to its element, instead of repeating the
features at each element. A 7 × 6 grid of chamfered sockets cut into a
plate took minutes one copy after another.

- What the features did is taken as with `optimized` (above): the material
  they removed and added between the body before the first of them and
  after the last, or the body they made (New Body). Each copy is that
  material moved to its element and named as the copy-by-copy build names
  it: a copied feature's faces `<pattern>:inst<element>(…)` (or by the
  copy's cell, below), a rounding's faces `<pattern>:chamfer(<the copy's
  edge>)`. Faces the features left in pieces (`#k`; a rounding at an
  emboss's foot on a revolved face, mitcad#3751) are numbered as that
  build numbers them: a piece number the feature's tool already has stays
  inside the copy's name, `<pattern>:inst<element>(<face>#k)`; the pieces
  the features' operations made are numbered after it,
  `<pattern>:inst<element>(<face>)#k` and `<pattern>:fillet(<the copy's
  edge>)#k`, in the order the kernel numbers the copy's pieces where the
  copy lies (`Kernel::piece_order`: the body as the feature that made them
  left it, moved to the element), which may differ from the original's.
  Until then such a pattern was always built copy by copy (`a face the
  features made is split`). A rounding that meets the body's face
  tangentially (that rounding at an emboss's foot) still keeps such a
  pattern on the copy-by-copy build: the material the features changed is
  cut out of the body by a boolean, which finds the tangent contact only
  to the kernel's tolerance, so the copy's rounding is trimmed along it
  slightly differently from the original (a few hundredths of a square
  millimetre on a rounding of about 300), and the result check refuses the
  combined result (`the copy at element … has no face … of area …`, or a
  volume a little off), as it should. (The removed material carries the names of the faces the
  features made, which the copies rename: until mitcad#2888 it had none,
  and a grid of chamfered sockets was always built one copy after another
  in the end.) The removed copies are cut from the body and the added ones
  joined to it, each in one boolean whose tool holds every copy (a
  compound of copies whose boxes stay more than 0.1 mm apart, else their
  union); a boolean that fails is tried again with each half of the
  copies. A New Body's copies are new bodies with the ids the copy-by-copy
  build gives them.
- The result is kept only where it is that build's body: with `adjust`,
  every feature's tool rebuilt at every element is the original's moved
  there (the same faces and areas, the same box); every copy's faces the
  features made are in the result with their copy's names and the
  original's areas; the body has as many more faces, and as much more
  volume and area, as the elements times what the features changed; no
  body is split, made or reached besides the one the features changed,
  and every copy lies near it. Otherwise (copies cut differently by their
  surroundings, patterns among the features, a scale, skipped copies, a
  feature between them that changes other bodies, a scoped cut, a thread,
  a kernel that does not measure volumes), the bodies are as before and
  the features are repeated as described above. Why is a line of the
  feature's log: with `MITCAD_BOOLEAN_TRACE` set, `boolean-trace: pattern
  F6 copies built one by one (…): …` on standard error, never a warning.
  The line (and the line `… copies built once and combined (…)` of a
  build-once that kept its result) gives in its brackets the seconds the
  build-once took and each of its stages took (mitcad#2815): `checks`
  (the features, and with `adjust` the tools rebuilt at their elements,
  compared with the moved original; a tool Adjust moves rather than
  rebuilds, such as an extrusion by distances, is not compared),
  `changes` (what the features changed), `copies` (moved and named),
  `cut`, `join`, and `rest` (the check of the result).
  `MITCAD_NO_PATTERN_COPY_ONCE=1` turns the build-once off, for
  comparisons.

#### Copies of a grid named by their cells

A rectangular pattern with `direction2` or `direction3`, a circular one
with `axis2`, or one with `symmetric` names a copy by its cell where it
has `cell_names` (mitcad#2694): the copy's steps along the directions
(the axes), negative before the original:
`<pattern>:copy<i>.<j>(<original face>)`, `copy<i>.<j>.<k>` when the
third is not 0, a negative step `n<steps>` (`copyn1.0`). Copy (2, 1)'s
faces keep their names when the counts change, so a pocket cut into it, or
a fillet on its edge, stays there when a 3 × 2 grid becomes 4 × 3. The
copies of the first row on the original's side (j = k = 0, i ≥ 0) keep
`inst<i>`: their element number is their step.

- `cell_names` (bool, default false): asked for by the pattern's
  definition (a library design's grid of sockets); an `edit_feature` that
  leaves it out keeps it. Without it copies are named by element number,
  as designs and scripts made before refer to them. Bodies' ids (`<pattern>.b<k>`), `suppressed_elements`
  and `skipped_copies` stay by element number.
- The application's Rectangular Pattern, Circular Pattern and Pattern on
  Path ask for `cell_names` in every pattern of features or faces they
  add (mitcad#2815), so a pocket on one copy survives a change of the
  counts in the panel as it does through the API; a pattern of bodies
  does not ask (its copies are bodies numbered by element). Editing a
  pattern in its panel keeps what it had: one saved without `cell_names`
  (a design made before, an import) keeps its element numbers' names.
- A `path_pattern` takes `cell_names` too (mitcad#2815): a copy is named
  by its step along the path, `<pattern>:copyn<steps>.0(…)` for the
  copies before the original (a `symmetric` pattern's; three copies are
  steps 0, 1, -1, four 0, 1, -1, -2, five 0, 1, 2, -1, -2, so element 2 is
  another copy for each), while the copies after it keep `inst<step>`:
  along one path the step is the only index there is, and a copy's
  element number is its step wherever it lies after the original.
