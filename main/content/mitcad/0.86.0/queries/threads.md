{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "threads",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/threads.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/threads.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `threads` | `cosmetic` (optional, false: only the cosmetic threads, the ones the view draws; a modelled thread is in the geometry, and measuring its face cost a design with modelled threads 0.3-0.6 s each time the window showed it, mitcad#878) | threads on the bodies (thread features and tapped holes): `feature`, `name`, `body`, `face`, `standard`, `designation`, `class`, `right_handed`, `modeled`, `major_diameter`, `minor_diameter`, `pitch`, a multi-start thread's `starts` and `lead` (mitcad#893), a tapped hole's thread along part of its wall its `depth` (mm from the hole's start: its offset and length, as the hole's callout gives it; the drawing sheet's hole callouts write it, mitcad#3310), and from the face `internal`, `radius`, `start`, `end` (points on the axis where the thread begins and ends; a cosmetic thread's end chamfers move them to where their cones meet the cylinder). A modelled thread whose crest lies on its face leaves pieces of the face between its grooves, and the face at the marker is measured. A modelled thread feature whose crest lies off its face (a class's diameters, a radial clearance) takes or covers all of the face along its part, leaving nothing of it (over the whole face) or only what lies outside the part, which does not show where the thread runs: it is listed with the face measured on the body before the feature, as long as the faces it made from it are on the body, and its end chamfers move `start` and `end` to where their cones meet the crest (mitcad#433, mitcad#628). A tapped hole's modelled thread whose crest lies off its wall (a radial clearance) is listed on the wall as the hole measured it before cutting the thread, as long as the thread's faces made from it are on the body (mitcad#436, mitcad#628); a result stored before mitcad#628 keeps only the walls left without any piece, and a part's wall in it is measured at the marker. A tapped hole's cosmetic thread is listed on every copy of its wall too, a mirror's or a pattern's (`F7:inst1(F3:hole0.wall)`, copies of copies and mirrored bodies too): under the hole's `feature` with the copy's `body` and `face`, its size, class, hand and part as the hole's, measured on the copy's wall from the copy's start (mitcad#2501); a modelled one's copies are in the geometry and are not listed. A cosmetic thread feature is listed on the copies of its faces the same way (`F6:inst1(F4:side(c1))`, mitcad#2537): under the thread's `feature` with the copy's `body` and `face`, its size, class, hand, part and end chamfers as the thread's, measured on the copy from the copy's own end, for the copies of a mirror or pattern whose features include the thread (or a mirror or pattern that does), or of a mirror or pattern of bodies or faces after the thread; a copy made without the thread (its feature mirrored alone, the body mirrored before the thread) is listed under no thread. A copy that a thread feature threads itself (a hole's wall's too) is listed under that feature only. Copies are listed in the order of their names |

### Feature definitions > thread

- `modeled`: build the 60° profile on the faces (ISO metric, Unified,
  tyre valve, forming screw, custom, and NPT with `taper`), the
  trapezoidal 30° one (trapezoidal, mitcad#893), or the 55° one of the
  Whitworth threads (BSW, BSF, G) and of ISO 7-1 with `taper` (R, Rc;
  mitcad#3606): flanks at 27.5° to the radius, half a pitch wide at the
  pitch diameter, flat crests and roots P/6 wide on the size's major and
  minor diameters (the standard's truncation; its rounded crests and
  roots, r = 0.137329 P, are left out), so that the thread fits standard
  mating parts. A taper pipe thread (NPT, ISO 7-1) is modelled only with
  `taper`: a straight one fails ("an ISO 7-1 thread cannot be modeled
  straight: …"). Otherwise cosmetic: no
  geometry, listed by the `threads` query (a cosmetic thread's end
  chamfers, below, and a tapering taper pipe thread's cone are cut into
  the geometry). The 60° profile is ISO 68-1's: flanks at
  30° to the radius, half a pitch wide at the pitch diameter, flat crests
  and roots on the major and minor diameters. Along the threaded part the
  material becomes the thread: removed beyond the profile, and added up
  to the crest where the face lies inside it (a shaft thinner than the
  major diameter, a bore wider than the minor one). The part ends in
  planes across the axis, and runs out through ends of the face with no
  material beyond them (a shaft's free end, a hole's mouth). A straight
  one's grooves also run out by a pitch through an end of the face beyond
  which material lies only on the material's side of the crest
  (mitcad#1300): a cone or a countersink that opens away from a hole's
  thread, a shaft's end chamfer or a neck narrowing away from its thread.
  They cut into that face as far as they reach it and fade out of it,
  with no flat, unthreaded lip at the face's end. Material past the end
  on the crest's other side (a hole's floor, a hole or shaft going on, a
  shoulder) stops them flat at the end, as does `ends` `flat`. A partial
  thread's ends inside the face run out along a chamfer's cone where
  `chamfer` asks for them (below). Threads of designs saved before keep
  their flat ends (`ends`, below).

- `taper` (`true`; taper pipe threads `npt` and `iso_taper` only,
  mitcad#733): the thread is tapered 1:16 on the diameter. Without it (a
  thread saved before) a taper pipe thread is straight, as it was:
  cosmetic only, its size's diameters, no cone, its end chamfers cut.
  The Thread panel sets it for new NPT and ISO 7-1 threads (*Tapered*).
  A tapering thread's diameters shrink by 1/16 of the length into an
  internal thread from where it starts and grows along an external one.
  It starts at the face's free end (nothing of the body beyond it: a
  hole's mouth, a shaft's end) where only one end is free, else at the
  end `location` names (`high_end` by default; a part measured from it
  starts there). Its diameters there are the size's unless given: NPT
  (ASME B1.20.1) the pitch diameter E1 = E0 + L1/16 at an internal
  thread's opening (the hand-tight plane) and E0 = D − (0.05 D + 1.1) P
  at an external thread's end, the major and minor diameters h = 0.8 P
  above and below it; ISO 7-1 the gauge diameter (the major diameter) at
  an `Rc` thread's opening and the gauge length before it at an `R`
  thread's end, h = 0.640327 P. Even cosmetic it changes the geometry:
  it cuts the cone of its minor diameter out of a bore (the tapered bore
  of a tapped pipe hole) or what lies outside the cone of its major
  diameter off a shaft, over its part, where the cone lies off the face;
  the cone's faces are named `<feature>:thread_taper(<face>)`. A modelled
  NPT thread sweeps its profile, flanks square to the axis, along the
  tapered helix (no teeth are added where the face lies inside the crest:
  they stay short, as a tap leaves them). It has no end chamfers:
  `chamfer` is left out with a warning (not refused); the `threads`
  query gives its `taper` (0.0625).

- `chamfer` (mitcad#304): `"start"`, `"end"` or `"both"`, none when
  left out: a cone cut at those ends of each face, before the profile, so
  that the first turn starts on the cone and leaves no knife edge. The
  start is the end `location` names (`high_end` by default, also for a
  thread over the whole face), the end the other one. Only free ends get
  one: ends the thread reaches with nothing of the body beyond them (a
  shaft's free end, a hole's mouth; not the shoulder under a bolt's head,
  nor a cone or countersink the grooves run out into: it is the chamfer
  already). An external thread's cone widens from `chamfer_diameter` at
  the end into the material at `chamfer_angle` to the axis, cutting off
  what lies outside it; an internal thread's (a countersink) narrows from
  `chamfer_diameter`, cutting off what lies inside it. A cosmetic thread
  gets the same cones (its only geometry), and the `threads` query starts
  its rings where a cone meets the cylinder.
  - At a modelled straight thread's end inside the face (a partial
    thread's; mitcad#1300) the chamfer is the thread's run-out: the
    grooves, and the cut of the face to the crest, go on past the end
    inside a cone at `chamfer_angle`, for an internal thread narrowing
    from the major diameter (the root, moved by a radial clearance) at
    the end to the face's diameter, for an external one widening from the
    minor diameter to the face's, so that they fade out of the face with
    no flat wall; `chamfer_diameter` does not apply there. The run-out
    ends at the face's end. Without a chamfer at that end, the end stays
    flat. A cosmetic thread's end inside the face gets nothing.

#### Feature definitions > thread > Custom and multi-start threads, modelled trapezoidal threads

- A custom thread (`"standard": "custom"`) takes its size from `custom`:
  `major` (the major diameter D) and `pitch` (P), expressions, so it
  follows parameter changes. It has no `designation` and no `class` (one
  fails: "a custom thread has no tolerance class"), and is the 60-degree
  profile of ISO 68-1 at that size: D1 = D − 5H/4, D2 = D − 3H/4, H =
  0.866025 P. The pitch must leave a core (P < 0.9238 D; "too coarse"
  otherwise). Cosmetic or modelled like a size of the table, with the
  same `diameters`, clearances, `angle`, part and end chamfers (their
  default diameter from its minor or major diameter). Without `custom`
  the feature fails ("a custom thread needs its size"), and `custom` on a
  standard size fails. The `threads` query lists it with `standard`
  `custom` and `designation` `<D>x<P>` (`12x3`). A tapped hole takes the
  same `custom` in its `thread` (its bore D1).

- `starts` (an expression, a whole number from 1 to 64; 1 when left
  out): a modelled thread's number of starts. Its grooves are evenly
  spaced round the axis, a pitch apart along it, each on a helix of lead
  `starts` × P: the first is placed as `angle` says, rising a lead a turn,
  the others are it turned by 360°/`starts`. In every section through the
  axis its profile is a single-start thread's of the same pitch. A
  designation with a lead gives its own starts (`Tr10x4(P2)`: 2, lead 4);
  `starts` may only repeat it ("Tr10x4(P2) has 2 starts …"). Any size
  takes `starts`; the Thread and Hole panels offer it for Custom. The
  `threads` query gives a multi-start thread's `starts` and `lead`.

### Import and export > .f3d import with the timeline

| Field | Meaning |
|---|---|
| `design` | the document of an `.f3z` package (its label or the part after `!`); when left out, the root design its `Manifest.json` names, else the one with the longest timeline |
| `dump` | an external dump (JSON, `core/import/SCHEMA.md` §2) replayed instead of the file's own design streams; the file still gives the bodies |
| `no_verify` | do not check the replay against the ASM history (and take only first guesses) |
| `no_fallback` | leave items that cannot be replayed out instead of using the file's bodies |
| `no_compare` | compare the final bodies by volume only, not by surface deviation |
| `geometric_tolerance` | mm, greater than 0 (default 0.01; the application's Preferences, General, *Import tolerance*, which shows it in the unit of Default units for new designs and passes it here in mm, mitcad#2787): how far the replay's geometry may be from the file's where no exact result is (mitcad#224). The decoded edges, faces and vertices are looked for in the replay within 0.001 mm first (a fillet's edge by its middle, ends, or circle centre, radius and plane), then within this tolerance; a match found so keeps the uniqueness rules, counts as `read` where the input was decoded and the match is unique, and the item's report gives its `geometric_deviation`. It is also the distance within which an item's new faces must lie on the file's in the history's geometric check (`core/import/docs/f3d-fallbacks.md`), and the distance a sketch's solved points may lie from the file's where the sketch's regions stay the file's (mitcad#396; else 1e-4 mm); volume and area checks keep their relative tolerances |
| `retry_bodies` | `keep` (default), `replace` or `ask` (mitcad#283): what a retry of an item on the file's stored state before it does with the replayed bodies that match that state (exactly, or within `geometric_tolerance`). `keep`: they stay, parametric, and only the bodies that differ are brought to the state (nothing differs: no retry, and the item takes the file's bodies if it fails); `replace`: the stored bodies replace them too; `ask`: the user is asked through the document's job (`JobControl::question`, `answer`) the first time a retry would replace a body that matches, and the answer holds for the rest of the import, its tries and the documents it refers to (kept without a job). See *Retries on the file's exact state* in `core/import/docs/f3d-fallbacks.md` |
| `time_limit` | seconds; after them the remaining items take the file's bodies without trying definitions |
| `own_start_time_scale` | a factor above 0 (default 1; mitcad#847) on the time an item is first tried from its own start, the state before the operations no item names right before its own (half of the item's 60 s): the checks of a debug build give its slowdown (`mitcad-cli import-f3d --own-start-time-scale`), so that an item that gives its state that way does not hang on the build or the load beside it. It scales a thread's sizing offset's 2 s too (mitcad#874), the other short time of a route tried first. The item's other routes keep their times. Passed on to the documents the design refers to |
| `hang_limit` | seconds without progress after which the import is taken to hang in the geometry kernel (a new document only; the import makes progress between kernel calls, also in its own long loops, so only a kernel call that does not return counts, mitcad#82): the import runs on a thread of its own and is run again with the item it hung on taking the file's bodies (hung comparing the final bodies: by volume only; elsewhere: the stored bodies without the timeline); the report warns. The try given up stops once its kernel call returns (before its next item or definition; a definition's long kernel operations stop inside) and its result is dropped (mitcad#71) |
| `text` | `import_f3d_timeline` returns a readable report |
| `report_path` | also write the JSON report to this file |
| `list` | `import_f3d_timeline` only lists the designs: `{"designs": [{"label", "items"}]}` |
| `memory_limit` | MiB the import may take besides the process's own limits (mitcad#80): low on memory (85 % of the tightest limit, or from 50 % on growing so fast that it would get there within 0.1 s; always watched), the import cuts the definition being tried short and tries no more until the memory recovers; those items take the file's bodies, and the report's `low_memory` (`item`, `name`, `memory`, `items`) and a warning say so (`core/import/docs/f3d-performance.md`, *Memory*) |
| `threads` | how many threads the import uses at once (mitcad#95, mitcad#103; default 1, the application gives the logical cores up to 8): workers evaluate the definitions ranked after the one being evaluated, each on its own copy of the document, and the import takes their results in rank order; the file's bodies are read and the history's bodies built ahead of the replay on the same threads; the documents the design refers to are imported side by side, as many at once (mitcad#2449). It is the same import as with one thread, only faster (`core/import/docs/f3d-performance.md`, *Definitions evaluated in parallel*, *Work beside the replay*, *Documents of an assembly imported side by side*) |
| `learn` | a directory for the learning dump (mitcad#96): one JSON line per modelling item with its raw record, its candidates and the one the history accepted (`core/import/docs/f3d-learning.md`, *Learning the undecoded inputs*); `MITCAD_IMPORT_LEARN` when left out |
| `references` | folders searched for the documents the design refers to (its components of other documents, mitcad#196), besides the reference folder next to it (`<design> vN.refs`): see *Components of other documents* below |
| `reference_files` | files of documents the design refers to, by the documents' URNs (`{"urn:…?version=2": "C:/…/Part v2.f3d"}`; the application's file dialogs); their folders are searched too |
| `skipped_references` | URNs of documents the user chose not to give: reported `skipped` rather than `missing` |
| `no_references` | the components of other documents stay empty (no document is imported) |
| `list_references` | `import_f3d_timeline` only lists the documents the design refers to and where their files are, importing nothing: `{"documents": [{"document", "name", "version", "occurrences", "file", "design", "found", "note", "parent", "depth"}], "folders", "warnings"}`; documents found are followed into their own references (`parent`: the URN of the document that refers to one) |
| `accept_deviations` | which items whose decoded definition builds a result that deviates from the file's stay parametric with it (mitcad#379; see *Deviating results kept at import* below): `true` or `"all"` every one, an array of timeline indices (`[88]`) or `"88,93"` those; left out, `false` or `"none"` (the default): none, they take the file's bodies. Not passed on to the documents the design refers to |
| `count_items` | `import_f3d_timeline` only counts the timeline items the import with the same options (`design`, `dump`, `references`, `reference_files`, `no_references`) replays, importing nothing (mitcad#2635): the design's and those of each document it refers to that the import imports, found and planned as the import plans them and each counted once however often and on whatever level it is referred to: `{"items": <sum>, "designs": [{"file", "design", "items"}]}`, the design first, then the documents depth first in the design's order. The application's import process prints the sum as the progress dialog's total; `mitcad-cli import-f3d --count-items` |

## Thread depth and fade

**A tapped hole's thread depth.** A [hole](#hole)'s `thread` with
`length` runs that long from where the hole's wall starts (the hole's
start, or the bottom of its counterbore, countersink or counterdrill),
`offset` further down when given; without `length` it runs along the
whole wall. The drill keeps its own `extent`: an M6 countersunk hole
`{"type": "distance", "depth": 15}` with `"thread": {"designation":
"M6x1", "length": 10}` is drilled 15 deep and threaded 10. The `threads`
query lists a cosmetic thread over its part only, a modelled one is cut
over it, and the hole callout gives the thread's depth (`offset` +
`length`) and then the drill's (`M6x1 - 6H ↧ 10`, `Ø4.92 ↧ 15`). Holes
saved before are unchanged: a stored `length` and `offset` (an
import's) are read and written as they were.

## Threads query: a thread ends at its undercut

The `threads` query (the view's cosmetic threads, the drawings' thread
representation by ISO 6410) ends a thread with an
[undercut](#thread-undercuts-from-public-tables-mitcad3137) where its
threaded part ends. Where the thread's part reaches the face's end at an
end with an undercut, the groove takes the face's last `width` there, and
`start` or `end` lies `width` short of the face's end: an M6x1 thread
over a face 30 long down to a shoulder, with ISO 4755's undercut (3
wide), is listed 27 long. Where the part ends inside the face, the groove
lies past it and the thread keeps its end. A tapped hole's recess at its
deep end likewise: an M10x1.5 thread over a wall 20 long with the short
recess (5.6 wide) is listed 14.4 long.

## Drawings

`export_drawing` (mitcad#471, `api/drawing.rs`, `crate::drawing`) writes
the bodies at the marker as a drawing on a sheet: orthographic views with
hidden lines removed, the overall sizes of the views, the diameters of round
holes, a hole table with their threads and a title block, as a PDF, SVG, DXF or
DWG file. The views come from the kernel (`Kernel::project_view`: OCCT's
hidden line removal, `geometry/include/mitcad/geometry/drawing.hpp`), the
holes from `Kernel::round_holes`, their threads from the `threads` query.
A tangent edge is an edge between faces that meet smoothly (normals within
0.001 rad all along it, a fillet's edges) however the body was made: the
projection finds them on a copy of each body before it projects
(mitcad#1438; OCCT's hidden line removal goes by the continuity stored on
an edge, which edges made by later fillets, booleans and imports lack, so
such edges were drawn as visible edges with `tangent_edges` false). Seams
and edges between faces of one surface are not drawn at all, also where
the operation that made them stored them as smooth edges (a sweep's seams,
mitcad#2447). The projection measures the angle between the faces'
normals itself where OCCT's own test finds no tangency: that test compares
derivatives taken in each face's parameters, and took the boundary of a
free-form fillet running slantwise through them (where two tori meet) for
an edge at an angle, drawing half of a fillet's boundary as a visible edge
(mitcad#2447). An edge between faces meeting smoothly that OCCT's contour
search takes for a face's outline is drawn as a visible edge only where it
is one, the face's normal square to the view along it (as where a torus
meets a cylinder seen end on); the same fillet's boundary was taken for
its faces' outline in views from above and from the side (mitcad#2447).
The polygonal projection (the quick path and reduced views) follows the
same rule chord by chord: a chord of such an edge is drawn as a part of the
outline only where the faces' normal along it comes within the
triangulation's angle of square to the view (where the outline crosses the
edge, or runs along it up to a fillet's tip; where a fillet's normal next to
its tip points elsewhere than its neighbour's, the neighbour's counts); next to the point where a fillet runs out to a point, its sliver
triangles had made short pieces of 0.3 to 0.4 mm that were neither an
outline nor a sharp edge (mitcad#2510).
The other way round, a seam or an edge between faces meeting smoothly that
lies on a face's outline (the face's normal square to the view all along
it, within 0.0001) is drawn as the outline it is where the contour search
left it out and no outline it found inside the faces runs along it: a
shaft whose round face is split in two halves along its length (as many
imported bodies are), or whose seam lies on its outline, lost its outline
lines, wholly or in parts, in a projected view of an assembly where they
lay on the halves' boundary within rounding (mitcad#2539, GitHub #729).
The polygonal projection does the same chord by chord: a chord of such an
edge along which the faces' normal is square to the view (within about
half a degree) is drawn as the outline. Where a fillet runs out to a point
on the outline (the crotch of a Y tube seen from the side), the outer
contour had lost its last half millimetre or so next to the tip without
tangent edges. The polygonal projection also never hides a piece of the
outer contour: a hidden piece of a sharp or outline line between two seen
lines is drawn seen where lines along the view just beside its ends and
middle, all on one side (twice the triangulation's deviation), meet no
face of the bodies, as only beyond the outer contour; a hidden line that
only comes near the contour (a tube's bottom circle past the point where
it touches the tube's outline) stays hidden. That algorithm tests a segment against the
plane of every triangle in front of it but those it is a side of, and
where the outline runs over a smooth edge onto the next face (from a tube
onto the fillet between two tubes, in a Y tube's isometric view), the next
face's triangles hid short pieces of it, drawing the outer contour broken
(mitcad#2612, GitHub #760).

Threads by ISO 6410 (`convention::with_threads`): every thread the `threads`
query lists on a body a view shows, modelled or cosmetic (a hole or a shaft
with a thread's designation and no flanks), is drawn by convention instead
of its geometry. In a view across its axis the crests (an external thread's
major diameter, an internal one's minor) are drawn with the visible pen,
the roots with the narrow one, and the thread's end with a visible line
across the major diameter where no face ends it; looking along its axis the
crest circle is drawn whole and the root circle as a narrow three-quarter
arc (open at the upper right). The thread's own lines (crests, helices,
flanks, the curves where its end chamfers cut them) are left out; the
faces' edges across the thread stay (its end faces, a groove's), and in
a pictorial view the circles about its axis. Only lines on the thread's
own surface are left out, not everything of the threaded body that its
outline covers (mitcad#1145): across the axis, a straight line goes when
both its ends lie on a crest's or a root's radius on one side of the axis,
and a curve when it runs like a helix (it turns back across the axis only
on the thread's outline, between the root's and the crest's radius, and
in a view square to the axis runs one way along it); curves that lie on
one circle and together go a quarter of the way round or more (a cross
hole's edge, in pieces where the thread's faces cut it) stay. In a
triangulated view, which gives a helix as straight pieces and arcs, a
straight piece goes when it starts on a crest's or a root's radius or
continues the thread's lines end to end. Looking along the axis, circles
(and the spirals where an end chamfer cuts the flanks) from the root's
radius to the crest's go, and an external thread's end chamfer circle a
thread's depth inside the minor diameter; a narrower bore below a tapped
hole and a flat's chord stay. So a cross hole, a socket, a flat or a
keyway on the threaded body is drawn as the kernel drew it. Only the threaded body's own
lines are left out and replaced: the kernel's projection records each
line's body (`ViewEdge::source`, the index of the shape among those
projected; OCCT's hidden-line removal is asked for each shape's lines on
their own), so every other body's lines (a nut's bore and faces, a pin in
front of the thread) stay as the kernel drew them. Hidden-line removal: each part
of the convention's lines takes, along the axis, the visibility the
kernel's hidden-line removal gave the lines it replaces, so where a nut, a
wall or another body hides the thread its lines are hidden (dashed when the
view shows hidden edges, else left out); end on, the crest and root circles
each take that of the lines near them. A view at an angle to the axis
(isometric; ISO 6410 has no pictorial representation, so the simplified one
ISO 128 allows there) draws the thread on its cylinder the same way: the
crests' outlines wide, the roots' narrow, and where no face ends it the
thread's end as the half of its crest circle the eye sees. A taper pipe
thread (the query's `taper`) is drawn with its crest and root lines
following the taper from the diameters where it starts: an external one
widens away from its narrow end, an internal one narrows away from its
mouth (which end, from the lines it replaces, else from the face that ends
it); end on, its circles are those where it starts.

## Pulleys

| Field | Value |
|---|---|
| `kind` | `toothed` (a pulley), `idler` (smooth, for the belt's back or as a tensioner), `toothed_idler` (teeth on a bearing bore) |
| `profile` | `gt2_2mm`, `gt2_3mm`, `htd_3m`, `htd_5m`, `t5`, `xl`: needed with teeth; optional for an `idler` (the belt's pitch, and the check that two pulleys share a belt) |
| `plane`, `center` | where the axis meets its plane (the plane's normal), in the plane's coordinates. Not with `belt_with` |
| `angle` | turns the pulley about its axis: tooth 1 is centred on the plane's x axis without it; the keyway and the first set screw lie in this direction. Not with `belt_with` (refused: `belt_with.angle` places the pulley, its teeth then start on that plane's x axis) |
| `teeth` | the toothed kinds' number of teeth: whole, from the profile's minimum (12 for HTD 5M, 10 for the others) to 1000 |
| `diameter` | an `idler`'s running diameter (instead of `teeth`) |
| `belt_width`, `clearance` | mm; the toothed (running) width is `belt_width + clearance`, the clearance 1 mm without it |
| `pitch_correction` | mm added to the outside diameter (a pitch-diameter correction, e.g. for backlash), at most a quarter of the pitch either way; 0 without it. The belt's values keep the nominal pitch diameter |
| `flanges` | `sides` (`none`, `one`, `both`; `both` without it), `diameter` (more than the outside diameter; optional, mitcad#656: without it the outside diameter plus, all round, the profile's groove depth and 1 mm, MitCad's default; the outside diameter plus 2 mm without a profile), `thickness`. One flange lies on the plane's side, away from the hub |
| `hub` | `diameter` (optional, mitcad#656: without it the bore (a seated pulley's too) plus a wall all round of 2 mm, or of a set screw's tap drill when that is more; half the root diameter without a bore, at least two walls), `length`: after the toothed part and the second flange, away from the plane |
| `bore` | `{"type": "plain", "diameter": d}` or `{"type": "thread", "thread": {"designation": "M8x1.25"}}` (the size's minor diameter, its tap drill), through the whole pulley; it stays 0.5 mm inside the groove bottoms (an idler's running face) with its keyway |
| `keyway` | a DIN 6885-1 (form A) keyway in a plain bore of 6 to 230 mm, at the pulley's `angle` |
| `set_screws` | `count` (1 to 4, 90 degrees apart from `angle`), `thread` (a tap drill of that size, radial from the axis through the hub; listed as cosmetic threads by `threads`), `position` (mm from the hub's outer end along the axis; the hub's middle without it). Needs a hub |
| `belt_with` | `{"pulley": "F3", "center_distance": 80, "angle": <angle>}`: in the plane of an earlier pulley feature of the same component, at `center_distance` from its centre in the direction `angle` (from its plane's x axis; 0 without it), for one belt round both. The two share the belt profile (an idler without one takes the other's); their pitch circles must not overlap |
| `seat` | on a shaft instead of `plane` and `center` ([Seats on shafts](#seats-on-shafts), mitcad#578): the pulley's plane (where its first flange starts) at the seat's offset along the shaft, running along the shaft from it; not with `belt_with` (a pulley running with a seated one lies in its plane). Without `bore` the bore is plain, the shaft's diameter plus `bore_clearance`, and follows the shaft (a `keyway` in it too); a `thread` bore stays the thread's; a plain `bore` of its own is refused |
| `bore_clearance` | mm added to the shaft's diameter for a seated pulley's plain bore (0 without it; a printed fit 0.2, say); only with `seat` and without `bore` |
| `operation`, `participants` | as an extrusion's |

## Tables on drawing views

| `type` | Picks | What it is |
|---|---|---|
| `hole_table` | none, or one point: its origin | the round holes of the bodies the view shows that the view sees end on (`Kernel::round_holes`, with the threads of the `threads` query, as File › Export Drawing finds them), where it shows them (in a detail's circle, beside breaks, behind a section's plane), tagged in the view beside each hole and listed |
| `parts_list` | none | the components the view shows, each once with how many of its occurrences the view shows, and the parts to buy of what it shows (purchased items of designs, a printable bearing's balls, mitcad#2941: [Purchased items of a design](commands.md#purchased-items-of-a-design-mitcad2913)); numbered |
| `balloon` | one: an edge or a face of a component's body | that component's number in a parts list, in a circle on a leader to the pick |
