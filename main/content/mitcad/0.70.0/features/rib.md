{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "rib",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/rib.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/rib.json)

Feature definitions \> rib, web

## Native reference text

### rib, web

```json
{"type": "rib", "curves": {"sketch": "F6", "curves": ["c1"]}, "thickness": 4,
 "thickness_location": "symmetric", "extent": {"type": "to_next"}, "flip": false,
 "participants": [], "extend_ends": true, "end_offset": 0, "direction": "perpendicular"}
{"type": "web", "curves": {"sketch": "F9", "curves": ["c1", "c4"]}, "thickness": 2,
 "extent": {"type": "depth", "depth": 10}, "extend_ends": true, "draft_angle": "1.5 deg"}
```

- A rib grows from one open chain of sketch curves in the sketch plane, at
  right angles to the chain's chord, to its left (the sketch normal up) or
  with `flip` to its right; its thickness is across the sketch plane,
  `symmetric`, `side1` (along the sketch normal) or `side2`.
- A web grows from each curve (lines and arcs) along the sketch normal
  (against it with `flip`); its thickness is in the sketch plane, side 1
  to the left of the curve. Its walls are joined where the curves' ends
  meet (mitcad#1968): two walls whose curves share an end meet in a
  mitre with no notch, at any angle and for every `thickness_location`;
  at an angle so sharp that the mitre would reach more than half the
  thickness and a thickness past the corner (a thickness past the wall
  for `side1`/`side2`) it is cut off there, square to the corner's
  bisector. A run of curves joined end to end keeps its walls on one
  side, the side its first curve (in `curves`) gives: a curve drawn the
  other way round has its `side1` and `side2` turned. Where three or more
  ends meet at one point (a Y, or a T whose bar is two curves) the walls
  end square there and are joined by the convex hull of those ends. A
  curve whose end touches another curve between its ends (a T's stem on
  its bar) ends square on it, as drawn.
- `extent`: `to_next` (up to the faces of the participant bodies it
  reaches first, which must close it off; otherwise it fails) or
  `{"type": "depth", "depth": d}`. The result joins the participants (all
  bodies when left out); one that reaches none fails ("the rib does not
  touch any participant body").
- `curves` may instead be the curve of an Intersection Curve before it
  (mitcad#1417): `{"feature": "F5"}`. It must lie in one plane, which is
  then the sketch plane: its normal points the way of the curve's sketch
  normal it is most nearly parallel to. Its pieces are the curves `c1`,
  `c2`, ... in order along it (faces `side(c1)`, `wall1(c2)`, ...). A
  straight curve, or one with a point off the plane by more than the
  joining tolerance (1e-6 of its size), is refused with where; a web takes
  lines and circular arcs, as from a sketch.
- `extend_ends` (a rib's, mitcad#1746; a web's, mitcad#1968; absent:
  false, so ribs and webs saved before it keep their ends as drawn; the
  Rib and Web panels turn it on for a new one). A web's free ends take it:
  an end that touches no other curve of the web (a T's stem is not free
  at its bar, a corner's ends are not free); for a rib, the chain's two
  ends. Each such end lying past a wall the curves cross (its tangent out
  of the curves meets no face of the participants, and a wall lies
  between it and the curves' middle) is cut back to that wall: the piece
  beyond is dropped and the end is not continued (a copy of a pattern
  where the room is narrower is so cut back to its walls). Any other such
  end is continued straight along its end tangent (a line straight on, an
  arc or spline by its tangent there) until the rib or the wall, across
  its whole thickness and depth, meets the participants' faces: the continuation fills from the end's tip up to a curved or
  slanted face with no gap, whatever the extent. An end that the faces
  close off over only part of the rib (mitcad#1857: a line starting on a
  boss's top rim, whose continuation passes over the top while the wall
  below closes it off) fills that part: the material from the tip up to
  the faces its points reach along the tangent, and nothing of the
  continuation that passes over or beside the participants; it says
  nothing. Where it passes over is found from the faces' edges and their
  outlines seen along the tangent, on any kind of face: planes, cylinders,
  cones, spheres, tori (a rounded rim) and freeform faces (mitcad#1865).
  At a sharp rim between a face the tangent runs into (the wall) and a
  plane face it runs away from (the top face), the fill goes up to the top
  face's level, its plane extended past the rim (mitcad#1888): the fill's
  top lies in the top face and meets it along the rim, with no step under
  the rim and nothing above the top face. Past a curved face it runs away
  from, the fill ends at the line along the tangent through the rim.
  `end_offset` moves those faces as for a whole end, but not the line
  where the participants stop closing it off: a positive offset fills
  further into the wall below a top edge, never over the top face. An end that
  meets no face at all within the participants' bounds (or, up to the
  next faces, is closed off by none of them) stays as drawn, and the rib warns
  in words: "the start of the rib's curves meets no face of the bodies when continued
  along its curve; it stays where it is drawn", the end's point as the
  warning's place (a web's: "an end of the web's curves meets no face of
  the bodies ..."). An end already in the material adds nothing.
- `end_offset` (a length, absent: 0; with `extend_ends` only; a rib's and
  a web's): the faces
  each continued end stops at are moved this much along its tangent,
  positive further into them (a rib sunk into a thin wall), negative short
  of them. It never shortens the drawn curves.
- `direction` (a rib's, mitcad#1746; absent or `"perpendicular"`: at right
  angles to the chain's chord, as before): `"sketch_x"` or `"sketch_y"`
  (the sketch plane's axes) or `{"along": <reference>}`, a straight line,
  edge or axis (`"z"`, `{"sketch": "F3", "curves": ["c2"]}`, an edge) in or
  parallel to the sketch plane; `flip` turns it. A slanted line between two
  bosses with `"direction": "sketch_y"` on a plane whose sketch y points
  down grows straight down to the base, and with `extend_ends` its ends
  fill up to both bosses' faces. Refused: a direction across the sketch
  plane ("the rib's direction must lie in or parallel to its sketch
  plane"), one along a straight chain's chord, and any on a web.
- `draft_angle` (mitcad#2102, GitHub mitcad/Mitcad#488; radians or an
  angle expression such as `"2 deg"`; absent: 0, no draft, as ribs and
  webs saved before it; the panels write it only when it is not 0): both
  sides of the wall lean by this angle so that it is thicker where it
  meets the body, the draft of a moulded part. The thickness is measured
  at the curves (Thickness Side places the wall there as without a
  draft); at a distance `u` from them, the way the wall grows, each side
  lies `u tan(draft_angle)` further out, so the wall is
  `thickness + 2 u tan(draft_angle)` thick. A rib grows from its curves
  towards the faces it reaches, so it is narrowest at its curves and
  widens towards them; its sides are the curves swept along the leaned
  directions (planes for a straight chain). A web follows the same rule:
  one whose curves lie on a face of the participants (the material just
  behind the sketch plane at a curve's middle: drawn on the plate it
  stands on) is thickest at its sketch plane and narrows the way it grows;
  any other (drawn off the body and grown, To Next or by a depth, onto
  faces) is thickest at its far end and narrowest at its curves. A
  negative angle does the opposite. Each wall's free ends stay square to
  their curve, their sides leaning with the wall's; mitred corners and the
  pieces joining three or more walls lean with the walls and stay joined
  (a mitre cut off at a sharp corner is cut at the same share of its
  length at both ends of the wall). The draft is built into the tool
  before it joins, so To Next, `extend_ends` and `end_offset` are solved
  for the drafted wall (a continued end leans as the wall does) and the
  result does not depend on the faces it meets; a pattern's copies are
  drafted as the original. An angle that makes the sides meet before the
  wall's depth fails: "the draft angle closes the rib before its depth"
  (a web's: "... the web ..."), the place where they meet painted on
  hover; up to the next faces the wall runs no further than where its
  sides are a tenth of the thickness apart, and fails with "the draft
  angle closes the rib before it reaches the faces of the bodies" where no
  face closes it off by then. An angle of 90 degrees or more either way is
  refused ("the rib's draft angle must lie between -90 and 90 degrees").
  The faces keep their names (a drafted rib's `wall1`, `wall2` and `end`
  are one face per curve of the chain, as `end` was), so references to
  them keep working.

Faces of a rib: `side(<curve>)` along the curves, `wall1` and `wall2` (its
sides along and against the sketch normal), `tip0` and `tip1` at the
chain's start and end, `end` at the depth; a continued end adds
`extend0` or `extend1` along its continuation, its tip `tip0` or `tip1`. Of a web, per curve:
`wall1(<curve>)`, `wall2(<curve>)`, `tip0(<curve>)`, `tip1(<curve>)` (also
at a mitred or joined end, and on the piece joining three or more walls,
named after the first curve's end there), `start(<curve>)` in the sketch
plane and `end(<curve>)` at the depth; a continued free end adds
`extend0(<curve>)` or `extend1(<curve>)` where its continuation is divided.

In a pattern (mitcad#1968) with Adjust (the default), each copy of a rib or
a web whose extent is `to_next` or which has `extend_ends` is built again
where it lands, its curves and sketch plane moved: it runs to the faces
there and its ends are continued or cut back to the walls there, as the
original's. A web or rib by a depth without `extend_ends` is the tool
moved.
