{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "as_built_joint",
  "type": "reference",
  "url": "/mitcad/0.98.0/features/as_built_joint.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.98.0/features/as_built_joint.json)

Joints \> Joint features \> As-built joint feature: as\_built\_joint

## Native reference text

#### As-built joint feature: as_built_joint

```json
{"type": "as_built_joint", "kind": "revolute", "a": "O2", "b": "O1",
 "origin": {"occurrence": "O2", "geometry": "F9"},
 "relative": [[1, 0, 0, 100], [0, 1, 0, 0], [0, 0, 1, 0]], "limits": {}}
```

- **Fields.** Named `AsBuiltJoint<n>`: `kind`, `slide_axis`, two
  occurrence paths `a` and `b` joined where they are, `relative`,
  `origin`, `limits`, `position`, `slide_direction`, `slide_reverse`.
  Kinds, `limits` and `position` are a joint's ([Joint feature:
  joint](#joint-feature-joint)); it has no `start` and no offsets.
- **`relative`.** `a`'s placement in `b`'s coordinates when it was made
  (rows of a rotation and a translation). `add_as_built_joint` records it
  from the placements at the marker; without it the joint takes the
  placements as they are at its point of the timeline.
- **`origin`** (optional, an [origin](#joint-origins)) is the frame of the
  free motions, `b`'s coordinates without it; an origin on `a`'s side is
  taken where the recorded relation puts it. The joint holds when `a`'s
  displacement from where the recorded relation puts it is the kind's
  motions in that frame (values 0 at the recorded relation).
- **`slide_direction`** turns a slider along a picked line, so that a
  component placed at an angle slides along its own edge: a joint
  origin's form (`occurrence`, a path from the joint's component as
  `origin`'s, and `geometry`) on a straight edge, a sketch line or an
  axis (origin, construction or fixed) of any occurrence, kept as a
  reference and checked as `Want::Line`. `slide_reverse` (default false)
  turns it the other way. Sliders only (`slide_direction is for slider
  joints`); `slide_reverse` needs a `slide_direction` (`slide_reverse
  needs a slide_direction`); the line takes no `direction`
  (`slide_direction: only a joint's origin on a point takes a direction`)
  and no `frame_override` (`slide_direction: a line takes no frame
  override`) of its own.
- **The slide along the line.** At recompute the line's frame
  (`joints::line_frame`: z along it, a straight edge's from its start to
  its end) is taken into `b`'s coordinates as the motion origin is (with
  `a` where the recorded relation puts it when the line moves with `a`),
  and the motion frame is turned about its origin by the least turn that
  brings its `slide_axis` along it (`joints::slide_along`; half a turn
  about the frame's next axis when it is exactly the other way). The
  motion stays `t<slide_axis>`: its limits, rest, `position`, Drive Joint
  and drags keep their form, and the motion origin stays where the motion
  is measured from. Without `slide_direction` the slide is along
  `slide_axis` of the motion frame.
- **A line that is no straight line.** Only evaluation tells whether an
  edge is straight, so the joint is added (or edited) and fails at
  recompute, as other features whose edge must be straight do, and
  nothing moves: an edge that is not straight (a circle, an arc, another
  curve) gives `the slider's direction is a curved edge: a slider slides
  along a straight edge, a sketch line or an axis; pick one of these as
  Slide Direction in the joint's panel`; a line that does not resolve
  gives `the line the slider slides along cannot be found or is not
  straight: pick another direction in the joint's panel`; one Replace
  Component or Update Link marked as gone (on a face no face is) gives
  `the line the slider slides along is gone: its component was replaced
  or changed, and nothing there matches it; pick a new direction in the
  joint's panel`. The same straightness holds where the line is resolved
  for a linked design's envelope frames and its link tree (a curved edge
  gives no fixed axis there). The panel's side: app/COMMANDS.md,
  "As-Built Joint's Slide Direction: a straight line only".
- The line goes along with the joint's other references: `references()`,
  the occurrences it uses, renamed and copied occurrences, a copied
  component's geometry (`follow`), Reparent, Move to Component, Reorient,
  Replace Component (slot `slide direction`), a linked design's envelope
  frames and its link tree (a design linked with its components takes it
  as a fixed axis).

Tests: `core/model-tests/joints/src/slide_direction_3856_tests.rs` (mock
kernel; a rack placed turned about Y and Z: a slider with `slide_axis`
`y` along its straight edge at rest 3 mm, driven to 12 mm, refused at
25 mm past its limit and back at rest; the same after the design file
is opened again, limits, rest and drive included; an edit with
`slide_reverse`, and one without the line back to the frame's Y; a
construction axis of the rack as the line; a slider without a line;
refusals; a line marked as gone;
`a_circular_edge_is_refused_as_the_line_in_words`: a circular edge of the
tilted rack fails the joint in words, the rack does not move, and the
straight edge given instead by an edit slides it along the edge;
`a_circular_edge_turned_from_a_straight_one_fails_the_joint`: the picked
edge circular when the design is opened again fails the joint the same
way).
