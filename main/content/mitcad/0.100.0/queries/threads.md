{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "threads",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/threads.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/threads.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `threads` | `cosmetic` (optional, false: only the cosmetic threads, the ones the view draws; a modelled thread is in the geometry, and its faces are not measured then); `linked` (optional, false: the cosmetic threads of linked bodies and library components instead of the design's own, [The threads of linked bodies](linked-designs.md#the-threads-of-linked-bodies)) with `bodies` (optional: of these bodies only) | threads on the bodies (thread features and tapped holes): `feature`, `name`, `body`, `face`, `standard`, `designation`, `class`, `right_handed`, `modeled`, `major_diameter`, `minor_diameter`, `pitch`, a multi-start thread's `starts` and `lead`, a tapped hole's thread along part of its wall its `depth` (mm from the hole's start: its offset and length, as the hole's callout gives it; the drawing sheet's hole callouts write it), and from the face `internal`, `radius`, `start`, `end` (points on the axis where the thread begins and ends; a cosmetic thread's end chamfers move them to where their cones meet the cylinder). A modelled thread whose crest lies on its face leaves pieces of the face between its grooves, and the face at the marker is measured. A modelled thread feature whose crest lies off its face (a class's diameters, a radial clearance) takes or covers all of the face along its part, leaving nothing of it (over the whole face) or only what lies outside the part, which does not show where the thread runs: it is listed with the face measured on the body before the feature, as long as the faces it made from it are on the body, and its end chamfers move `start` and `end` to where their cones meet the crest. A tapped hole's modelled thread whose crest lies off its wall (a radial clearance) is listed on the wall as the hole measured it before cutting the thread, as long as the thread's faces made from it are on the body. A tapped hole's cosmetic thread is listed on every copy of its wall too, whatever feature made the copy: a mirror or a pattern (of the hole, of faces or of bodies), a `move` with `copy` or a `derive` (so on a mirrored component's body too), through copies of copies (`F7:inst1(F3:hole0.wall)`): under the hole's `feature` with the copy's `body` and `face`, its size, class, hand and part as the hole's, measured on the copy's wall from the copy's start; a modelled one's copies are in the geometry and are not listed. A copy a pattern scales (a Size per Step's) is listed at the size it is built with: the size of the thread's series at or below its major diameter times the copy's factor (an M10 hole's copies at 90 %: M9x1.25, M8x1.25, M7x1), with that size's `designation`, diameters and `pitch`, a custom thread's major diameter times the factor at its pitch, named `<major>x<pitch>`; a thread with no size that small is not listed on that copy (the pattern makes no such copy of a hole). Copies that are not scaled are listed at the hole's size. Where a pattern steps the thread's length, its offset, its starts or a custom thread's major diameter or pitch for a copy of the hole, or a table pattern's row sets them, the copy is listed with those values, as its hole callout writes them. Every thread is listed where its body is after later moves and scales, at the size it has there ([The thread of a body scaled after it](#the-thread-of-a-body-scaled-after-it)). A cosmetic thread feature is listed on the copies of its faces the same way (`F6:inst1(F4:side(c1))`): under the thread's `feature` with the copy's `body` and `face`, its size, class, hand, part and end chamfers as the thread's, measured on the copy from the copy's own end, for the copies of a mirror or pattern (a table pattern too, but for a row that leaves the thread out) whose features include the thread (or a mirror or pattern that does), of a mirror or pattern of bodies or faces after the thread, and of a `move` with `copy` or a `derive` after it (so on a mirrored component's body too), through copies of copies; a copy made without the thread (its feature mirrored alone, the body mirrored, moved or derived before the thread) is listed under no thread. A cosmetic thread feature that a pattern or mirror repeats alone is listed on each face it puts the thread on, a face at the place of the thread's own moved there (another hole of an earlier pattern of the plain hole), under the thread's `feature` with that face's `body` and `face`, and on the copies of those that a later mirror or pattern of bodies or faces makes. A copy that a thread feature threads itself (a hole's wall's too) is listed under that feature only, and so are the copies made of it after that feature. Copies are listed in the order of their names |

## The thread of a body scaled after it

A thread of a thread feature or a tapped hole goes with its body through a
`move`, an `align`, a transfer to another component and a `scale` after
it. Its size there is one for the `threads` query, `cam_holes`,
the callouts, the parts placed in the hole and the bolts of a simulation:

- **Its size** goes by the scale across its axis, all scales since the thread
  taken together. At most 5 % smaller or larger, the thread keeps the size it
  was given: a body scaled by 1.02 for a material that shrinks still has its
  M6. By any other scale it has the size a pattern's copy scaled so has: the
  size of its series at or below its major diameter times the scale (an M6
  at 1.5 times is an M9x1.25, at 1.25 times an M7x1), a custom thread its
  major diameter times the scale at its pitch.

- **Its length**, its offset and its `depth` go by the scale along its axis.

- **No thread** is listed on a face that a scale left not round, nor where
  the series has no size that small.

- `radius`, `start` and `end` are those of the body as it is. The geometry of
  a modelled thread is scaled with the body, its pitch too, and is not cut
  again at the new size.

- A joined body's threads have the scales of the body they were on before
  the join and those of the joined one after it. The `threads` query lists
  them on the joined body, callouts on it give them, and a screw whose shank
  was threaded before it was joined to its head is known by its thread; a
  body that a threaded one was only cut out of has none of them. The thread
  of a thread feature or a tapped hole is listed on the body that its own was
  joined to, or on each piece of a split one that has some of it: as long as
  what the join left of its face, a part of the face where it was, measured
  from the ends the face had before. So it is on the body that another was
  joined to, and on a copy of the face whose body, or the original's before
  it was copied, was joined. A straight cosmetic thread on a part of its
  face stays in place, too, where another feature, such as an `extrude`,
  closed or cut off the end of the face it is measured from: it loses what is
  gone of the face. The copy of a thread with an undercut there starts past
  the undercut, as the original does. A cosmetic tapering thread, over its whole face or a part of it, is
  as long as what a `combine`, an `extrude` or another feature left of its
  cone, at its place, and so is a copy of it, whatever became of the
  original's. Where the end it starts at is gone, `start_major_diameter` and
  `start_minor_diameter` are its diameters where it starts now, and
  `gauge_length` counts from there; it is 0, with the major diameter there as
  `gauge_major_diameter`, where the gauge plane is gone too. A copy has what
  its pattern scaled it by and, besides, what the bodies were scaled by; a
  pattern of features builds its copies again, so a scale before it does not
  count for them.

- A part placed with its options has no results to read: its threads go by
  its `scale` features of the same factor every way, and have no known size
  after an uneven one.

## Interference

| Query | Fields | Result |
|---|---|---|
| `interference` | `bodies` (default all; each a body uid, every placement of the body, or `{"body", "occurrence"}`, the body where that occurrence path places it, by ids or names), or `name` (a kept interference check: its bodies, all when it has none), `min_volume` (mm³, default 1e-6), `threads` (whether mating threads are recognised, [Interference of threaded joints](#interference-of-threaded-joints); left out: as the kept check has it, else true), `motion` with its own fields (checked while the design moves: [Interference over a motion](#interference-over-a-motion)) | `bodies` (count of the placements checked), `pairs`: `a`, `b` (body uids), `names`, `volume`, and where a component places either body `occurrences` (the two paths by ids, `""` for a root body) and `occurrence_names` (the same by names), and unless `threads` is false `kind`, `excused_volume`, `remaining_volume` and, where there are any, `threads` and `diagnostics`; `accepted`, only when the design has [accepted overlaps](#accepted-overlaps); `uncomputed` (the same fields without `volume`), only when there are [pairs whose overlap could not be computed](assemblies.md#pairs-without-a-computed-overlap); `warning` (text for an agent) when there are such pairs, or when no `bodies` were given and the design's bodies make more than 1000 pairs |

## Interference of threaded joints

| Field of a pair | Value |
|---|---|
| `volume` | the whole overlap, as without the recognition, mm³ |
| `excused_volume`, `remaining_volume` | what of it lies in the rings of matching threads, and what is left; they add up to `volume` |
| `kind` | `thread_mismatch` when two of its threads differ, else `solid` when more than `min_volume` is left, else `thread`: a threaded joint and no interference |
| `threads` | the pairs of threads that mate, each with its `external` and `internal` thread, its `status`, `differs` (`mismatching`) or `explanation` (`unsupported`); left out without any |
| `diagnostics` | in words, why threads of the two bodies could not be compared or taken off the overlap; left out without any |

- **Copies of a thread.** A Thread feature's thread is on every copy of its
  face made after it that the `threads` query lists: a pattern's, a
  mirror's, a Move with Copy's and a Derive's, so on the mirrored component
  of a threaded part with no plane of symmetry too. A copy
  made before the thread has none: its overlap is an ordinary interference.
  A modelled thread counts on these copies too, which the `threads` query
  does not list: where each copy has it, with the moves of the body before,
  between and after the copies.

- **Scaled and joined bodies.** A modelled thread whose body was scaled after
  it is compared at the size the `threads` query lists for it there (M10x1.5
  in a body scaled by 2: M20x2.5; within 5 % its own size), at its place and
  length in the scaled body. One whose body was joined to another is on the
  joined body, with the moves and scales of each before and after the join.
  Its teeth are the ones that were cut, scaled: what of them reaches past the
  size it is compared at stays in the overlap. A Thread feature's and a
  tapped hole's cosmetic thread, and the threads of a linked body and of a part
  made with options, cosmetic and modelled, are found so too: a cosmetic one is as long as what
  the join left of its face, and one whose face the join took whole is none of
  the joined body's.

- **Scaled copies.** On a copy a pattern makes at another size (a Size per
  Step, a `scale`) a cosmetic thread has the size of its series that suits
  the copy, as the `threads` query lists it (M10x1.5 at 90 %: M9x1.25; a
  custom thread its own major diameter scaled, at its pitch), and is
  compared by that size. So have the copies of a linked body and of a part
  made with options. A copy of a scaled copy goes by the size the thread was
  given and both scales.

Code: `core/model-api/src/thread_joints.rs` (the pair's fields),
`core/model/src/thread_mates.rs` (`mate`, `differing`: what two threads are
to each other and their ring), `core/model/src/document/cosmetic_threads.rs`
(`Document::mating_threads_on`, `LinkedThreads`),
`core/model/src/document/thread_ends.rs` (how far a thread reaches into a
cone; `Kernel::end_cones` and `Kernel::faces_along` read the body),
`core/model/src/document/threads.rs` (`Document::threads_listed`, the
`threads` query's), `Kernel::without_rings` and `analysis::without_rings`
(`geometry/analysis/src/interference.cpp`). Tests:
`cli.interference_cosmetic_threads` (a plate and a rod: matching, partly
threaded, chamfered, custom, differing, off the axis, blind, linked,
patterned, mirrored, copied at another size, joined and scaled, and failed), `cli.interference_modeled_threads` (one and two modelled threads,
their pitch, turn and own diameters, countersinks, chamfers and flat ends,
a cone past a partial thread, a long cone, a fade, copied, moved and linked
ones, copies of moved and of linked ones), `core/model-tests/analysis/src/thread_joints_6575_tests.rs` and
`thread_ends_6703_tests.rs`, `thread_joint_copies_6615_tests.rs` (copies of
a linked body), `thread_moved_copies_7036_tests.rs` (copies of a moved body),
`threads_in_scaled_bodies_7416_tests.rs` (scaled and joined bodies, linked
ones and cosmetic threads too),
`thread_joint_placed_7255_tests.rs` (a linked design's one component placed
away from its origin), the unit tests of the three model files, `geometry.analysis`
(`test_rings_taken_off_an_overlap`), and the panel's (`app/COMMANDS.md`,
"Interference: threaded joints and thread mismatches").

## Interference over a motion

| With a motion | Fields | Result |
|---|---|---|
| `interference` | `motion`: `{"study": name}`, or `{"joint": uid or name, "motion": "rx" \| "ry" \| "rz" \| "tx" \| "ty" \| "tz" (default: its first free one), "occurrence": a flexible occurrence's path, "from", "to"}` (mm or radians, or expressions; default: the joint's limits); `clearance` (mm, default 0: collisions only); `steps` (1 to 10 000, at least 48 are used: how many equal steps the search begins with; it does not change what is found); `time_limit` (s, default none); and `bodies`, `name`, `threads` and `min_volume` as [without a motion](#interference) | `bodies` (count), `motion`, `clearance`, `clear`, `pairs`, `overlapping`, `accepted`, `touching`, `unchecked`, `least`, `checked`, `of`, `positions`, `stopped`, `check` (below) |

**Kept in the document.** `add_analysis` takes `motion` (the joint by its
uid), `clearance` and `checked` beside `bodies` and `threads` of a [kept
check](#kept-interference-checks); the query's `check` is
such a definition, ready to be kept (one kept without `checked` has no
`changed`, below). The `interference` query by `name` runs
it over its motion again. `checked` holds the state of the design it was run
on, and the `analyses` query then has `changed`: whether the bodies, the
components' places and whether they are grounded, the
motion or what moves with it differ from that state. Moving the checked
joint itself is no change, nor is saving the design and opening it again; a
design opened and not recomputed yet says `false`. For a check in one flexible `occurrence` it is
the joint in that occurrence that is no change; moving it in its own component, which moves
the component's other occurrences, is one. A check whose joint or study
is gone has its `error` in words.
A check over a whole turn without limits is kept
with where the turn began, `start` in its `motion` (the query's `check` has
it, `add_analysis` and `edit_analysis` write it where it is missing), so it
goes over the same range again wherever the joint is driven.
Making an occurrence flexible or rigid is a change, and so is moving a free
part or a free joint of a flexible occurrence that the check does not move
itself. Moved by a drag, the checked joint is no change either, when the
parts it moves are held to something grounded or to the design's own
geometry.

## Accepted overlaps

| Command | Fields | Result |
|---|---|---|
| `accept_overlap` | `pairs`: `a` and `b` of each, a body as the `interference` query takes it (a uid or `{"body", "occurrence"}`); `note` (why it is meant; may be `""`, but an agent must give one); `every` (default false: the two placements given; true: every placement of both bodies); `volume_limit` (percent, default 10), `depth_limit` (mm, default 0.01); `threads` (default true, as the query's) | `accepted`: each overlap accepted, `id`, `names`, `note`, `volume`, `depth`, `volume_limit`, `depth_limit`, `every`; undo step `Accept Overlap` / `Accept 3 Overlaps` |
| `edit_accepted_overlap` | `id`, and any of `note`, `volume_limit`, `depth_limit`; the rest stays | `accepted`, as above; undo step `Edit Accepted Overlap`, none when nothing changes |
| `remove_accepted_overlap` | `ids` | none; undo step `Stop Accepting Overlap` / `Stop Accepting 3 Overlaps` |

The query's `accepted` lists the overlaps accepted in the check, each with
the pair's fields and `state`:

| `state` | The two bodies |
|---|---|
| `accepted` | overlap, within the limits; `depth` is the depth now |
| `gone` | overlap no longer |
| `threads` | overlap only where their threads mate; the pair is in `pairs` as a threaded joint |
| `uncomputed` | are among the pairs that could not be computed, so are not accepted |
| `broken` | a body is not in the design at the timeline marker, or not placed where it was; it has the name it had |

#### Feature definitions > Patterns > table_pattern

The `threads` query lists a tapped hole's thread on a row's copy with the
row's length, offset and custom size, and a cosmetic Thread feature on each
copy of it or of its body, but for a row that leaves the thread out. A hole
callout on a row's copy of a hole writes the row's sizes, and counts
the copies of the same sizes ([Hole callouts and the reference
look](drawing-annotations.md#hole-callouts-and-the-reference-look)).

#### Feature definitions > Patterns > Fillets and chamfers among the features

A `fillet` or `chamfer` may be among the `features` of a pattern or
mirror, usually with the features whose edges it rounds:

- A `thread` among the features is repeated alike on the copies of the
  faces it threads. Its faces' copies are found by name; where none was
  copied (a pattern of the thread alone) or no body has a copy by its name
  (a mirror of a hole, its pattern, its thread and the thread's own
  pattern), on the cylindrical faces at their places: the same radius, the
  moved axis and ends (within 1e-4 mm). A modelled copy is turned as the
  original moved there (its helix where the moved helix lies, not the
  original's `angle` about the copy's own axis), and a mirror's modelled
  image is left-handed. A
  cosmetic copy keeps the designation, also in a mirror. The `threads`
  query lists a cosmetic thread on the faces found by their places too
  ([A thread patterned
  alone](holes-machine-elements.md#a-thread-patterned-alone)).

### Feature definitions > Pattern increments, boundary and overrides

- **`size_step`** (percent, a plain number; slots `direction1.size_step`,
  `size_step`, `axis2.size_step`): copy k along the direction is
  (p / 100)^k of the original's size (90: 100, 90, 81, 72.9 %; 120: 100,
  120, 144, 172.8 %), scaled about its centre as `scale` scales (the
  first object's centre of mass carried to the copy). In a grid the
  factors of the directions multiply, and with `scale` and `scales` they
  multiply too; those keep their linear formula. 100 (or left out)
  changes nothing. 0 or less, where the direction has copies, makes no
  valid copy: the pattern makes none (its elements are the original
  alone) and warns `the size per step must be more than 0 %, so the
  pattern makes no copies`. Fillets and chamfers, faces and components
  are not scaled, as with `scale`. A `thread` feature patterned with the
  feature it is on is cut again at the size each copy takes ([Thread
  features on copies of another
  size](holes-machine-elements.md#thread-features-on-copies-of-another-size)).
  Copies of features with no `scale` or `scales` are
  scaled about where the first original's tool meets the face or sketch
  plane it starts on, carried to the copy, not about its centre of mass:
  a hole's start on its face (the middle of its starts), a sketch
  profile's extrusion's centre of mass put on its start plane (the
  sketch plane, or that moved by a start offset). A smaller copy of a cut
  so still opens its face, and a smaller boss still stands on it. A
  hole's copy is built again where the copy puts it: its start on the
  face, its own depth and extent (a hole through the plate stays
  through), its diameter (and a counterbore's, countersink's or
  counterdrill's) times the copy's factor, whatever `compute` is. So is
  a hole whose size a thread, a press fit or a nut pocket sets, or with a
  `cut_scope`: a tapped hole's thread takes the size of its series (UNC
  stays UNC, a coarse metric pitch the coarse pitch, a fine one the
  nearest fine pitch, of [ISO 261's clause
  5.4](holes-machine-elements.md#finer-metric-pitches-of-iso-261)
  only for a thread of it) at or below its major diameter times the factor,
  its bore that size's minor diameter (a custom thread's major diameter
  times the factor at its pitch); a press fit keeps its `interference`
  at the scaled nominal diameter; a nut pocket's `across_flats` is
  scaled, its `depth`, `offset` and `slot` its own; a hole with a
  `cut_scope` is sized by the bodies of its component the copies cut. A
  scaled copy that cannot be built at its size (a thread with no size of
  its series that small) is left out with `copy <n> is left out: …`
  (`its thread has no standard size as small as the scaled copy in the
  same series`); the rest builds. The `threads` query lists a scaled
  copy's cosmetic thread at the size it is built with, a thread along
  part of the wall as long as the hole's; where the finished hole was scaled
  whole (its body patterned, a `scale` about the centre of mass) its
  length and offset are scaled too. A stepped parameter that sets the
  thread's length, offset or custom size gives the copy's thread its value
  there. A tapering thread lies along the copy's own cone ([Taper threads on
  copies of another
  size](holes-machine-elements.md#taper-threads-on-copies-of-another-size)). A
  hole callout of a copy, a drawing's or the model's, writes the copy's
  own sizes ([Hole callouts and the reference
  look](drawing-annotations.md#hole-callouts-and-the-reference-look)). Other features (an extrusion from an
  object, a revolve, a sweep) scale about their centre of mass. A copy of
  a cut that lies wholly inside the body and opens none of its faces is
  left out, with the warning `a scaled copy of <feature> lies wholly
  inside the body and opens none of its faces: it is left out` (`<n>
  scaled copies of <feature> lie ...: they are left out`), instead of
  leaving a hidden void. With `scale` the copies keep the centre of mass,
  as the Scaled transformation of imported designs has it, unless
  `scale_about` is `"contact"`: then both are scaled as above.

### Feature definitions > thread

- `modeled`: build the 60° profile on the faces (ISO metric, Unified,
  tyre valve, forming screw, custom, and NPT with `taper`), the
  trapezoidal 30° one (trapezoidal), or the 55° one of the Whitworth
  threads (BSW, BSF, G) and of ISO 7-1 (Rp; R and Rc with `taper`): flanks at
  27.5° to the radius, half a pitch wide at the pitch diameter, flat
  crests and roots P/6 wide on the size's major and minor diameters (the
  standard's truncation), so that the thread fits standard mating parts;
  with `rounded` (below) the standard's rounded crests and roots instead.
  A taper pipe thread (NPT, ISO 7-1's R and Rc) is modelled only with `taper`: a
  straight one fails ("an ISO 7-1 thread cannot be modeled straight:
  …"). Otherwise cosmetic: no geometry, listed by the `threads` query (a
  cosmetic thread's end chamfers, below, its undercut and a tapering taper
  pipe thread's cone are cut into the geometry). The 60° profile is ISO
  68-1's: flanks at 30° to the radius, half a pitch wide at the pitch
  diameter, flat crests and roots on the major and minor diameters. Along
  the threaded part the material becomes the thread: removed beyond the
  profile, and added up to the crest where the face lies inside it (a
  shaft thinner than the major diameter, a bore wider than the minor one;
  a face within micrometres of the crest is taken as the crest: [A face
  at its crest](#a-face-at-its-crest)). The part ends in planes across
  the axis, and runs out through ends of the face with no material beyond
  them (a shaft's free end, a hole's mouth). A straight one's grooves also
  run out by a pitch through an end of the face beyond which material
  lies only on the material's side of the crest: a cone or a countersink
  that opens away from a hole's thread, a shaft's end chamfer or a neck
  narrowing away from its thread. They cut into that face as far as they
  reach it and fade out of it, with no flat, unthreaded lip at the face's
  end. Material past the end on the crest's other side (a hole's floor, a
  hole or shaft going on, a shoulder) stops them flat at the end, as does
  `ends` `flat`. A run-out through a free end or into such a cone ends
  short of material it would meet within that pitch past a clear stretch,
  such as a blind hole's floor or a shaft's shoulder behind a relief
  groove narrower than a pitch, with either `ends` ([Run-outs short of the
  material past an end](#run-outs-short-of-the-material-past-an-end)). A
  partial thread's ends inside the face run out along a chamfer's cone
  where `chamfer` asks for them (below).

- `taper` (`true`; taper pipe threads `npt` and `iso_taper` only): the
  thread is tapered 1:16 on the diameter. Without it a taper pipe thread
  is straight: cosmetic only, its size's diameters, no cone, its end
  chamfers cut. The Thread panel sets it for new NPT and ISO 7-1 threads
  (*Tapered*). A tapering thread's diameters shrink by 1/16 of the length
  into an internal thread from where it starts and grow along an external
  one. It starts at the face's free end (nothing of the body beyond it: a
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
  `chamfer` is left out with a warning (not refused). The `threads` query
  gives its `taper` (0.0625), `start_major_diameter` and
  `start_minor_diameter` (where it starts: the size's
  `ThreadData::taper_start`, or its given `diameters`), `gauge_length`
  (how far from where it starts its gauge plane lies: 0 for an internal
  thread, whose gauge plane is at its opening; ISO 7-1's gauge length or
  NPT's L1 along an external one, from its small end) and
  `gauge_major_diameter` (its major diameter there: ISO 7-1's gauge
  diameter, NPT's at the hand-tight plane; `gauge_plane` in
  `core/model/src/document/threads.rs`). Where a later feature closed or cut
  off the end it starts at, they are those of the start that is left
  (`core/model/src/document/threads/cone_left.rs`).

- `chamfer`: `"start"`, `"end"` or `"both"`, none when left out: a cone
  cut at those ends of each face, before the profile, so that the first
  turn starts on the cone and leaves no knife edge. The start is the end
  `location` names (`high_end` by default, also for a thread over the
  whole face), the end the other one. Only free ends get one: ends the
  thread reaches with nothing of the body beyond them (a shaft's free
  end, a hole's mouth; not the shoulder under a bolt's head, nor a cone or
  countersink the grooves run out into: it is the chamfer already). An
  external thread's cone widens from `chamfer_diameter` at the end into
  the material at `chamfer_angle` to the axis, cutting off what lies
  outside it; an internal thread's (a countersink) narrows from
  `chamfer_diameter`, cutting off what lies inside it. A cosmetic thread
  gets the same cones (its only geometry), and the `threads` query starts
  its rings where a cone meets the cylinder.
  - At a modelled straight thread's end inside the face (a partial
    thread's) the chamfer is the thread's run-out: the grooves, and the
    cut of the face to the crest, go on past the end inside a cone at
    `chamfer_angle`, for an internal thread narrowing from the major
    diameter (the root, moved by a radial clearance) at the end to the
    face's diameter, for an external one widening from the minor diameter
    to the face's, so that they fade out of the face with no flat wall;
    `chamfer_diameter` does not apply there. The run-out ends at the
    face's end. Without a chamfer at that end, the end stays flat. A
    cosmetic thread's end inside the face gets nothing.

#### Feature definitions > thread > Custom and multi-start threads, modelled trapezoidal threads

- A custom thread (`"standard": "custom"`) takes its size from `custom`:
  `major` (the major diameter D) and `pitch` (P), expressions, so it
  follows parameter changes, or a size of a thread library
  (`library_size`, [Thread libraries of one's
  own](#thread-libraries-of-ones-own)). It has no `thread.designation`;
  without `custom.basis` it is the 60-degree profile of ISO 68-1 at that
  size: D1 = D − 5H/4, D2 = D − 3H/4, H = 0.866025 P. The pitch must leave
  a core (P < 0.9238 D; "too coarse" otherwise). It may be based on
  another standard (`custom.basis`), have a designation of its own
  (`custom.designation`) and a class of its basis (`thread.class`;
  [Custom threads with a basis, a designation and a
  class](#custom-threads-with-a-basis-a-designation-and-a-class)).
  Cosmetic or modelled like a size of the table, with the same
  `diameters`, clearances, `angle`, part and end chamfers (their default
  diameter from its minor or major diameter). Without `custom` the
  feature fails ("a custom thread needs its size"), and `custom` on a
  standard size fails. The `threads` query lists it with `standard`
  `custom` and `designation` its own or `<D>x<P>` (`12x3`). A tapped hole
  takes the same `custom` in its `thread` (its bore the basis's D1).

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

#### Feature definitions > thread > Custom threads with a basis, a designation and a class

Texts: the thread's designation (its own, else `10x0.5`) is the
`threads` query's `designation` and is written in hole callouts
(`M10x0.5 - 6H LH`, `10x0.5 - 6H` without a designation) and in the
drawings' hole tables and thread texts that take it from there. The
`threads` query lists a custom thread's `basis` and `pitch_diameter`
too. CAM writes a custom tapped hole by its values (`10x0.5`) and takes
the basis's diameters.

#### Feature definitions > thread > Thread depth and fade

**A tapped hole's thread depth.** A [hole](#hole)'s `thread` with
`length` runs that long from where the hole's wall starts (the hole's
start, or the bottom of its counterbore, countersink or counterdrill),
`offset` further down when given; without `length` it runs along the
whole wall. The drill keeps its own `extent`: an M6 countersunk hole
`{"type": "distance", "depth": 15}` with `"thread": {"designation":
"M6x1", "length": 10}` is drilled 15 deep and threaded 10. The `threads`
query lists a cosmetic thread over its part only, a modelled one is cut
over it, and the hole callout gives the thread's depth (`offset` +
`length`) and then the drill's (`M6x1 - 6H ↧ 10`, `Ø4.92 ↧ 15`). A stored
`length` and `offset` (an import's) are read and written as they are.

#### Feature definitions > thread > Thread undercuts from public tables

**The `threads` query at an undercut.** The `threads` query (the view's
cosmetic threads, the drawings' thread representation by ISO 6410) ends
a thread with an undercut where its threaded part ends. Where the
thread's part reaches the face's end at an end with an undercut, the
groove takes the face's last `width` there, and `start` or `end` lies
`width` short of the face's end: an M6x1 thread over a face 30 long down
to a shoulder, with ISO 4755's undercut (3 wide), is listed 27 long.
Where the part ends inside the face, the groove lies past it and the
thread keeps its end. A tapped hole's recess at its deep end likewise:
an M10x1.5 thread over a wall 20 long with the short recess (5.6 wide)
is listed 14.4 long. The groove cuts the face, the thread modelled or
cosmetic, so the thread is measured on the face as it was before the
thread: a thread feature's on the body before the feature, as long as
faces it made from the face are on the body
(`<feature>:thread_undercut(<face>)` counts too), and a tapped hole's on
the wall as the hole measured it before cutting the thread and the
recess (the hole keeps every wall with a recess among its
`threaded_walls`, a cosmetic thread's too). The groove's width is the
one given, or the table's row for the pitch. A face measured on the body
at the marker (a mirror's or a pattern's copy, a result stored before)
has lost the groove's span already and is listed as it is. A tapped
hole's ends are taken from the wall's low end, the hole's start, as its
part is (`UndercutOf`, `undercut_span` in
`core/model/src/document/threads.rs`).

#### Feature definitions > thread > A face at its crest

**Within micrometres of the crest.** A modelled straight thread with flat
crests (not the rounded Whitworth profile, not a taper pipe thread) whose
face lies a little on the material's side of its crest (a bore a little
inside an internal thread's minor diameter, a shaft a little outside an
external thread's major diameter) takes the face as its crest: nothing
between the face and the crest is cut away, and the face's pieces stay
between the grooves. "A little" is at most 0.006 mm in radius, and at
most half of how far the grooves reach past the crest (a twentieth of a
pitch, less where a flank clearance narrows the tooth), so that the
grooves still cut through the face; the crests then lie at most that far
off the profile's. Further in, the thread cuts the face down to the
crest, and a face beyond the crest (a bore wider than the minor diameter)
gets the band up to it. A bore of 66.376 mm under M68x1.5 (minor diameter
66.3762 mm), as entered or as `fit_faces` and Auto Fix round it (within
0.0005 mm of the crest's diameter, `thread_fit.rs`), is taken so, and its
body meshes for STL, 3MF and OBJ. The shell of a threaded body
(`threaded_shell`) takes the same crest. The model's `CREST_ON_FACE`
(1e-6 mm) is separate: the `threads` query measures such a face as it
was before the thread, the same cylinder.

### Pulleys > pulley

| Field | Value |
|---|---|
| `kind` | `toothed` (a pulley), `idler` (smooth, for the belt's back or as a tensioner), `toothed_idler` (teeth on a bearing bore) |
| `profile` | `gt2_2mm`, `gt2_3mm`, `htd_3m`, `htd_5m`, `t5`, `xl`: needed with teeth; optional for an `idler` (the belt's pitch, and the check that two pulleys share a belt) |
| `plane`, `center` | where the axis meets its plane (the plane's normal), in the plane's coordinates. Not with `belt_with` |
| `at` | placed by picked geometry instead of `plane` and `center` ([The `at` placement](#the-at-placement)) |
| `angle` | turns the pulley about its axis: tooth 1 is centred on the plane's x axis without it; the keyway and the first set screw lie in this direction. Not with `belt_with` (refused: `belt_with.angle` places the pulley, its teeth then start on that plane's x axis) |
| `teeth` | the toothed kinds' number of teeth: whole, from the profile's minimum (12 for HTD 5M, 10 for the others) to 1000 |
| `diameter` | an `idler`'s running diameter (instead of `teeth`) |
| `belt_width`, `clearance` | mm; the toothed (running) width is `belt_width + clearance`, the clearance 1 mm without it |
| `pitch_correction` | mm added to the outside diameter (a pitch-diameter correction, e.g. for backlash), at most a quarter of the pitch either way; 0 without it. The belt's values keep the nominal pitch diameter |
| `flanges` | `sides` (`none`, `one`, `both`; `both` without it), `diameter` (more than the outside diameter; optional: without it the outside diameter plus, all round, the profile's groove depth and 1 mm, MitCad's default; the outside diameter plus 2 mm without a profile), `thickness`. One flange lies on the plane's side, away from the hub |
| `hub` | `diameter` (optional: without it the bore (a seated pulley's too) plus a wall all round of 2 mm, or of a set screw's tap drill when that is more; half the root diameter without a bore, at least two walls), `length`: after the toothed part and the second flange, away from the plane |
| `bore` | `{"type": "plain", "diameter": d}` or `{"type": "thread", "thread": {"designation": "M8x1.25"}}` (the size's minor diameter, its tap drill), through the whole pulley; it stays 0.5 mm inside the groove bottoms (an idler's running face) with its keyway |
| `keyway` | a DIN 6885-1 (form A) keyway in a plain bore of 6 to 230 mm, at the pulley's `angle` |
| `set_screws` | `count` (1 to 4, 90 degrees apart from `angle`), `thread` (a tap drill of that size, radial from the axis through the hub; listed as cosmetic threads by `threads`), `position` (mm from the hub's outer end along the axis; the hub's middle without it). Needs a hub |
| `belt_with` | `{"pulley": "F3", "center_distance": 80, "angle": <angle>}`: in the plane of an earlier pulley feature of the same component, at `center_distance` from its centre in the direction `angle` (from its plane's x axis; 0 without it), for one belt round both. The two share the belt profile (an idler without one takes the other's); their pitch circles must not overlap. A pulley placed on its own shaft has a [belt check](#belt-drive) instead |
| `belt_check` | `{"pulley": "F3"}`: the belt with an earlier pulley feature checked, kept with the definition ([Belt Drive](#belt-drive)); it places nothing and changes no geometry |
| `seat` | on a shaft instead of `plane` and `center` ([Seats on shafts](#seats-on-shafts)): the pulley's plane (where its first flange starts) at the seat's offset along the shaft, running along the shaft from it; not with `belt_with` (a pulley running with a seated one lies in its plane). Without `bore` the bore is plain, the shaft's diameter plus `bore_clearance`, and follows the shaft (a `keyway` in it too); a `thread` bore stays the thread's; a plain `bore` of its own is refused on a body's shaft |
| `bore_clearance` | mm added to the shaft's diameter for a seated pulley's plain bore (0 without it; a printed fit 0.2, say: the [printed fit parameter](printing.md#printed-fit-parameters) `shaft_bore_clearance`); only with `seat` or `at` and without `bore` |
| `operation`, `participants` | as an extrusion's |

## Taper pipe threads measured on their cone

Even a cosmetic tapering taper pipe thread (`taper`) cuts its cone out
of the face along its part (`<feature>:thread_taper(<face>)`). What is
left of the face at the marker lies past the cone, and the original
face's name stays on it; over a whole face the cone can take the face
entirely. So the `threads` query does not measure such a thread on the
face at the marker: its `start` and `end` lie over the cone, not on the
plain bore or shaft past it.

## Cosmetic threads on a sheet shown flat

While a sheet-metal body is shown flat (its Flat Pattern item `shown` and
`valid`: the view shows the developed solid in the folded body's place),
the `threads` query also gives each of its threads where the Flat
Pattern puts it: `flat` with its `start` and `end` on the developed solid, in the body's coordinates as `start` and `end`
are. The thread's axis is carried with the planar panel whose material
it crosses, as that panel is laid out flat (`FlatPattern::placed_axis`:
its chart coordinates and depth on the folded panel give the same point
of the developed panel), so a tapped hole square to a flange lies at the
hole in the flat sheet. `flat` is null where the Flat Pattern has no
place for the thread: the material around it (5 % past a tapped hole's
wall, inside a shaft's) is not all on one planar panel (a thread on a
bend, or across a panel's edge), it runs along the sheet, or the pattern
is laid flat by triangulation, whose points have no exact place. A body not shown flat (no Flat Pattern, one not shown or
not valid) has no `flat`, and its threads are as before.

```json
{"query": "threads", "cosmetic": true}
```

## Tapped holes in an unfolded sheet

Unfold and Refold rebuild a sheet body from its sheet: the walls of a
hole cut into the sheet are then named by the sheet's curves the hole
made (`F4:sheet_side0(F7:sheet_curve(0))`), not as the hole named them
(`F7:hole0.wall`). Where none of a tapped hole's own walls is on a body
the hole cut, the `threads` query lists its thread on each internal
cylindrical wall of that body along a sheet curve of the hole, measured
on the body at the marker: where the flange lies flat after an Unfold,
on the folded hole again after a Refold, never in a place the body no
longer has.

## Copies of a cosmetic taper pipe thread

A cosmetic tapering thread over the whole face (no `length`: Full
Length) has a cone wider than the face all along, which takes all of
the face: only the cone's face is left. So is the copy of the face that
a mirror, a pattern, a `move` with `copy` or a `derive` makes. The
`threads` query still lists each such copy, named by the copy of the
face (`F7:inst1(F3:hole0.wall)`), as it lists the copies of a partial
thread:

- **Found by its cone.** The query looks for the copies of the thread's
  cone on the bodies at the marker: the copied cone
  (`<copier>:inst<k>(<thread>:thread_taper(<face>))`, where a mirror or
  pattern of the body or of a tapped hole's faces, a `move` with `copy`
  or a `derive` copied it) or the cone of the thread the mirror or
  pattern repeated on the copy of the face
  (`<copier>:thread_taper(<copier>:inst<k>(<face>))`), through copies of
  copies. Which copies carry the thread is decided as for any copy: a
  tapped hole's always, a thread feature's where the mirror or pattern
  repeats it, or where any of them copies a body after it.

- **Its span through the cones.** The copy's cone is the image of the
  original's: its apex the image of the original's apex, its axis
  (where the radius grows) the image of the original's (`face_cone`).
  Each of the original's `start` and `end` keeps its distance from the
  apex along the axis, and `taper_from_end` is the original's; the rest
  of the entry is the original's. A copy whose cone has another angle,
  or the material on the other side, is no image of the original's and
  is not listed; neither is one whose cone is not at the marker. A copy of
  another size: [Taper threads on copies of another
  size](#taper-threads-on-copies-of-another-size).

- **The cone among its name's pieces.** Every face the thread's cut
  leaves of its tool carries the cone's name: where the cone meets a
  hole's closed end, a flat ring of the tool's end stays beside the
  cone, and the name has pieces (`<thread>:thread_taper(<face>)#0` and
  `#1`, a body's copy `<copier>:inst<k>(<thread>:thread_taper(<face>)#1)`).
  The cones are measured on the piece that lies on a cone.

## Recognize Threads

| Query | Fields | Result |
|---|---|---|
| `recognize_threads` | `body` (uid) | `body`; `threads`, each: `index` (what the command names it by), `status` (`matched`: one size fits clearly best; `ambiguous`: several fit about as well, one must be chosen; `unmatched`: none fits), `convertible` (matched and without problems), `standard` and `designation` (the matched size, else null), `sizes` (the sizes that fit, closest first: `standard`, `designation`, `major_diameter`, `minor_diameter`, `pitch`), `internal`, `right_handed`, `pitch`, `lead`, `starts`, `major_diameter` and `minor_diameter` (measured on its faces, mm), `flank_angle` (degrees, or null), `start`, `end` and `direction` (its span on the axis), `length`, `turns`, `faces` (its flanks, crests and roots and its grooves' ends: the pieces of a split face each), `problems` (why it cannot be converted as it is, in words, the geometry's refusal among them); changes nothing; takes about as long as converting the threads, and a cancel stops it; asked again while the body stays as it is, it does not try the conversions that can be made again, and `convert_threads` takes the first thread's from the try |

| Command | Fields | Result |
|---|---|---|
| `convert_threads` | `body` (uid), `threads`: each `index`, with `standard` (default `iso_metric`) and `designation` of one of its `sizes` when it is ambiguous or another of its sizes is wanted | `body`, `converted`: each `index`, `conversion` and `thread` (the features made), `standard`, `designation`, `internal`; one undo step `Convert Threads` |

## Taper threads on copies of another size

A cosmetic tapering thread on a copy that a pattern makes in another size
is listed by the `threads` query at the size the copy takes (an Rc 3/4 at
50 %: Rc 1/4), with its `start` and `end` where the copy's own cone was cut,
over the whole face or a part of it. The name of the copy's cone tells how the cone
came there:

- **Copied with its body** (`F7:inst1(F4:thread_taper(F3:hole0.wall))`, a
  body patterned with a Size per Step or a `scale`): the cone was scaled with
  everything else. `start` and `end` keep their distances from the cone's
  apex times the factor, and `radius` is the original's times it.

- **Cut again on the copy** (`F5:thread_taper(F5:inst1(F3:hole0.wall))`, a
  pattern or mirror of the hole and its Thread feature): the copy of the
  hole may have another diameter or depth, by a Size per Step or by a table
  pattern's row, and is then no image of the original. The pattern keeps
  each face it cuts such a cone into as it was before (`threaded_walls`, as
  a tapped hole keeps its own), and the thread is measured on that. The cone
  is that of the size the copy takes ([Thread features on copies of another
  size](#thread-features-on-copies-of-another-size)): on a hole built again
  as deep as the original it may meet the wall before the thread's end, and
  `end` is the thread's. Over the whole face, the end it
  starts at (`taper_from_end`) is the wide end of an internal cone, the
  narrow one of an external cone.

## Thread features on copies of another size

A pattern or mirror that repeats a `thread` feature together with the
feature it is on, and scales the copies (a `size_step`, a `scale`), cuts the
thread again on each copy at the size the copy takes, as a tapped hole's copy
has it ([`size_step`](solid-features.md#pattern-increments-boundary-and-overrides)): the size of
the thread's series at or below its major diameter times the copy's factor, a
custom thread's major diameter times the factor at its own pitch. This holds
for a cosmetic thread (what the `threads` query lists, and the cone of a
tapering one) and for a modelled one.

## A thread patterned alone

The `threads` query lists the thread on each of them under the Thread
feature, with its size, class, hand, part and end chamfers. What the thread
took of a face, by an end chamfer, an undercut or a tapering thread's cone,
is named by the pattern (`F6:thread_taper(F4:inst1(F3:hole0.wall))`); a
tapering thread or one with an undercut is measured on the face as it was. A
later pattern or mirror of the body, or of its faces, copies the thread with
them, and so do a `move` with `copy` and a `derive` of the body; one of the
hole's features alone does not. A face that already has the
thread (its hole was patterned with it) is listed once, and one that another
Thread feature threads itself under that feature only. With `"compute":
"optimized"` a straight cosmetic thread alone is put on the faces the same
way (it makes no faces to copy but those of its ends).

[Print appearances](printing.md#print-appearances) read the same faces: their
kind `threads` takes them, what the thread made of them and their copies with
the body.

With a Size per Step or a `scale`, that pattern or mirror threads each copy at
the size the copy takes, as one of a hole and its thread does, and the
`threads` query lists that size there: an M10 at 80 % as M8, an Rc 3/4 at
50 % as Rc 1/4 with the start diameters of its cone. A thread's length and
offset stay their own on a hole, which is built again, and are scaled on a
boss, which is scaled whole. The copies of the body after that take their
size from the thread's own, by both factors. A copy that no size of the
series is small enough for is left without its thread, with a warning, and
is not listed.

## A custom thread's own profile diameters

**The `threads` query** lists the size's `major_diameter`, `minor_diameter`,
`pitch_diameter` and `pitch` as before, the middle two null where the size's
calculated profile has no core. A thread feature that gives its diameters
also has

### Joints > Joint commands and queries

| Query | Fields | Result |
|---|---|---|
| `joints` | `dof` (default true; false leaves the degrees of freedom out, for a caller that only wants the joints and their motions) | `joints`: every joint and as-built joint in timeline order: `uid`, `name`, `type`, `kind`, `slide_axis` (sliders), `component`, `a` and `b` (`occurrence` (path name), `path` (uids) and what the side is on: [What each side of a joint is on](#what-each-side-of-a-joint-is-on)), an as-built joint's `origin`, `slide_direction` (as `origin` is given) and `slide_reverse`, `motions`, `limits` (per motion `min`, `max`, `rest` as values, `"return_on_release": true` for such a motion), `position` (per driven motion its value), `status` and `error` (the feature's), `level` and `notices`, `state` (`placed`, `satisfied`, or the status: `failed`, `suppressed`, `rolled_back`), `solved` (it holds at the marker), `message` (when it does not: `the joint does not hold at the marker: a later feature moved a side`), `moved` (occurrences placed), `values` (per free motion, at the marker; null when the joint does not hold there), `within_limits`, `beyond_limits` (the motions past their limits), `frames` {`a`, `b`: `origin`, `x_axis`, `y_axis`, `z_axis` in the joint's component, at the marker; an as-built joint's motion frame as each side carries it, turned along its `slide_direction`}, `offset_from` (per offset measured from faces, `a` and `b` as the sides are listed) and `offsets` (`x_offset`, `y_offset`, `offset`: the plain offsets along the joint's axes the joint is placed with, what its offsets and their references give; [Offsets measured from faces](#offsets-measured-from-faces)), `threads` (of two threaded ends; [Gap: joints of threaded ends](#gap-joints-of-threaded-ends)); `rigid_groups`: `uid`, `name`, `component`, `occurrences` (each member's occurrence, the last of its path), `paths` (the members' paths from the component), `names`, `active`, `status`, `error`, `level`, `notices` ([Rigid groups](#rigid-groups)); `constraints`: every constraint set in timeline order: `uid`, `name`, `type`, `component`, `rows` (`row` from 1, `type`, `a` and `b` (and `a2`, `b2` when given) as a joint's sides, `holds` at the marker, `value` of a row with limits, `moved_off_by`: the uid of the later feature that moved a row that held off it, [Constraint rows a later Move moves off](#constraint-rows-moved-off-later)), `status`, `error`, `state` (`placed`, `satisfied`, or the status), `moved`, `solved` (every row holds) ([Assembly constraints](#assembly-constraints)); `links`: per motion link `uid`, `name`, `type`, `component`, `coupling`, `a` and `b` (`joint`, `name`, `motion`; `occurrence` and `occurrence_name` for a joint inside a flexible occurrence), `reverse`, `status`, `error`, `state` (`placed`, `satisfied`, `failed`, `suppressed`), `solved` (b follows a at the marker), `ratio` (a linear coupling's b per a), `offset`, `values` (`a`, `b` at the marker), `moved` ([Motion links](#motion-links)); `dof` (left out with `"dof": false`): per component with joint features (and each parent of a flexible occurrence), `component`, `total`, `overconstrained`, `redundant` and `conflicting` (joint uids), `units` (`occurrences` moving as one, `names`, `grounded`, `dof`, `mobile`, `joints`, `held` (why a part BUILD placed does not drag, in words), `under` (the flexible occurrence it lies in) and `within` (nested: the chain of flexible occurrences' uids, outermost first)); `flexible`: per flexible occurrence `occurrence`, `name`, `component`, `parent`, `values` (its own values of its component's joints at the marker, per joint uid) ([Flexible subassemblies](#flexible-subassemblies)) |
| `joint_dof` | `occurrence` (uid, name or path) | in its parent component: `occurrence`, `name`, `component`, `grounded`, `group` (the occurrences moving with it), `dof`, `mobile`, `motions` (none when grounded, all six without joints, its joint's with one, null with more), `joints` (`uid`, `name`, `kind`, `other` (the other side's path name, the component's name for its own geometry), `motions`), `held` (why a part BUILD placed does not drag, in words; null otherwise). Refused in words where the timeline marker is before the pattern that places the occurrence, or that pattern has no result, and where the component's joints cannot be analysed |
| `joint_frame` | `occurrence` (a path from `component`, uids or names; empty: its own geometry), `geometry`, `direction`, `frame_override`, `component` (the root when left out) | the frame the origin gives at the marker, placed by the path into `component`'s coordinates: `origin`, `x_axis`, `y_axis`, `z_axis`; `component` (the one the path ends in) and `local` (the frame in its coordinates); refused for geometry of another component than the path's |

## Gap: joints of threaded ends

The `joints` query gives such a joint `threads`, and `joint_gap` answers the
same for two origins before a joint is made:

| Field of `threads` | Value |
|---|---|
| `outside` | the side with the outside thread, `a` or `b` |
| `gap`, `default_gap` | the gap in effect and the one the ends give, mm |
| `open` | how far the shoulder is from the rim, its `offset` included, mm |
| `engagement` | the length the two threads share, mm |
| `notes` | what does not fit, each a `note` and its `message`; empty when all is well |

`threads` is null where the two are no such pair. The joint is made with
each note, and has its message as a warning whose place is the joint:

| `note` | When |
|---|---|
| `apart` | the gap is as large as the length the threads could share, or larger |
| `beyond` | the outside thread begins past the end of the inside one |
| `same_way` | the two ends point the same way (`flip`) |
| `bottom` | the outside end reaches the end of an inside thread that is not `through` |
| `size` | the diameters or the profiles differ. `R` and `G` fit in `Rp`, and `R` in `G` |
| `pitch`, `hand`, `starts` | these differ |

## Gap: a threaded end in an ordinary body

`threads` of the `joints` query, `joint_gap`, `mount_preview` and
`insert_component` are as for two threaded ends. A body's side can have
these notes besides those of the table above:

| `note` | When |
|---|---|
| `diameter` | the hole or the round end has no thread, and its diameter no longer takes this one |
| `floor` | the end reaches the bottom of a hole that is not open at its far end |
| `out` | the gap is as large as the length of the end, so that it no longer goes in |

```json
{"kind": "rigid", "a": {"occurrence": "Nipple:1", "geometry": "F6"},
 "b": {"geometry": {"body": "F1.b0", "face": "F2:side0"},
       "frame_override": {"origin": [0, 0, 20], "z_axis": [0, 0, 1], "thread_end": true}},
 "flip": true, "gap": 2}
```

## Linked faces followed on a reread

- **Each linked body records where it comes from.** A body of a linked
  design (a design's bodies as one base feature, its chosen parts, or a
  design linked with its components) keeps `source` in the base feature's
  body: `{"body": "O3/F2.b0", "faces": [["F2:side(c1[c4,c2])"], …]}`, the
  body in the design (after the occurrences it is placed through, when the
  design's bodies come in as one, so two placements of one body are told
  apart) and the names of each of its faces there, sorted, in the body's
  face order (face `i` is `import(<first face + i>)`), unpainted faces too.
  A record only: it changes neither the body nor its evaluation; the
  reference renames pass over it. The names are read alone
  (`Kernel::face_name_lists`), without the areas and surfaces of the faces,
  which take long on spline faces; a kernel without that call gives them
  through `Kernel::faces`. A mesh body records no names, only
  which body of the design it is; a kernel that
  cannot list faces' names records a body without faces. `threads` beside
  them has the body's threads, cosmetic and modelled, as the design gives
  them (their size, their span in this body's coordinates, how far they
  reach into the cones at their ends and the places of their faces), for [mating threads in the interference
  check](construction-measure.md#interference-of-threaded-joints);
  a link without them, with the cosmetic ones alone (`revision` below
  1), without those on that design's own copies of linked bodies (below
  2), without the sizes the threads were given, from which scaled copies
  take theirs (below 3), or with threads that may lie where the design's
  root places its one component (below 4), gets them as it gets the names. A link shown by
  its envelope, a board and a design without bodies record nothing.

### Component libraries > Library parts

| Query | Fields | Result |
|---|---|---|
| `library_parts` | none | `parts`: per library component of the design, `component`, `name`, `linked`, `occurrences`, `library` (as recorded), `version` (`v1.0.0 (3f9a2c1)`); a component with options adds `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's). Each BUILD source is an entry too ([Sources](build.md#sources)): `source`, `component` (null), `name`, `library` (the record: `library`, `url`, `rev`, `component`, `label`, ...), `url`, `rev`, `label`, `designation` (the pattern), `build`, `supplier`, `part_number`, `supplier_url`, `config` (null), `version` and `uses` (the derived parts) |
| `installed_libraries` | none, or any of `search` (words: each is in the component's name, id or category or its library's name or id, in any case), `library` (id or name), `category`, `offset`, `limit` (default 50), `detail` | `libraries`: each library on this computer at its newest version, never fetched: `id`, `name`, `url`, `rev`, `label`, `license`, `access` ([Libraries for subscribers](#libraries-for-subscribers)). Without fields each has `component_count` and `categories` (`{category: number of components}`), no components. With any field, the libraries that have some of the components asked for, each with those `components` (`id`, `name`, `category`, `configurable`; with `detail` true also `options`, `published`, `rows`, `default_row`, `threads`). `total`: all the components that match; `offset`; `hint`: how to ask for more, in words |

## Threaded ends

- `mount_frames` lists a frame's `thread` evaluated: `side`, `designation`,
  `standard`, `major_diameter`, `pitch`, `length`, `shoulder` (null without
  one) or `rim`, and `gap` when it gives one; for an occurrence with the
  values of its row. `mount_preview` and `insert_component`'s `mount` give
  `threads` where two threaded ends meet, as `joint_gap` does; the
  placement is at the default gap.

## Modeled Threads of a library component

| Where | Field |
|---|---|
| `insert_component`, `replace_component` with `library` | `modeled_threads` (default false) |
| `set_component_parameters` | `modeled_threads` (true or false; left out: as it is), alone or with `parameters` and `config`, for every occurrence or for `occurrence` alone. One undo step |
| The answers of `set_component_parameters`, `library_parts`, the `configure` and `form` queries of a component or a library's component, `library_show`, `library_search`, `library_configure` | `threads`: whether the component has a thread, modeled or not (null: not known, a library whose index was written before it kept the threads). `modeled_threads`: the choice, false or true, or null where there is nothing to choose: no cosmetic thread in the row, or no library component |
| `mount_preview` and its `analysis_shape` with `library` | `modeled_threads` (default false): the bodies with their threads modeled, as the insert makes them |
| The answers of `insert_component`, `replace_component` and `mount_preview` with `modeled_threads`, and of `set_component_parameters`, `set_occurrence_parameters` and the `configure` and `form` queries of a component whose choice is on (the two queries without values to try) | `cosmetic_threads`: how many of its threads stay cosmetic all the same (0: all are modeled); with any, `cosmetic_threads_message`: that in words. Neither is there while the choice is off |

### Lines of a view > Threads by convention

Threads are drawn by ISO 6410 (`convention::with_threads`): every thread
the `threads` query lists on a body a view shows, modelled or cosmetic (a
hole or a shaft with a thread's designation and no flanks), is drawn by
convention instead of its geometry. In a view across its axis the crests
(an external thread's major diameter, an internal one's minor) are drawn
with the visible pen, the roots with the narrow one, and the thread's end
with a visible line across the major diameter where no face ends it;
looking along its axis the crest circle is drawn whole and the root circle
as a narrow three-quarter arc (open at the upper right). The thread's own
lines (crests, helices, flanks, the curves where its end chamfers cut
them) are left out; the faces' edges across the thread stay (its end
faces, a groove's), and in a pictorial view the circles about its axis.

## Exporting drawings

`export_drawing` (`api/drawing.rs`, `crate::drawing`) writes the bodies at
the marker as a drawing on a sheet, or a drawing kept in the design as it
is (`drawing`), as a PDF, SVG, DXF or DWG file. Without `drawing` it
draws orthographic views with hidden lines removed, the overall sizes of
the views, the diameters of round holes, a hole table with their threads
and a title block. The views come from the kernel (`Kernel::project_view`,
[How views are projected](#how-views-are-projected)), the holes from
`Kernel::round_holes`, their threads from the `threads` query; the lines
are drawn as [Lines of a view](#lines-of-a-view) says.

## Hole callouts and the reference look

**Hole callouts.** An annotation of the `kind` `hole_callout` points at a
hole: its `a` is a body's round face or edge (a hole's wall, its
counterbore's or countersink's face, or a rim between them), with `at`,
where the hole was clicked. It is a leader as a note is (no value, format,
tolerance or text of its own; `name` `HoleCallout1`, …), stored and
listed as the other annotations, edited and deleted by the same commands.
`add_annotation` needs `kind: "hole_callout"`; it is refused for a pick
that is no face or edge (`a hole callout points at a hole: its round face
or edge`) and for a face that gives no hole or circle. Its `label` is
`{"text": "4x Ø6.6 THRU / ⌴ Ø11 ↧ 6.8", "lines": ["4x Ø6.6 THRU", "⌴ Ø11 ↧
6.8"]}`, worked out whenever the annotations are asked for, so it follows
the hole's size, depth and thread:

- A copy of another size than the hole writes its own sizes, as the
  pattern built it (`Document::copied_hole`,
  `core/model/src/document/copied_holes.rs`): a Size per Step's copy its
  diameters times its factor (`Ø7.2 THRU` for the first copy of an 8 mm
  hole at 90 %; a counterbore's, countersink's and counterdrill's too),
  its depths the hole's; a tapped hole's copy the thread size it takes in
  its series, as the `threads` query lists it. A copy built with [stepped
  parameters](solid-features.md#pattern-increments-boundary-and-overrides)
  has their values at that copy. One that a `scale` about the centre of
  mass, a mirror of a scaled copy or a pattern of the body scales whole has
  its depths scaled too, and so has a hole in a body scaled after it, its
  thread at the size it has there ([The thread of a body scaled after
  it](core.md#the-thread-of-a-body-scaled-after-it)). A hole to an object has the length of the copy's
  own wall. A copy of a [table_pattern](solid-features.md#table_pattern) has
  the values its row sets.

#### Annotations on drawing views > Picks on drawing views > Picks of drawn lines

A pick may stand for a line the view or one of its annotations draws, with
`drawn` beside its body and edge or face (which name the circle or the
edge it is drawn for):

| `drawn` | What it is | Taken by |
|---|---|---|
| `{"kind": "pattern_circle", "pattern": 3}` | the circle through the centres of the circles of the `center_pattern` annotation 3 of the same view (an arc over them where it draws one), seen end on; the pick one of its circles, whole | radius and diameter dimensions (alone, Auto too, a diameter written `Ø60 B.C.`: `format.after` `B.C.` when no `format` is given), notes, datum labels, frames, finish symbols |
| `{"kind": "pattern_line", "pattern": 3}` | that pattern's radial line through the pick's circle, from the pattern's centre out past the circle's rim | angles (with another centre line or a straight edge, the arc about where their lines cross; two radial lines meet at the pattern's centre; one centre line alone measures nothing: `a center line alone measures nothing: ...`), notes, datum labels, frames, finish symbols |
| `{"kind": "center_mark", "arm": "right"}` (`up`, `left`, `down`) | one line of the centre mark of the pick's circle, from its centre toward that side of the sheet past its rim (an automatic mark or a `center_mark` annotation's), as far as its reach runs it, over its gaps and dots; with `"point": "end"` its outer end | whole: angles, notes, datum labels, frames, finish symbols; its end: linear and ordinate dimensions |
| `{"kind": "centerline", "centerline": 4}` | the line the `centerline` annotation 4 of the same view draws (its axis, halfway between its edges, or through its two centres, run on past them, its reach included); the pick its first; with `"point": "start"` or `"end"` its first or second end (a curved slot's centre arc has none) | as a centre mark's line |
| `{"kind": "axis_centerline"}`, with `"point": "start"` or `"end"` | beside a round face seen from the side (`face`, no `edge`): an end of the view's automatic centreline through its axis (its round faces of one axis joined), `start` the end beyond the face's axis start; with `"mark": 4` the centreline the `center_mark` annotation 4 draws on that face, its reach included. Always picked by an end (`the centerline of a round face seen from the side is picked by its start or its end`) | linear and ordinate dimensions |
| `{"kind": "edge_extension", "extension": 5}` | where the two lines of the `edge_extension` annotation 5 of the same view cross, beside the body and the edge of its **first** pick, no `point`, `on_face` or `on_cut` (`where an edge extension's lines cross is picked by its first edge alone`): a point, in the model on the first edge's line | linear and ordinate dimensions (from or to a corner, a centre, a straight edge, another crossing), notes, datum labels, frames, finish symbols; an angle, a radius and a diameter refuse it (`where an edge extension's lines cross is a point: an angle, a radius or a diameter does not measure to it`) |
| `{"kind": "extension_line", "extension": 5}` | the line of an `edge_extension` of the same view along one of its edges, as far as the extension runs it (one edge from its length before its start to past its end, two from the edge's far end to 2 mm past their crossing) | angles |
| `{"kind": "view_line", "line": 9}` | a straight line drawn in the view, on the body and the edge or face of one of its points' references (a line none of whose points refers to the model is not offered); with `"point": "start"` (its `from`) or `"end"` (its `to`) that end where it is drawn | whole: angles and linear dimensions (measured to its middle along the view's x or y, square to it when aligned; Auto on the line alone measures its length); its end: linear and ordinate dimensions |
| `{"kind": "view_arc", "arc": 7}` | a circle or an arc drawn in the view (the item 7 of type `arc`), seen end on, on the body and the edge or face of the first of its points' references (its centre's, its start's, its end's; one none of whose points refers to the model is not offered); with `"point": "center"` its centre, with `extreme` its tangent point that way | whole: radius and diameter dimensions (Auto on it alone: a circle's diameter, an arc's radius, with no text of its own), and linear and ordinate dimensions, measured from its centre; its centre and tangent points: linear and ordinate dimensions |
| `{"kind": "thread"}` | on a thread's threaded face picked whole (the face the `threads` query names): the thread's major diameter, seen from the side as a round face's axis over the thread's length (what a section's plane leaves of it), seen end on as its major circle | diameter dimensions (`a thread's lines are measured by a diameter dimension`); picked by its face alone (`a thread's lines are picked by its threaded face alone`) |
| `{"kind": "thread_end", "end": "end"}` (`start`) | on a thread's threaded face picked whole: the straight line the view draws from the side across the thread's major diameter (a tapering thread's diameter there) at that end of the thread's axis (the `threads` query's `start` or `end`), where no face ends the thread | linear dimensions (measured to its middle along the view's x or y, as a line drawn in the view; from a face's line parallel to it, the thread's length) and angles; Auto on it alone makes the thread's diameter, as `thread` does; others refuse it (`the line across a thread's end is measured by a linear dimension or an angle`); picked by its face alone (`the line across a thread's end is picked by its threaded face alone`) |

#### Annotations on drawing views > Dimensions > Radii and diameters

**A thread's diameter.** On a thread's pick (Auto, or `diameter`) the
diameter's extension lines lie on the major diameter's lines (an
internal thread's roots, an external one's crests), and its words are
the thread's designation as the `threads` query, the thread table, Hole
Callout and the hole table write it (`M40x3`), in place of the value's
number, with no prefix while `format.prefix` is unset (no Ø); the
annotation's `measured` (what Replace Value takes the place of) is that
designation, its `value` the major diameter (40). `format.before`,
`format.after` (`-6H`), `format.replace` (`M40`), `format.prefix` and the
tolerance work as on any dimension. `type` `diameter`, `linear` and the
others on the bore's or the shaft's own lines measure what they pick (Ø36
on a bore of 36 under an M40x3). Code: `drawing_annotations/thread_picks.rs`
(`resolve`, `nearest`, `threaded`, `designation`), `value_text_as` in
`core/model-api/src/annotations.rs`. Tests:
`core/model-tests/drawing-views/src/thread_dimension_tests.rs` (Auto on a
shaft's M10x1.5 root line from the side and on its root circle end on, on
a bore's M40x3 root line, the face itself, the Diameter type, a new size
and the thread removed).

## Tables on drawing views

| `type` | Picks | What it is |
|---|---|---|
| `hole_table` | none, or one point: its origin | the round holes of the bodies the view shows that the view sees end on (`Kernel::round_holes`, with the threads of the `threads` query), where it shows them (in a detail's circle, beside breaks, behind a section's plane), tagged in the view beside each hole and listed |
| `parts_list` | none | the components the view shows, each once with how many of its occurrences the view shows, and the parts to buy of what it shows (purchased items of designs, a printable bearing's balls: [Purchased items of a design](linked-designs.md#purchased-items-of-a-design)); numbered |
| `bend_table` | none | the bends of the Flat Pattern its view shows, a row per bend in the bend order ([Bend Order](sheet-metal.md#bend-order)) |
| `balloon` | one: an edge or a face of a component's body | that component's number in a parts list, in a circle on a leader to the pick |
| `parameter_table` | none, and no view: it is on the sheet | the design's parameters with their values ([Parameter tables on drawings](#parameter-tables-on-drawings)) |

## Drawing settings that annotations follow

**Thread Symbols.** A view's flag `thread_symbols`
(`DrawingView::thread_symbols`, on when left out of the design file and
written only where it is off): on, the view draws its threads by ISO 6410
(`convention::with_threads_noted` in `evaluate_views`); off, the
convention is not applied, so the view keeps the kernel's lines: a
cosmetic thread's bore or shaft with its own outline, a modelled thread's
projected geometry. A cross-section and a Flat Pattern's blank never take
the convention. The threads' data (the `threads` query, dimensions and
Hole Callout on a thread, hole tables) does not depend on it, and no
warning of a thread whose face does not fit it comes from a view with the
flag off. `add_drawing_view` takes `thread_symbols` (bool); left out, a
new view starts with it off when it is isometric
(`DrawingSheet::isometric`: a base view along an isometric direction, a
view projected at a corner, a detail of one) or shaded
(`DrawingSheet::style`, its own or its parent's), on otherwise
(`DrawingSheet::thread_symbols_at_start`); it is worked out once, when the
view is added: a later style, orientation or parent edit leaves it as it
is. `edit_drawing_view` takes `thread_symbols` (bool): the view's own, its
parent, children and other views keep theirs; one undo step as any view
edit; refused for a linked view and a cut sheet's part as their other view
fields are. The `drawing` query lists each view's `thread_symbols`, and
for a drawn view `threaded`: whether it sees a thread its symbols draw
(one of its bodies' threads, not in a cross-section or a Flat Pattern's
blank), on or off; the view's panel offers the setting only then. An
export without a drawing (`export_drawing` with `options`) lays its views
out with it on. File › Print and the PDF, SVG, DXF and DWG exports draw
each view as the sheet does (`draw_sheet`). A cosmetic thread on a face
that does not fit it draws no thread and warns with both diameters ([A
thread whose face does not fit it, in a drawing
view](holes-machine-elements.md#a-thread-whose-face-does-not-fit-it)).

### Import and export > .f3d import with the timeline

| Field | Meaning |
|---|---|
| `design` | the document of an `.f3z` package (its label or the part after `!`); when left out, the root design its `Manifest.json` names, else the one with the longest timeline |
| `dump` | an external dump (JSON, `core/import/SCHEMA.md` §2) replayed instead of the file's own design streams; the file still gives the bodies |
| `no_verify` | do not use the ASM history at all: no checks of the replay against its states, and no choices of the profiles, edges and bodies the decoded items leave open (only first guesses), nor a failing item's own state as its fallback (the final bodies stand in from it on); the replay may differ from the file, and the report says so (`history.not_used`, a last sentence of `replay_message`) |
| `no_fallback` | leave items that cannot be replayed out instead of using the file's bodies |
| `no_compare` | compare the final bodies by volume only, not by surface deviation |
| `geometric_tolerance` | mm, greater than 0 (default 0.01; the application's Preferences, Design, *Import tolerance*, which shows it in the unit of Default units for new designs and passes it here in mm): how far the replay's geometry may be from the file's where no exact result is. The decoded edges, faces and vertices are looked for in the replay within 0.001 mm first (a fillet's edge by its middle, ends, or circle centre, radius and plane), then within this tolerance; a match found so keeps the uniqueness rules, counts as `read` where the input was decoded and the match is unique, and the item's report gives its `geometric_deviation`. It is also the distance within which an item's new faces must lie on the file's in the history's geometric check (`core/import/docs/f3d-fallbacks.md`), and the distance a sketch's solved points may lie from the file's where the sketch's regions stay the file's (else 1e-4 mm); volume and area checks keep their relative tolerances |
| `retry_bodies` | `keep` (default), `replace` or `ask`: what a retry of an item on the file's stored state before it does with the replayed bodies that match that state (exactly, or within `geometric_tolerance`). `keep`: they stay, parametric, and only the bodies that differ are brought to the state (nothing differs: no retry, and the item takes the file's bodies if it fails); `replace`: the stored bodies replace them too; `ask`: the user is asked through the document's job (`JobControl::question`, `answer`) the first time a retry would replace a body that matches, and the answer holds for the rest of the import, its tries and the documents it refers to (kept without a job). See *Retries on the file's exact state* in `core/import/docs/f3d-fallbacks.md` |
| `time_limit` | seconds; after them the remaining items take the file's bodies without trying definitions. One limit from the start of the import, reading the file included: the documents the design refers to and every try `hang_limit` runs again have what is left of it, not the whole limit again (a try run again after it says so in a warning); bringing in the stored bodies and saving come after it. It also ends the reading of the file: the import then fails and the document stays as it was. Every file may be read for 30 s however little of the limit is left; a document the design refers to that takes longer is reported as failed and its components stay empty. A cancel of the document's job ends the reading of the design opened at once, that of the documents it refers to after 30 s |
| `last_item` | a timeline index (`mitcad-cli import-f3d --last-item`): the timeline is replayed up to that item, and the modelling items after it take the file's bodies without trying definitions, as after a stop (the report's `stopped` and its warning name the first of them; the final bodies are compared by volume only). For tests that check items before the end of a long timeline. Not passed on to the documents the design refers to |
| `replay_items` | ranges of timeline indices, `[[75, 79], [121, 121]]` (`mitcad-cli import-f3d --replay-items 75-79,121`): only the items in them are replayed. The modelling items outside them take the file's bodies without trying definitions, those in a row as one base feature right before the next item replayed, which so starts from the file's state before it; sketches, planes and the assembly's items outside them are still made, on the bodies as they are then. A warning says that only some items were replayed. It uses the file's history, so it does not go with `no_verify`. For tests that check some items of a long timeline. Not passed on to the documents the design refers to |
| `own_start_time_scale` | a factor above 0 (default 1) on the time an item is first tried from its own start, the state before the operations no item names right before its own (half of `item_seconds`: 30 s): the checks of a debug build give its slowdown (`mitcad-cli import-f3d --own-start-time-scale`), so that an item that gives its state that way does not hang on the build or the load beside it. It scales a thread's sizing offset's 2 s too, the other short time of a route tried first. The item's other routes keep their times. Passed on to the documents the design refers to |
| `item_seconds` | seconds above 0 (default 60; `mitcad-cli import-f3d --item-time`) one timeline item's definitions are tried; an item out of its time takes the file's bodies. The first route, from the item's own start, has half of it, times `own_start_time_scale`. `time_limit` still ends the whole import, and one kernel operation has the kernel's own limit (300 s) whatever the item's time. Passed on to the documents the design refers to |
| `hang_limit` | seconds without progress after which the import is taken to hang in the geometry kernel (a new document only; the import makes progress between kernel calls, also in its own long loops, so only a kernel call that does not return counts): the import runs on a thread of its own and is run again with the item it hung on taking the file's bodies (hung comparing the final bodies: by volume only; elsewhere: the stored bodies without the timeline); the report warns. The try given up stops once its kernel call returns (before its next item or definition; a definition's long kernel operations stop inside) and its result is dropped. While it still runs after another `hang_limit`, the next try starts beside it only below 70 % of the tightest memory limit, waiting up to `hang_limit` again for it; at 85 % the import ends with an error and the document stays as it was. Hung before the first item once `time_limit` is over, the timeline runs again with every modeling item taking the file's bodies before the stored bodies alone are tried. Reading the file is under the limit too: where it makes no progress for that long, the import fails and the document stays as it was; a slow file that is read on is no hang |
| `text` | `import_f3d_timeline` returns a readable report |
| `report_path` | also write the JSON report to this file |
| `list` | `import_f3d_timeline` only lists the designs: `{"designs": [{"label", "items"}]}` |
| `memory_limit` | MiB the import may take besides the process's own limits: low on memory (85 % of the tightest limit, or from 50 % on growing so fast that it would get there within 0.1 s; always watched), the import cuts the definition being tried short and tries no more until the memory recovers; those items take the file's bodies, and the report's `low_memory` (`item`, `name`, `memory`, `items`) and a warning say so (`core/import/docs/f3d-performance.md`, *Memory*) |
| `threads` | how many threads the import uses at once (default 1, the application gives the logical cores up to 8): workers evaluate the definitions ranked after the one being evaluated, each on its own copy of the document, and the import takes their results in rank order; the file's bodies are read and the history's bodies built ahead of the replay on the same threads; the documents the design refers to are imported side by side, as many at once. It is the same import as with one thread, only faster (`core/import/docs/f3d-performance.md`, *Definitions evaluated in parallel*, *Work beside the replay*, *Documents of an assembly imported side by side*) |
| `learn` | a directory for the learning dump: one JSON line per modelling item with its raw record, its candidates and the one the history accepted (`core/import/docs/f3d-learning.md`, *Learning the undecoded inputs*); `MITCAD_IMPORT_LEARN` when left out |
| `references` | folders searched for the documents the design refers to (its components of other documents), besides the reference folder next to it (`<design> vN.refs`): see [Components of other documents in an .f3d design](#components-of-other-documents-in-an-f3d-design) |
| `reference_files` | files of documents the design refers to, by the documents' URNs (`{"urn:…?version=2": "C:/…/Part v2.f3d"}`; the application's file dialogs); their folders are searched too |
| `skipped_references` | URNs of documents the user chose not to give: reported `skipped` rather than `missing` |
| `no_references` | the components of other documents stay empty (no document is imported) |
| `list_references` | `import_f3d_timeline` only lists the documents the design refers to and where their files are, importing nothing: `{"documents": [{"document", "name", "version", "occurrences", "file", "design", "found", "note", "parent", "depth"}], "folders", "warnings"}`; documents found are followed into their own references (`parent`: the URN of the document that refers to one) |
| `accept_deviations` | which items whose decoded definition builds a result that deviates from the file's stay parametric with it (see [Deviating results kept at import](#deviating-results-kept-at-import)): `true` or `"all"` every one, an array of timeline indices (`[88]`) or `"88,93"` those; left out, `false` or `"none"` (the default): none, they take the file's bodies. Not passed on to the documents the design refers to |
| `count_items` | `import_f3d_timeline` only counts the timeline items the import with the same options (`design`, `dump`, `references`, `reference_files`, `no_references`) replays, importing nothing: the design's and those of each document it refers to that the import imports, found and planned as the import plans them and each counted once however often and on whatever level it is referred to: `{"items": <sum>, "designs": [{"file", "design", "items"}]}`, the design first, then the documents depth first in the design's order. The application's import process prints the sum as the progress dialog's total; `mitcad-cli import-f3d --count-items` |

### Import and export > .rvt import

| Field | Meaning |
|---|---|
| `text` | `import_rvt` returns a readable report |
| `report_path` | also write the JSON report to this file |
| `report_only` | read and report; import no elements |
| `reference_ifc` | the IFC export of the same project to check the features (and meshes) against, whose bodies stand in for elements without geometry, and whose openings cut the inserts without a cut tool of their own |
| `no_reference_ifc` | do not take an IFC export next to the project as the reference |
| `link_files` | linked models' files by the links' file names (`{"linked.rvt": "C:/…/linked.rvt"}`; the application's file dialogs) |
| `link_folder` | a folder to look for linked models in, besides the project's |
| `list_links` | only list the links and where their files are: `{"links": [{"id", "file", "stored_path", "found"}]}` (the project's elements are read without the geometry the file keeps; the application lists them once) |
| `mesh_only` | every element as its mesh or box, no features |
| `elements` | only these elements (ids; to check a few elements of a large project), the others left out |
| `threads` | the threads the elements' features are evaluated on; 0, the default: the machine's, at most 8. The design and the report are the same with any number |

### CAM: Drill and holes > The holes of a setup's bodies

- `feature` and `feature_hole`: the Hole feature of this design that made it
  (by its faces' names, a copy's or a thread's piece's too) and the hole's
  index there; left out for a linked or library part's hole. `thread`: the
  thread the design has on it ([The threads CAM reads from the
  design](#the-threads-cam-reads-from-the-design)) `{designation ("M6x1 - 6H",
  " LH" when left handed), major, minor, pitch, hand: right|left,
  modelled, depth (from the hole's start; null: the whole wall), tapers}`,
  else null. A hole whose thread (a Hole or a Thread feature's) took all or
  a part of its drilled wall (a modelled thread, a cosmetic one that
  tapers, an undercut) is found by the bore measured before the thread: one
  step from its start to its bottom at the drilled diameter. `faces` names
  the piece of the wall that is left, or the wall it was when none is. So
  are the copies: those of a pattern or a mirror of the hole and its Thread
  feature, and those a pattern, a mirror, a copying `move` or a `derive`
  makes of the hole with its body, a scaled one at its own size
  (`Document::threaded_bores`). The bore goes with its body through a
  `move`, an `align`, a transfer to another component and a `scale` after
  the thread: wider by the scale across its axis and longer by the one
  along it, left out where it is not round any more. `thread` is the one
  the `threads` query lists there, at the size it has in the scaled body
  ([The thread of a body scaled after
  it](core.md#the-thread-of-a-body-scaled-after-it)). An uneven `scale`
  that puts a face of a body out of round keeps all its faces as splines:
  those that lie on a cylinder or a cone are read as that, so a plain hole
  of a cut circle is found too. A bore
  goes on to the body its body was joined to by a `combine` or another
  feature, a tool of another component where the join read it, and has the
  moves and scales of each body while it was on it. A hole through two bodies
  that were joined is one hole; threaded in the upper one only, its
  `thread` is as deep as that one. A counterbore, a countersink or a
  lower face that a later feature cut over it ends the bore there, and so
  does a joined body that fills its end (a boss sunk into its plate). The bore
  is taken only
  while it is still in the body (empty out to its wall, material around
  it): not after a later feature filled it or cut a wider hole all along it,
  nor when the kernel cannot tell.

## The threads CAM reads from the design

CAM takes the threads of a setup's bodies from the resolver of the
`interference` and `threads` queries, by body and face: a Hole
feature's or a Thread feature's, cosmetic or modelled, of this design, of a
linked one or of a library part, on the copies patterns and mirrors made and
on machined occurrences. On a copy at another size it is the size of the
thread's series that suits the copy. They are read once for each revision of
the design. That resolver takes a modelled thread of this design along with
its wall's history: the moves, scales and joins of the bodies it was on
since, so Threading and Thread Milling take it from a picked face there too.
It leaves out the modelled threads of a pattern's copies at another size and
of faces that a pattern put a Thread feature on by their places; `cam_holes`
reads those by the wall's name (`Document::wall_threads`).

- The `threads` query gives a modelled thread that was measured before it was
  cut its `wall`: the two ends of the bore or the shaft on its axis.

## Print appearances

`setting`:

| Kind | The faces |
|---|---|
| `holes` | of Hole features, but not a face that is a plain one of the body too; and every hollow cylinder or cone that goes half way round its axis or more, whatever made it |
| `threads` | of modeled threads, and faces with a cosmetic one, outside threads too, and the copies of such a face that the `threads` query lists; also those that a pattern or mirror of a cosmetic Thread feature alone puts it on ([A thread patterned alone](holes-machine-elements.md#a-thread-patterned-alone)), what the thread made of them, and what a pattern or mirror makes by repeating a Thread feature, modeled or cosmetic, with the feature of its face or alone (thread faces, end chamfers, undercuts, cones); the copies of all these with the body; and the crests of a modeled thread that lie on the face it is cut into, along the thread only (below). A flat face only when nothing but threads made it: not a plate's top, a hole's floor or a gear's side that the thread ends flush with |
| `machine_elements` | of gears, pulleys, bearings, shaft splines and shaft grooves; not a flat face that is a plain one of the body too |
| `fits_and_joints` | of snap fits, lips and grooves, finger joints, mortises and tenons, T-nut slots and wood joints; not a face that is a plain one of the body too |
| `print_bed_face` | the body lies on as the export lays it on the bed |
| `fillets_and_chamfers` | of fillets and chamfers, and what a pattern or mirror makes by repeating a Fillet or Chamfer feature on its copies; not a face that is a plain one of the body too |
| `emboss` | of embosses; not a face that is a plain one of the body too |

- **A modeled thread's crests** may be the face the thread is cut into
  itself (an M10x1.5 without a class on a 10 mm shaft), one face with the
  plain part of the shaft where the thread goes along some of it. With
  `threads` excluded such a face is smooth from one end of the thread's
  grooves to the other and has relief on the rest. It counts among `relief`
  and among `kinds`' `threads`; its triangles in `mesh` are in the groups
  `smooth` and `relief`. A face that is crests only is `left_out`.

- **Flush faces.** Where a feature's own face lies flush with a face of the
  body the two are one face, with the names of both features, and it has
  relief or none as a whole. It is then the body's face: a thread along a
  whole boss ends in the plate's top, a lip along a rim's outer edge goes on
  from the outer walls, a gear may be as thick as the plate it is joined to,
  and the plate's top, the walls and the plate's sides keep their relief. A
  plain face is one that no feature of the kinds in the table made. Two
  exceptions: a round face stays of `threads` or `machine_elements` whatever
  shares it, as the roots of a thread or of a gear's teeth may run on into a
  shaft of the same diameter, and relief there would keep the parts from
  fitting; and a face that features of several kinds share, without a plain
  one, is of each of these kinds (a flat one of `threads` only as the table
  says). Where a joint's mating face is flush with the body's (a tenon as
  thick as its board), leave that face out by `faces`.

## Connections

**A thread on the core bore**. A core bore as wide as a tapped
hole of the size is bored (its basic minor diameter: 4.134 mm for M5) leaves
a Hole feature nothing to cut. Where the profile's body has such a bore on
the hole's axis, open at the end and narrower than the thread, the thread is a
cosmetic Thread feature on the bore's own wall, `depth` long from the end; the
bore keeps its diameter. The bore's size must be within 0.35 mm of the hole's
`diameter`: the `diameter` that the profile lists for its bore frame, else the
drawn one. (The drawn bore can be wider than the listed one.) A core that its
grooves leave in pieces, all within 0.05 mm of one centre, has the thread on
every piece, and the `threads` query lists one for each. A narrower bore is
drilled and threaded by a Hole feature. The same holds for a part's own end
machining (`build_edit`'s `machining`) and for the machining of a connector
component. A hole with a counterbore or a countersink stays a Hole feature.
The answers (`holes`, `machining`, the cut list and its codes) give such a
thread as the drilled hole it stands for, with the drill's `diameter`: the
record of the component that brought it keeps that in `threads`
(`{feature, end, point, diameter}`). When the profile gets another part,
length or end cut, the hole or the thread is made anew as the bore then
needs it.
