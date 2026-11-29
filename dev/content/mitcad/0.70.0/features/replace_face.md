{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "replace_face",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/replace_face.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/replace_face.json)

Feature definitions \> Face features: shell, draft, offset\_face, delete\_face, replace\_face, split\_body, split\_face

## Native reference text

### Face features: shell, draft, offset_face, delete_face, replace_face, split_body, split_face

These work on named faces of one body (`body`, `faces`). The plane, face,
body or sketch curves a feature works against (`plane`, `target`, `tool`)
is a [reference](#references-to-geometry): a plane (`"yz"`, `"F5"`, a
fixed plane), a face `{"body": "F2.b0", "face": "F2:end(…)"}`, a body
`{"body": "F4.b0"}` or sketch curves `{"sketch": "F6", "curves": ["c1",
"c3"]}`. Two fields go with it: `offset` (optional, a slot) moves a plane,
not a face, along its normal; `direction` (split body and split face,
optional) is the direction sketch curves are swept along, the sketch
normal by default.

```json
{"type": "shell", "body": "F2.b0", "faces": ["F2:end(…)"], "inside": 2, "outside": 0,
 "tangent_chain": true, "rounded": false}
```

Shell: the `faces` are removed (none: a closed void); the wall runs
`inside` into and `outside` out of the surface (at least one, not
negative). `tangent_chain` (default true) also removes faces tangent to a
removed one; `rounded` rounds the outer corners. The outside of the wall
keeps the face names; the inside is `<shell>:offset(<face>)` and the end
of the wall where a removed face was `<shell>:offset_cap(<face>)`. A face
whose surface is only C0 continuous (a B-spline with a crease in its
parametrisation, as imported bodies have them) is split at the creases
first, so its wall comes in pieces (`#k`) under the face's name. A face
that vanishes at the wall's thickness (a strip narrower, or a convex
rounding tighter, than the wall) has no inside face: the insides of the
faces beside it meet (mitcad#172, the OCCT port's patch 0100). A wall
the kernel cannot close (an open face ending smoothly in a kept one,
without the tangent chain), which before came back as the body itself,
makes the shell fail.

Parts no thicker than the wall stay solid (mitcad#1233). Where the
kernel's thick solid (or closed offset) fails, the inside of the wall is
the body less a cavity: the body's inward offset with the removed faces
moved out past the body, so that it opens through them. Left out of the
cavity, and solid with their own faces: the part under a face no further
from a removed face than the wall (a 2 mm flange shelled 2 or 3 mm from
its removed bottom; the exact coincident case is no special one), a
plate between two opposite planar faces no further apart than twice the
wall (cut off the body before the offset), and a curved or tapered part
(a conical skirt, a cylindrical sleeve, a wedge-shaped fin, mitcad#1237):
a kept face no further than twice the wall from another kept face across
the body under at least half of it, together with the faces it turns
away from convexly (up to the concave edges where the part stands on the
rest of the body), taken away before the offset with the faces round it
extended over its root. Where no face round such a part can be extended
over its root (a fin whose ends continue the body's sides, mitcad#1240)
and the offset fails, the part is cut off at its root instead: the body
is split by the surfaces the faces its thin faces stand on concavely lie
on (each reaching past the body; several where it stands in a corner, a
whole cylinder where its root is curved, mitcad#1241), and the pieces the thin faces bound are cut off before the offset,
unless they hold more volume than the wall times their area, are the
whole body or hold all of a removed face. Where the offset still fails, convex roundings
tighter than the wall (and the curved faces round them, such as a
chamfer's cone round a rounded corner) are taken away before it: the
inside of the wall runs past them. Where the cavity then comes nearer
than the wall to a face it runs past or leaves out, the faces the
nearest part of it is offset from go deeper by the difference, so that
the wall keeps its thickness; where that does not help, the feature
warns "the wall is thinner than <t> mm beside face(s) …: down to <d> mm
(<t - d> mm less)". A cavity that would cut into a kept face is refused. The outside keeps every face's name; the inside is
`<shell>:offset(<face>)` and what is left of a removed face
`<shell>:offset_cap(<face>)`, as above. The feature warns, naming the
named faces without an inside of the wall (the first four, then "and N
more"), whichever way the shell was built: "the wall does not fit under
face(s) …; it is (the body is) left solid there" where some of the face
is further than twice the wall from the inside of the wall, else "the
inside of the wall runs past face(s) …, which is (are) too small or too
tightly curved for it to follow". Where the wall fits under no face, the
shell fails: "shell failed; the wall does not fit under faces …: nothing
can be hollowed". A loft from a polygon to a circle, whose corners'
creases flatten to tangency at the circle, shells and offsets where the
walls lean out towards the circle (the OCCT port's patch 1130,
mitcad#1184) and where they lean in (patch 1190, mitcad#1193). Leaning
in, a removed end's walls are extended to it along the corners' creases;
the slivers, hundredths of a millimetre wide, by which the exact extended
walls cross beside a corner are left out. With the circle's seam on a
side of the polygon (the loft splits that side into two faces tangent
along the edge between them), its closed inward offsets are valid too
(patch 1160, mitcad#1199). For a crease that flattens to tangency where
its faces go on smoothly into a further face (a Y tube's crotch, where the
arms leave the common straight part), the offset keeps the branch along
the crease alone, cut where the crease fades, each of the crease's edges
with its own piece, and a mirrored body's reversed faces meet their seams
on the right side of the period (patch 2140, mitcad#2140): such a tube
shells inside with its ends open, Sharp. After the crease is rounded, the
rounding's pointed ends (degenerated edges where its section vanishes) are
no apex for the offset (patch 2143), and the shell is built too. Where the
kernel's offset fails without saying why and the cavity cannot be built
either, the shell fails in words instead of "the geometry kernel's offset
raised an error" (which stays in the error's detail): "shell failed; the
geometry kernel cannot offset the faces along an edge (edges) where their
angle fades out to a smooth join at an end of it", the edges as the
error's places, where the body has such creases between kept faces, else
"shell failed; the geometry kernel cannot join the offsets of the faces
into the inside of the wall at this thickness". Tests make both refuse
with the environment variable `MITCAD_TEST_OCCT_REFUSES=shell`.

```json
{"type": "draft", "body": "F2.b0", "faces": ["F2:side(c1[c4,c2])"],
 "plane": {"body": "F2.b0", "face": "F2:start(…)"}, "angle": 0.0873,
 "symmetric": false, "angle2": null, "flip": false, "tangent_chain": true}
```

Draft with a fixed plane (a plane or a planar face): the faces turn about
their intersection with it by `angle` (|a| < π/2, not zero). The pull
direction is the plane's normal, or from a face into its material; `flip`
reverses it. A positive angle removes material on the pull side, so a
side face drafted about the bottom face leans in towards the top.
`symmetric` drafts both sides of the plane by `angle`, `angle2` sets the
other side's angle: the faces are split at the plane (pieces `#k`) and
each side narrows away from it. Without `tangent_chain`, a face tangent
to a drafted one is unsupported. Parting line drafts are not modelled.

```json
{"type": "offset_face", "body": "F2.b0", "faces": ["F2:end(…)"], "distance": 5}
{"type": "delete_face", "body": "F2.b0", "faces": ["F3:fillet(E{…})"]}
{"type": "replace_face", "body": "F2.b0", "faces": ["F2:end(…)"],
 "target": {"origin": [0, 0, 25], "normal": [0, 0, 1]}, "tangent_chain": true}
{"type": "replace_face", "body": "F2.b0", "faces": ["F2:end(…)"], "target": {"body": "F4.b0"}}
```

Offset face (also Press Pull on a face): the faces move along their
normals, positive out of the material; the neighbouring faces extend or
shorten along their own surfaces; the faces keep their names. A face
that continues smoothly into a face that stays, such as one piece of a
face split by `split_face` (mitcad#1928, mitcad#1947), moves alone, flat
or curved: the chosen faces that share edges are thickened together by
the distance along their normals, and that cell is cut from the body
(inward) or added to it (outward). So only the chosen pieces move, never
the rest of the faces they were cut from:

- the seam becomes a step along the moved face's normal, named
  `<feature>:step(<moved face>)` (`#k` for several; steps in one plane
  are one face), and the other piece stays where it is;
- where two moved pieces meet, their new positions are extended or
  trimmed to each other, so convex and concave corners at any angle close
  (two pieces at a corner by `d` in: the body loses `d·(A1 + A2)` less
  `d²·L·tan(θ/2)`, `L` the corner's length and `θ` the angle between the
  pieces' normals);
- a face that stays and meets a moved piece at a sharp edge, at any
  angle, flat or curved, extends or trims along its own surface to the
  piece's new position, as for whole faces (mitcad#1973): the cell's wall
  there is removed and the faces around it close the gap. So a pocket,
  hole or boss inside a moved piece keeps its walls on their surfaces and
  gets shallower or deeper by the distance. The walls are removed one
  group (walls that share edges) at a time;
- where the two faces turn tangent somewhere along their edge (an end of
  a mitre between roundings, mitcad#1974), the face that stays can be
  trimmed but not extended: past the tangent point it turns tangent to
  the faces it blends and has no surface to extend along. Where the face
  that stays curves towards the piece's new position (a convex rounding
  beside a rounding piece moved in, a concave one beside one moved out),
  it is trimmed back along its surface to that position, up to the
  tangent point, where the step along the piece's tangent edge closes
  against it, and no wall remains. Where it would have to extend (a
  convex rounding beside a piece moved out, a concave one beside one
  moved in), that side is a step along the piece's normal over the whole
  edge: a ruled face from the edge to the piece's new position, named as
  a step. `test_offset_split_mitre` (geometry tests) and
  `cli.offset_split_reported` state both results.

Where it cannot be built, the feature fails with the cause in words and
the faces as its places: "a curved face would shrink to nothing: the
distance is as large as its radius or larger", "the faces cannot be moved
by this distance: …" (the reason: a face narrower than the distance that
would vanish, new positions that cannot be extended or trimmed to meet
each other, …), "the moved faces' new positions could not be cut into
the body" (`joined to` outward), or "the faces around the moved faces
cannot be extended or trimmed along their surfaces to meet their new
positions".

Delete face removes the faces and extends the neighbours until they close
the gap, failing when they cannot.

Replace face replaces faces of any surface type with a target: a plane, a
face of a body (any surface type; a face of the body itself works too) or
a body (all its faces, such as a surface body; not the body itself).

- The neighbours extend or shorten along their own surfaces to it; the
  new face is `<feature>:replace(<face>)` (pieces `#k`) and the
  neighbours keep their names.
- Planar faces onto a plane or a planar face move there. Otherwise the
  region between the faces and the target, closed by the neighbours
  continued along their surfaces and by the target (when it is one face)
  continued along its own, is added to or removed from the body;
  B-splines continue by extrapolation, so their results are close, not
  exact.
- MitCad's own rules: the target need not cover the faces' neighbourhood
  (it is continued); a face with the target on both sides goes to the
  nearer side (the smaller region); a region that would reach past the
  body's other faces does not count (`the target passes beyond the other
  faces of the body`).
- The tangent chain also replaces faces tangent to the replaced ones,
  such as the straight sides of a slot with its round end; replacing only
  the round end needs `"tangent_chain": false`.
- Other failures: `the target does not meet the body where the faces
  are`, `the target splits the body`, `face … could not be replaced` (the
  target does not reach all of it) and, for planar faces onto a plane,
  `the target is perpendicular to face …`.

```json
{"type": "split_body", "bodies": ["F2.b0"], "tool": "yz", "offset": 20, "extend": true}
{"type": "split_face", "body": "F2.b0", "faces": ["F2:end(…)"], "tool": {"sketch": "F6"},
 "direction": [0, 0, 1], "extend": true}
```

Split body cuts each body with a plane, a face (with `extend`, the
default, grown along its surface: planes, cylinders, cones and spheres),
a body or sketch curves; a body the tool does not divide fails it. The
pieces come in order along a planar tool's normal (else in geometric
order): the first keeps the body (uid and name), the others are new
bodies of the split (`<split>.b0`, …, named `Body<n>`); later evaluations
keep the pieces' ids ([Body ids of a split's pieces](#body-ids-of-a-splits-pieces)). The cut faces are
`<split>:split` (`<split>:split(<tool face>)` for a face or body tool)
and faces cut in two get `#k`. Split Face makes one face of a region that
crosses a cylinder's or a cone's seam (mitcad#1853): the pieces the split
leaves on either side of the seam are joined, every other edge kept.

`more_tools` (a list of tools like `tool`) divides the bodies by further
tools as well, one after another: each divides the pieces it reaches and
leaves the others, and one that reaches none fails. The cells are those of
all the tools at once; `offset` and `direction` belong to `tool`.

A body tool, or the body of a face tool, may be a body of another
component when `tool_links` names where it is seen, as a combine's tools
do ([combine](#combine)); it is read there, moved into the split's
coordinates and left as it is:

```json
{"type": "split_body", "bodies": ["F7.b0"], "tool": {"body": "F2.b0"},
 "tool_links": {"F2.b0": {"source": "O1", "target": "O2"}}}
```

Split face splits the faces along the tool (the same kinds; sketch curves
swept along `direction`); the shape does not change and the pieces keep
the face's name with `#k`. Every face must be split.
