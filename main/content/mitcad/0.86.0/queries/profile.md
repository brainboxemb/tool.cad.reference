{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "profile",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/profile.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/profile.json)

Folded sheet features \> A flange's profile sketch

## Native reference text

### A flange's profile sketch

A `sheet_flange` may take `profile`, a sketch before it whose closed
region on the bend line is the wall's outline instead of the rectangle of
`length`, `offsets` and `width` (GitHub mitcad/Mitcad#237). The sketch is
read in the wall's own sketch frame: its origin on the wall's root line
(the bend's moving tangent line) at the middle of the selected boundary,
`x` along that line (against the boundary's canonical axial direction
`e`) and `y` along the wall away from the bend, on the wall's front
surface. Its `x` axis is the bend line:

- the wall is the one region of the sketch with a straight side on the
  bend line and its material above it (holes in it stay holes; regions
  away from the line are not used). That side, drawn by one line or by
  several in a row, is the bend's span: it lies within the boundary
  (from `-L/2` to `L/2` for a boundary `L` long), and the flange's
  `offsets` are where it leaves the boundary free, with the reliefs a
  flange with offsets gets;
- the rest of the outline may slant, taper, curve (lines, arcs, circles,
  ellipses and splines) or pass the boundary's ends beside the bend (an
  overhang, as a width from the middle makes one; it starts at the bend's
  moving tangent line);
- the outline's curves name the wall's edges (`{"type":"sketch",
  "sketch":"F5","segment":…}`), its side on the bend line is the flange's
  generated curve 53, as the rectangular wall's root.

The flange keeps one bend: a `profile` takes no `offsets`, `width`, `hem`
or `corner` (refused in words), and its `length` is not used. A region
across the bend line, none or more than one with a side on it, a side on
the line in more than one place, or one past the boundary's ends is
refused in words without ids, as `The flange's profile crosses the bend
line; the wall's outline must stay on the wall's side of it.` Editing the
sketch updates the flange, Unfold and the Flat Pattern; the profile's 2D
outline is used wherever the sketch lies.

The profile sketch's plane follows the wall (mitcad#1776, GitHub
mitcad/Mitcad#310): `sheet_flange_profile` puts it on a construction
plane of the type `flange_wall`, which is the wall's sketch frame above,
worked out again at every recompute from the sheet before the plane and
the boundary, angle, radius and position of the flange whose `profile`
is a sketch on it (the first such flange in the timeline). After the
sheet's edge moves (a base sketch's dimension changed) or the flange's
angle, radius or position changes, the sketch lies on the wall when it is
opened and shown; its curves stay where they are in the wall's frame.
Until a flange names the sketch (while a new flange's profile is drawn)
the plane is the frame stored with it. A design from an earlier version
whose profile sketch lies on a fixed construction plane of its own (one
no other feature refers to) gets the `flange_wall` plane when it is
opened, with the same frame, so nothing moves in the wall's frame. A
flange whose sketch the user put on another plane, and that no longer
lies on its wall, warns `The flange's profile sketch no longer lies on
its wall; Edit Profile in the Flange panel puts it back there.`

```json
{"cmd":"sheet_flange_profile",
 "def":{"type":"sheet_flange","body":"F3.b0",
        "boundary":{"panel":{"feature":"F3","slot":0},
                    "curve":{"type":"sketch","sketch":"F2","segment":"c2[c1,c3]"}},
        "angle":1.5707963267948966,"length":{"mode":"tangent","value":15},
        "position":"inside"}}
```

`sheet_flange_profile` makes a flange's profile sketch from its
definition `def` (as `add_feature` takes it; its values may be
expressions), read against the sheet at the timeline marker (while a
Flange is edited the marker stands just before it): a hidden
`flange_wall` construction plane on the wall and a sketch on it
(`Plane1`, `Sketch2`),
both at the marker, before the flange, in one undo step `Add Sketch2 as a
flange's profile`. The sketch holds the wall the flange's length and width
give now: a rectangle over the part of the boundary the bend covers (an
overhang past the boundary's ends is left to the sketch), its two corners
on the bend line fixed there, its sides vertical, its far side horizontal
and its length along the wall a dimension (a flange without a wall starts
with 10 mm). For a `def` that has a `profile` already, the command makes
that profile's plane a `flange_wall` plane (a fixed plane of an earlier
design) with its stored frame where the definition's angle, radius and
position put the wall (`Move Plane1 onto the flange's wall`; nothing
when it is such a plane there already; a sketch that is not on a fixed or
`flange_wall` plane of its own is refused). Once the flange is in the
timeline, the plane follows the flange as it is there. It answers `{"sketch":"F5","plane":"F4","added":2}` (`added`:
the features it put before the flange, 0 when it moved the plane). The
flange then names the sketch: `"profile":"F5"`.


### Feature definitions > Profile selections

The `profiles` of extrude, revolve, sweep and helix select an area of
their sketch (mitcad#199), the same in a preview and in the feature:

- The `profile` query (`sketch`, `region`) gives the region a reference
  means now: `sketch`, `region` (its current key: the same key, or the main
  region found when the sketch changed), `regions` (the current keys of
  every region it means, the main one first: more than one when a change
  split it), `exact` (the key is the region's own); null when no region
  shares a curve with it. `profile_shape` (the bridge) draws all of them.

## Saving a component as a design

- `references`, in timeline order: `feature` and `feature_name` (the
  feature that refers; for made bodies and joints the one outside),
  `kind` (`sketch_plane`, `projection`, `construction`, `body`,
  `made_bodies`, `cut_target`, `joint`, `point`, `axis`, `profile`:
  mitcad#3585), `target` (where
  it points: an
  occurrence path's name such as `Plate:1`, or the component a feature
  outside is in), `frozen` (false: left out) and `message`, one line for
  the user (`Sketch2: its projection of Plate:1, frozen at its current
  geometry`; `Move3: its point on Plate:1, frozen at its current
  geometry`).

#### Import and export > .f3d import with the timeline > From the dump IR

| IR `objectType` | MitCad | Fields |
|---|---|---|
| `FilletFeature` | `fillet` | each `edgeSets[]` item a set: `ConstantRadiusFilletEdgeSet` → `constant` (`radius`), `ChordLengthFilletEdgeSet` → `chord_length`, `VariableRadiusFilletEdgeSet` → `variable` (`startRadius`, `endRadius`; `midRadii` with `midPositions` → `mid`), an asymmetric set (`offsetOne`, `offsetTwo`, `isFlipped`) → `asymmetric` (`distance1`, `distance2`, `flip`; `offsetOne` on the face on the left of the file edge's direction, the other face with `isFlipped` (mitcad#3922), the other way round a guess the history may pick); `continuity` Curvature (or legacy `isG2`) → `curvature` with `tangencyWeight` → `tangency_weight`, except on an asymmetric set, which the file rounds with the conic whatever its flag says (that reading only after the conic ones, as a guess, mitcad#3922); `isTangentChain` → `tangent_chain`; `isRollingBallCorner` → `rolling_ball_corners`; entities that are faces → `faces`, a feature → its faces. a variable set takes `"law": "natural"` and, as one edge without a tangent chain, the `start_vertex` at the file edge's start point (mitcad#3687); a set with mid radii is matched within the plain tolerance. G2 and asymmetric sets and setback corners follow MitCad's own conventions, so they are matched against the history within 0.5 %; what the kernel cannot build falls back |
| `ChamferFeature` | `chamfer` | `EqualDistanceChamferEdgeSet` → `equal_distance`; `TwoDistancesChamferEdgeSet` → `two_distances` with `reference_face` = the face left of each edge (sets split by face), `isFlipped` → `flip`; `DistanceAndAngleChamferEdgeSet` → `distance_angle` with `reference_face` = the face right of the edge, `isFlipped` → `flip`; `cornerType` `ChamferCornerType`, `MiterCornerType`, `BlendCornerType` → `corner` `chamfer`, `miter`, `blend` (miter and blend matched within 0.5 %) |
| `ShellFeature` | `shell` | `inputEntities` faces → `faces`, a body → none; `insideThickness`, `outsideThickness`, `isTangentChain`, `shellType` RoundedOffset → `rounded` |
| `DraftFeature` | `draft` | `inputFaces` → `faces` (one feature per body), `plane` (a planar face or a plane) → `plane`, `draftDefinition.angle` → `angle`, `isTangentChain` → `tangent_chain`; `flip` for a face (the `.f3d` file pulls out of the material) or `_ipt_flip` (the `.ipt` decoder's, from the pull direction it read, mitcad#2789), the other way a guess after it; a second angle and a parting-line draft about one face as guesses; a zero angle, several neutral faces or parting faces → fallback (mitcad#1363) |
| `OffsetFacesFeature` (Press Pull) | `offset_face` | `faces` (one feature per body), `distance` |
| `DeleteFaceFeature` | `delete_face` | `deletedFaces` by their names (one feature per body); the faces are found among the replay's by a point on them |
| `ReplaceFaceFeature` | `replace_face` | `targetFaces`: a construction plane → `plane`, one face → `face` (a planar face of a body the replay lacks → a fixed plane), all faces of one body or a body → `body`. Dumps do not record the faces replaced (`sourceFaces` or `inputFaces` are read when a dump has them): the history gives them, the faces of the body the next state changed whose points it no longer has on its faces; listed in full with `tangent_chain` false. Matched against the history within 0.5 %; without a history, or with a target the replay lacks (a curved face of a surface body), fallback |
| `SplitBodyFeature` | `split_body` | `splitBodies` → `bodies`, `splittingTool` → plane / face / body / sketch (a plane the file no longer has comes with the geometry it kept), further tools of the file's selection (`splittingTools`) → `more_tools`, `isSplittingToolExtended` → `extend`; IR body names after the step name the pieces |
| `RemoveFeature` | `remove_body` | `itemToRemove` (a body) → `bodies`; the body leaves the history's states from the replay's on |
| `SplitFaceFeature` | | not translated (fallback) |
| `CombineFeature` | `combine` | `targetBody` → `target`, `toolBodies` → `tools`, `operation` (Join/Cut/IntersectFeatureOperation), `isKeepToolBodies` → `keep_tools` (tools consumed: the history's copies of them are left out from the combine's state on, mitcad#96); `isNewComponent`: the combine goes into the component the import puts the item in |
| `MirrorFeature` | `mirror` | `patternEntityType` + `inputEntities` → `objects` (Faces → faces of one body, Features, Bodies; not Occurrences), `mirrorPlane` (origin `XY`/`XZ`/`YZ` → origin plane; other construction planes → a fixed plane from `geometry`; face fingerprint → face), `isCombine` → `combine` (the stream decoder's, then the other way as a guess; not given: separate copies, then joined), `patternComputeOption` → `compute` |
| `RectangularPatternFeature` | `rectangular_pattern` | `directionOne/TwoEntity` → axes (origin X/Y/Z, edge, fixed from `directionOne/Two` when the entity is null or a sketch line), `quantityOne/Two`, `distanceOne/Two`, `isSymmetricInDirectionOne/Two`, `patternDistanceType` (Extent/Spacing), `patternComputeOption`, `suppressedElementsIds` → `suppressed_elements` matched by `outputs.patternElements[].transform`; without directions (the oldest item version, mitcad#74) the history checks guesses: direction one along an origin axis, two across it at 90°, 60° or 120°, both symmetric or not (`core/import/docs/f3d-history.md`). For this and the circular and path patterns, tapped holes among the features come with their threads, then (inferred) without them: a pattern whose copies the file keeps as plain bores (mitcad#733) |
| `CircularPatternFeature` | `circular_pattern` | `axis` (a sketch circle or arc: the axis through its centre, the line the stream decoder's `_f3d_axis` gives where the sketch faces the other way; an axis entity not found: that line), `quantity`, `totalAngle` → `angle`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds` |
| `PathPatternFeature` | `path_pattern` | `inputEntities` → `objects`, `path` (one sketch curve → `{"sketch", "curve"}`, lines and arcs of one sketch → `{"sketch", "curves"}`; edges are not translated), `quantity`, `distance`, `patternDistanceType`, `startPoint` → `start`, `isFlipDirection` → `flip`, `isOrientationAlongPath` → `along_path`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds` (mitcad#468). The stream decoder gives the flip, orientation and symmetry, and instead of `startPoint` the patterned objects' centre → `start_point`; a pattern of features that made no body → `combine` (mitcad#673). Where a flag is not given: the default, then the other way as a guess the history checks ([core/import/docs/f3d-history.md](../../import/docs/f3d-history.md#path-patterns-mitcad468)) |
| `MoveFeature` | `move` | bodies of `inputEntities`; `transform` (rigid, cm) → `free` matrix, or `moveFeatureDefinition` (`TranslateXYZ`, `TranslateAlongEntity`, `Rotate`, `PointToPoint`, `PointToPosition`) to keep it editable; moves of faces are unsupported |
| `CopyPasteBody` | `move` with `copy: true` | `sourceBody` (decoded from the file's item inputs), an identity `free` move; a cut and paste into another component is not translated, and one whose body the file lost keeps the cached result |
| Align (not in the API) | `move` (`free`) or `align` | |
| `ScaleFeature` | `scale` | `inputEntities` (bodies), `point` (origin point → origin, vertex, else fixed), `isUniform`, `scaleFactor`, `xScale`, `yScale`, `zScale` |
| `Box/Cylinder/Sphere/TorusFeature` | `box`, `cylinder`, `sphere`, `torus` | sizes from `parameters.model` by `createdBy` (`DistanceX` the width and `DistanceY` the length of a box); the placement (not in the API) from the stream decoder: `plane` (the plane or face), `frame` and `placement` (4x4 matrices in cm: the point `p` of the primitive's own frame is at `frame * placement * p`; the box's width along its x, its length along y, its height along z; the cylinder's, sphere's and torus' base or centre at the origin, the axis z), `operation`, `participantBodies`, a torus' `torusPosition`; the matrices are expressed in the frame MitCad gives the plane (a box whose edges run along it and whose base lies in it, an axis along its normal), a face the replay has not (the history state lacks it) by the replay's planar face in the same plane |
| `SweepFeature` | `sweep` | `profile` → `profiles` (as for extrude), `path` → `path`, `guideRail` → `guide_rail` with `rail_point` `plane` (mitcad#469), `orientation` (Perpendicular/ParallelOrientationType), `twistAngle` → `twist_angle`, `taperAngle` → `taper_angle`, `profileScaling` (SweepProfileScale/Stretch/NoScalingOption) → `profile_scaling`, `distanceOne`/`distanceTwo` → `extent` `partial` unless both 1, `isDirectionFlipped` → `flip` (with a guide rail the other way first; then the other direction where a partial extent or a rail makes it differ), `operation`, `participantBodies`; `guideSurfaces` → `guide_surfaces` (mitcad#157: each face found by its fingerprint, as other face inputs, with every piece of it the replay splits; a `guideRail` given with them is not used; perpendicular only; faces without geometry → fallback); a path or guide surface on another component's body → `body_links` (mitcad#161), the sweep in its profile's component; a path edge the replay splits → its pieces in order; `extent` FullExtents and `isSolid` false → fallback. From the stream decoder, which gives a profile's sketch only and neither `orientation`, `profileScaling` nor `isDirectionFlipped`, the history picks among the sketch's regions, `distanceTwo` 0 as none or as given, both directions, perpendicular then parallel (scale, then stretch and none with a rail) |
| `LoftFeature` | `loft` | `loftSections[]` by `index`: `entity` a profile → `profile`, a face → `face`, a path of a body's edges (`PathEntity` items of `BRepEdge`s, or one edge; the section of tangent and smooth conditions) → `face`, the face of that body the edges go round (each of them borders it and it has no others), a sketch point, a construction point or a vertex → `point`; first and last `endCondition`: `LoftFreeEndCondition` → none, `LoftPointSharpEndCondition` → `point_sharp`, `LoftDirectionEndCondition` → `direction` (`angle`, `weight`, `"fit": "quarters"`, mitcad#2794), `LoftTangentEndCondition` → `tangent`, `LoftSmoothEndCondition` → `smooth`, `LoftPointTangentEndCondition` → `point_tangent` (`weight`); `centerLineOrRails` with `isCenterLine` → `centerline`, else `rails`; `isClosed` → `closed`, `isSolid` false → `surface`; `operation`, `participantBodies` (the IR has no ruled loft). A loft with end conditions or rails is kept when it matches the history within 0.5 % (see [loft](#loft)). A profile without its area (the stream decoder gives its sketch only) is each of the sketch's regions in turn, the history picking, at most twelve choices of all sections |
| `PipeFeature` | `pipe` | `path`, `sectionType` (Circular/Square/TriangularPipeSectionType) → `section`, `sectionSize` → `size`, `isHollow` with `sectionThickness` → `thickness`, `distanceOne`/`distanceTwo` → `extent`, `operation`, `participantBodies`. Without `sectionType` and `isHollow` (the stream decoder): a solid circle first, then hollow with `sectionThickness`, square and triangular, the history picking |
| `CoilFeature` | `coil` | the sizes (`parameters.model` by `role`), `coilType` (`PitchAndRevolution`, `RevolutionAndHeight`, `PitchAndHeight`, `SpiralCoilType`) → `helix`, `sectionType` → `section`, `sectionPosition` → `section_position`, `isClockwise` (the default is true: a right-handed helix) → `clockwise` (inverted), `angle` → `angle`, `plane`, `frame` and `placement` as for the primitives (the coil must rise along the plane's normal and start on its x axis), `operation`, `participantBodies` |
| `RibFeature`, `WebFeature` | | not translated (fallback): no inputs are recorded besides thickness and depth |
| `RibFeature` of the `.ipt` decoder | `rib` | (mitcad#2790) `ribCurves` (`PathEntity` items of sketch curves in order along the chain) → `curves`, `thickness`, `thicknessLocation` → `thickness_location`, `extent` (`to_next` or `depth`), `_ipt_flip` (the decoder's flip that grows the rib to the side the file's does) → `flip`, the other side as a guess after it, `participantBodies` → `participants`; `_ipt_rib_error` (what the decoder could not settle) → fallback |
| `BoundaryPatchFeature` of the `.ipt` decoder | `patch` | (mitcad#2790) `profile` (profile references measured by area and centroid, as an extrusion's) → `profiles`, the sketch's regions picked as an extrusion's are; regions alike as guesses |
| `ThreadFeature` | `thread` | `inputCylindricalFaces` (resolved through `point_on_face`) → `faces`; `threadInfo`: `threadType` ISO Metric profile and other metric `M` sizes → `iso_metric`, ANSI Unified → `unified`, BSP Pipe Threads → `whitworth` with `G <size>-<tpi>` → `G <size>`, NPT and ANSI Taper Pipe Threads → `npt`, ISO Taper → `iso_taper` (mitcad#733), others fallback; `threadDesignation` → `designation`, `threadClass` → `class` when MitCad lists it for the face's side (else left out), `isRightHanded` → `right_handed`; `isModeled` true → `modeled` with `diameters` from `majorDiameter`, `minorDiameter` and `pitchDiameter` and the `angle` the next history state shows on each face (one `thread` per face; Whitworth and ISO 7-1 fall back); a taper pipe thread (`isTapered`, the stream decoder's `_f3d_taper`) takes `diameters` where it starts: the pitch diameter at its small end grown by the taper over its length, the height above and below it, tried first without sizing the faces; `isFullLength` false → `length` (`threadLength`), `offset` (`threadOffset`) and `location` (`threadLocation`, swapped where MitCad's cylinder axis runs against the face's `geometry.axis`). First with an `offset_face` of each face to the thread's major (external) or minor (internal) diameter, as the file sizes threaded faces, and one of each chamfer at the face's ends (a cone about its axis from an end circle, narrowing away from a shaft, widening away from a bore) by the radial step times the cosine of its angle to the axis, so that it moves along the radius with the face as in the file (mitcad#335); a rounding at the face's ends (a torus about its axis centred in an end's plane, its tube meeting the face along the end circle, with one other neighbour) keeps its radius and moves with the face, as the file moves the fillet under a screw's head: a `delete_face` of it before the offset and a `fillet` of the edge between the face and that neighbour with its radius after (mitcad#3924); then with a tube between the two radii (`cylinder`s and `combine`s) cut from or joined to the body, then without |
| `HoleFeature` tapped (`holeTapType` Tapped) | `hole` + `thread` | the hole with its diameter (then `tappedHoleInfo.minorDiameter`), and a `thread` on `hole<i>.wall` with the size of `tappedHoleInfo` (as for `ThreadFeature`; for `thread.isModeled` modelled with its diameters and the angle the thread's state shows on each wall, measured on the hole made alone first, one `thread` per angle, mitcad#733), and for `thread.isFullLength` false `length` and `offset` from the hole's start (`low_end`); a taper pipe thread (cosmetic too) with its `diameters` at the start and `low_end` (the hole's start, mitcad#733); then the hole without the thread. The stream decoder takes a hole's thread from its sub-items, else the thread that names the hole; a modelled or taper pipe thread's operations end the hole's state |
| `HoleFeature` | `hole` | `position` (the stream decoder: every point of `_f3d_positions`) on the planar face named by `holePositionDefinition` or through the point, `holeType` Simple/Counterbore/Countersink with `counterboreDiameter`/`Depth` or `countersinkDiameter`/`Angle`, `holeDiameter`, `tipAngle` (180° → `flat`), `extentDefinition` `DistanceExtentDefinition` → `distance`, `ThroughAllExtentDefinition` or `AllExtentDefinition` → `through_all` (others fall back; with the stream decoder's `_f3d_through_all` through all first, checked by the history), `isDefaultDirection` false → `flip`; one hole whose `holePositionDefinition` (`PlaneAndOffsetsHolePositionDefinition`) gives two edges and their distances → `face_offsets` first, on a cylindrical face one face and a distance from it → `cylinder_offset` first (mitcad#719), unless the hole they give does not lie where the item's state has its hole (points round the inside of its wall in the state's material) while the point's does: then after the point (mitcad#733); a tapped hole's modelled thread is checked against the thread's own state (the hole's last); without a position, the holes the history shows (tried after the decoded definitions) |
| `Joint` | `joint` | in the component its occurrence paths start in (`_f3d.context_component`); `occurrenceOne` → `a`, `occurrenceTwo` → `b` (`_f3d.path` of occurrence objects → occurrence uids, occurrences of components of other documents included: they are occurrences of empty components; a level inside one leaves the joint out); each side's stored frame (`_f3d.frames`, else `geometryOrOrigin*`) on geometry of the side's component that gives it (a joint origin, construction geometry, a circular edge, a planar face or a face of revolution, with a `frame_override` for the rest; on a component of another document its `"origin"`), else a fixed plane; `jointMotion` → `kind` (`slide_axis` by the motion's slot), the values the motions have where the file places the occurrences (from the frames, mitcad#87: a joint that cannot hold there is not added), `rotationLimits` → `rz`'s and `slideLimits` → the slide's `limits` where they hold those values (else left out), the values → `position` where the rest value is another; `_f3d.opposed` → `flip`, `angle` → `angle`, `offset` → `offset` (an offset the file stores rounded takes the placements' value, mitcad#81), `offsetX`/`offsetY` move `b`'s origin. Kept only where every occurrence stays where it was or goes where the file places it after the item or at the end of its timeline (the occurrences' `_f3d.placements`, else its last captured position, else its stored transform); else an `as_built_joint` of the placements with a warning ([core/import/docs/f3d-components.md](../../import/docs/f3d-components.md#joints)) |
| `AsBuiltJoint` | `as_built_joint` | `occurrenceOne`/`Two` → `a`/`b`, `relative` from the placements at its point of the timeline (`_f3d.placements` checked against them, a warning where they differ), `jointMotion` → `kind`, its motion frame `origin` the recorded frame (on geometry of `b`'s component, else of `a`'s, else fixed on `b`), its limits where the recorded placement is the file's and they hold 0 (a rest value other than 0 → `position` 0) |
| `RigidGroup` (an as-built joint of motion type 11) | `rigid_group` | `occurrences` → the occurrences of its component they are or are in (members below the top level and inside components of other documents move with them); with the component's own geometry among them, rigid `as_built_joint`s of each to it |
| `JointOrigin` | `joint_origin` | in the owning component: `geometry` → geometry that gives the frame before `angle` and `offsetZ` (`"origin"` for the component's origin point, a face or edge, else a fixed plane), `angle` → `angle`, `offsetZ` → `offset`; checked against the file's frame, else that frame fixed |
| `GroundOccurrence` | | `occurrence` → the occurrence is grounded; with `isGrounded` false (an unground item, mitcad#2706) it is freed again: an occurrence ends grounded where its last ground item grounds it |
| `Snapshot` (captured position) | `capture_position` | one per component whose occurrences it places: `positions[]` (`occurrence` paths from the item's component, `transform` there; for a captured position of joints' values, the occurrences whose `_f3d.placements` name it) → each occurrence at its placement in its parent; positions inside components of other documents and of grounded occurrences are left out (`partial`) |
| `GeometricRelationship` | `constraint_set` | in the component its rows' paths start in, a row per decoded constraint (`rows[]`): side two → `a`, side one → `b` (a point or an axis on a plane: it → `a`, the plane → `b`); each frame (`_f3d.frames`) on geometry of the component the path ends in that gives its plane, axis, circle or point (nearest the picked point first), else fixed geometry with the frame; on a component of another document fixed geometry there; two planes, a plane and a circle, a point or an axis on a plane, two axes → `align`, two circles → `insert`, a centring → `center` (`a`, `a2`, `b`, `b2`), an angle → `angle`; `flip` and the sign of `offset` (the parameter, negated where MitCad's normal is the other way) from the references where the file places the occurrences; a side inside a component of another document whose document is not linked goes on that component's occurrence in this design, its frame moved by where the file places the side's own occurrence inside it (the placement kept with its faces and edges, `_f3d.context`); rows that do not hold there, sides inside components of other documents without that placement and circles on components of other documents are left out with the reason ([core/import/docs/f3d-components.md](../../import/docs/f3d-components.md#assembly-relationships)) |
| `TangentRelationship` | `constraint_set` | one `tangent` row between the planar, cylindrical or spherical faces the file's points lie on (`flip` where they touch inside); else left out with the reason |
| Items the stream decoder names by their class only (`ComponentInsert`, `Group`, `FlangeFeature`, ...) | | those without geometry are skipped with what they are, the others are not translated (fallback) with the reason ([core/import/docs/f3d-components.md](../../import/docs/f3d-components.md#items-without-a-translation)) |

## CAM: a turning tool's insert and holder

| Query | Fields | Result |
|---|---|---|
| `cam_tool_shape` | `tool` (as `cam_tool_put`'s) | `{tool, back_angle, insert, holder, nose_radius_from_code, outline: {insert, holder}}`: the tool as `cam_tool_put` would keep it, resolved by the same rules; for a turning tool or boring bar with an insert, its back angle (180 − approach − tip, degrees: the steepest wall falling towards the chuck it can follow down without its trailing edge cutting the wall behind it), the codes as read (`insert`: `{text, shape, shape_name, tip_angle, clearance, edge_length, inscribed_circle, thickness, nose_radius}`, `holder`: `{text, bar, clamping, shape, style, approach_angle, hand, size}`, null without a code), whether the nose radius is the insert code's, and the outline of the insert and of its holder as `[x, z]` polygons from the controlled point: a boring bar below the axis (the bore's side), a left-hand tool towards −Z. For other tools only `tool`, and for a milling tool `profile`: its revolved outline as `[r, h]` points in millimetres from the tip up (tip, neck, shank; null for a router bit), `tool_holder`: its holder of the holder library as `cam_holders` gives it (null without one) and `holder_note`: a shank outside what the holder grips ("BT40-ER16-70 grips shanks of 1 to 10 mm, not 12 mm.") or a holder named in words ("Shrink fit is not in the holder library: the simulation draws the machine's spindle nose above the tool."), null otherwise. Nothing is kept, and the design is unchanged |
| `cam_tool_bodies` | `setup` | What Simulate's player draws for each operation's tool (simulation S4a): `{setup, operations: [{id, tool, body}]}`. `body` of a milling tool: `{kind: "mill", profile, flute_length, stick_out, holder, spindle}`: its revolved outline (`[r, h]` mm from the tip up, as `cam_tool_shape`'s `profile`), its holder of the holder library as `cam_holders` gives it (its outline from the holder's nose, which sits at the stick-out) or null (a holder of the user's own, TL6b: `{name, profile, gauge_length, nose_length, own: true, mesh: {vertices, triangles}}`, its picture the part's mesh as flat lists, `[x, y, h]` per vertex up from the nose's face, and no spindle nose), and without one the machine's spindle nose `{diameter, length}` (null when the machine has none). A turning tool or boring bar: `{kind: "turn", outline: {insert, holder}, inside, thickness, holder_size}`: the outlines as `cam_tool_shape`'s (`[x, z]` from the controlled point; an 80° insert in a 95° holder without codes), the insert's thickness (its code's, else 4.76 mm) and the holder's size (the tool's diameter). Other lathe tools and an operation whose tool is not in the library: null. Refused without a machine. Nothing is computed but the outlines |
| `cam_holders` | `name` (optional) | The holder library (docs/cam.md "The holder library"): `{holders, tapers, systems, max_gauge_length}`: the common holders, each `{name, taper, system, kind ("collet_chuck", "drill_chuck"), gauge_length, grips: [min, max], nose_length, profile}` (`profile`: the revolved outline, `[r, h]` mm from the holder's nose up to the gauge line, starting and ending on the axis), the tapers `{name, flange_diameter, flange_height, systems: [{name, min_gauge_length}]}` and the nose systems `{name, kind, nose_diameter, nose_length, grips}`. With `name` (`BT40-ER32-70`, any spelling): `{holder}`, the holder it makes; refused in words when the library cannot make it ("A BT40 ER32 holder needs a gauge length of 63.5 to 400 mm.") or the name is not written as taper, system and gauge length. `cam_tool_put` keeps such a name as the library writes it and refuses one the library cannot make ("Tool 1: The holder library has no ER50 on BT30: …"); any other holder name is kept as given. `own` (TL6b): the holders of the user's own saved from bodies, the design's then the user's library's not in it, each `{name, id, gauge_length, diameter, in_design, library ("design" or "user"), path}`; `own_folder`: the user's library's holders folder (`cam/holders`, made when the first is saved; null without a user library); with `name` one of them is given first (`{holder: {name, profile, gauge_length, own: true}}`, the name case and spaces free) |
| `cam_holder_from_body` | `body`, `deviation` (optional, mm) | `{name, gauge_length, diameter, outline, triangles}` (TL6b, Save as Holder…): the holder a body makes, modelled as it sits in the spindle (its axis on Z, the gauge line on the XY plane, the holder down along −Z; one drawn standing nose up on XY is turned over): `outline` its revolved outline below the gauge line, `[r, h]` mm up from the nose's face, starting and ending on the axis; `name` the body's. Meshed within `deviation`, else the finest of 0.01 to 0.2 mm whose mesh has at most 20,000 triangles. Refused in words when nothing is below the gauge line, it is not round about Z, or its mesh has more than 100,000 triangles. The design is unchanged |

## Bead

| Field | Meaning |
|---|---|
| `body` | the sheet-metal body |
| `sketch` | a sketch on the front or back surface of one of its flat faces (the bead's face) |
| `curves` | the sketch's lines, arcs and circles: the centre lines. Those meeting end to end make one bead; separate chains are separate beads of the feature |
| `profile` | `round` (default: a circular arc across, at most half as deep as it is wide), `u` (flanks normal to the face, a bottom of radius `width / 2`), `v`, `trapezoid` (flanks at `angle`, a flat crown) |
| `width` | across the bead on its face, between the lips' virtual sharps |
| `depth` | from the face to the crown's virtual sharp |
| `direction` | `out` (default): the face stands out, a rib on its side; `in`: the face is pressed in, the rib on the other side |
| `ends` | `round` (default: the section turned half a turn about the end) or `run_out` (a straight ramp from the face up to the crown) |
| `run_out` | a run-out's length along the centre line between its virtual sharps (default: the width) |
| `angle` | a trapezoid's flank angle to the face (default 60 degrees) |
| `radius` | the inside radius of the bead's bends (default: the rules' bend radius) |

## CAM: Points profiles for turning

**Turn Roughing and Turn Finishing** take `turning.profile` (a profile's
id; the model's section when left out). The operation follows the
profile on its side (`outside` or `inside`) with the setup's stock and
its own limits, allowances and plunge, as it follows the model:

- The profile an operation follows is part of its fingerprint: editing
  it puts that operation out of date (and a finish counting a roughing
  that follows it); editing another profile does not. Operations
  without `profile` keep their toolpaths and generate as before.

## Sheet Parts options: picked flange sizes, corner shapes, double bend shapes, chamfer by angle

**`sheet_flange`: sizes from picked geometry** (`sheet/folded/flange_refs.rs`).
The picks are references (`features/geom_ref.rs`) read as the flange is
evaluated, in the frame of its (first) edge as the input sheet has it;
the flange is then built as one with those sizes typed, so a pick that
moves (a construction plane's offset edited, a face moved) moves the
wall on the next recompute. The picks are the flange's dependencies
(`SheetFlangeDef::picked`). A flange with a `hem`, a `corner` joint or a
`profile` takes none (`A flange with a profile sketch, a hem or a corner
joint takes its sizes from them, not from picked geometry; …`).

## Portions of sketch curves and profiles assembled across sketches

A `loft` section `{"type": "profile_curves", "entries": [...]}` is the
area of one closed loop of such curves, without holes (`a loft section
of curves is one closed loop of them, without holes`), as a `profile`
section.

## Router Edge and router bits

Woodworking router bits, in the CAM tool library and cut into the model
(step 6 of mitcad#2604). A router bit is a body of revolution: its
cutting edge is a half profile in (r, h), r from the bit's axis and h up
from the cutter's lowest point; a bearing, when the bit has one, turns
below the cutter and does not cut (`core/cam/src/router.rs`,
`RouterBit`). The profiles and the sizes each uses (lengths in mm, the
bearing by its diameter, zero or left out for none):

| `profile` | Sizes | The cutting edge |
| --- | --- | --- |
| `straight` | `diameter`, `length` | square: the diameter over the cutting length |
| `dovetail` | `diameter`, `length`, `angle` (default 14°) | widest at the bottom, its sides `angle` from the axis, narrowing upwards |
| `chamfer` | `diameter`, `angle` (default 45°) | a cone from the bearing's radius (or the tip) out to the diameter |
| `roundover` | `radius` | a concave quarter circle out from the bearing: a round on the edge |
| `cove` | `radius` | a convex quarter circle: a cove on the edge |
| `ogee` | `radius` | a roundover then a cove, both of `radius`, `2 radius` high |
| `bead` | `radius`, `quirk` | a roundover with a step `quirk` into both faces beside it |
| `custom` | `points` | `[r, h]` points from the bottom up (h never falling, at most 200), joined by lines |

| Field | |
| --- | --- |
| `body`, `face` | the body and the planar face the router sits on |
| `edges` | edges of the face the bearing runs along (along edges) |
| `path` | sketch curves (a path as Sweep's) the bit's centre follows, instead of `edges` |
| `profile`, `diameter`, `radius`, `angle` (radians, a value with its unit), `length`, `quirk`, `bearing`, `points` | the bit, as above |
| `profile_sketch` | a custom profile drawn in a sketch instead of `points`: `{"sketch", "curves"}`, straight lines joined end to end (section *Router Edge's round inside corners, profiles drawn in a sketch and library bits (mitcad#2604)*) |
| `depth` | how deep the cutter's lowest point goes below the face |
| `ends` | a path's ends: `through` (default: both run out through the body), `stopped` (both end with the bit's round), `stopped_start`, `stopped_end` |

## Sketch profiles of another component

- Where: `profiles` of Extrude, Revolve, Sweep, Patch, Emboss, Helix, Cell
  Grid, Sheet Face, Sheet Cut and Perforate's `outline`, a Flex item's
  `profile`, and a Loft's `profile` section (`{"type": "profile",
  "sketch": …, "region": …, "link": {…}}`).

### Folded sheet features > A flange along a straight run

`"run": true` on a `sheet_flange` of one edge makes its edge the straight
run of its `boundary`: the boundary and the boundaries before and after it
in its loop that continue it in a line and are joined to no other domain (a
face over collinear sketch lines has a wall per line). The flange is then
one bend and one wall along the whole run, its offsets and width measured
along the run (a width from the run's middle), the face cut back along all
of it, as on a body whose edge there is one (the `.f3d` import's flange on
such an edge). A run that is the boundary alone is the plain flange. It is
refused with `boundaries`, a corner gap or miters, a `profile`, and at
position `edge` (the bend needs a setback line to cut back to). Left out it
is false and not written.

`"relieve_ends": true` (mitcad#2117) gives a flange over its whole boundary
(no `offsets`, `width` or `profile`) the bend relief at each end where the
panel goes on along the bend line (the outline turns away from the material
there, a concave corner, or goes on straight past the end): that end is
an offset end of the relief's width, the relief cut there as at any offset
end, so the bend never meets unbent material. Ends at convex corners stay
whole. The `.f3d` import sets it on its edge flanges (their bend relief).
Left out it is false and not written.

### Folded sheet features > A flange on several edges

`corner_gap` (a length, expression allowed) is the gap at the corners;
left out it is the sheet's thickness. Where a corner shortens a bend, the
face beside it is cut back to the bend's tangent line up to the edge's
end (generated curves `70` to `73` at the edge's start and `80` to `83`
at its end, plus `100 k`), across a bend there as a flange's trim goes on
through it (mitcad#211); the wall runs on past its bend's end (its root
there free: curves `55` before, `56` after the bend) to the miter, also
beyond the edge's end where the corner lets it (a hopper's walls leaning
outward), the miter's edge the curve `58` at the edge's start and `59` at
its end. A free end of the flange that meets an existing flange of the
sheet across a bend ends `corner_gap` short of that flange's wall, which
is never cut (mitcad#1877); a single-edge flange with `corner_gap` does
the same. The end lies at an end of a bend's tangent line (on either
side of the bend), and across the bend lies either a wall of another
flange (the end lies where that flange's bend starts, or on the far side
of a bend from a flange's wall): that wall runs past, and this flange's
wall and bend keep `corner_gap` short of its surface; or a panel with
another flange on the edge that meets this end across the bend (its bend
ends across from the end, at most that flange's setback away, where its
trim cut the bend across back): this flange keeps `corner_gap` short of
that flange's wall, and where the two walls lie in one plane (or touch
face to face) short of the plane square to that flange's edge through
the farthest its wall and bend reach towards this end; walls in one plane
need a gap above 0, else the flange is refused in words. A flange on
several edges, or with a `corner_gap`, covers each edge whole with a plain wall: `profile`, `hem`,
`corner`, `offsets` and `width` are refused, as are Position `edge` and a
length that leaves no wall. Every edit of the edges, the faces they lie
on, the length, angle, radius or position recomputes the miters; Unfold
and the Flat Pattern develop the walls with their gaps. At a corner
across a recorded gap the walls are mitred exactly as at a touching
corner: Miter, `corner_miters`, `corner_gap`, a negative `angle` (Flip)
and every Position work unchanged, and each new wall and bend stays on its
side of the corner's bisecting plane, clear of the gap's other panel. Walls that still
meet are refused naming the flanges (`sheet walls SheetFlange3 and
SheetFlange3 (wall 2) pass through each other. Make the Corner Gap
larger, or change the flange's angle, length or position so that its
walls clear each other at the corners.`).

### Sheet Unfold, Refold and Flat Pattern > A lip on the top edge of a wall

A plain flange on one edge (no `profile`, `hem`, `offsets`, `width`,
`run`, `relieve_ends` or half open `corner`; not At Edge) that meets such
a wall is built the way a flange with a `corner_gap` is; `corner: open`
is kept, as its Inner Length is all it changes. Any other flange is built
as before.

### BUILD: profile assemblies > Commands

- A click on a side (`at.geometry` a face, `at.point`) of a profile
  placed standing on its end (a part with `build.length`, role
  `profile`) takes the side's middle where the click is nearer its
  centre line than any slot's, else the nearest slot as before; with no
  `at.point`, or as near a slot as the middle, the slot. Other parts (a
  slider, a nut, a bracket) take the nearest slot.

### BUILD: timber construction > Lists

`build_cut_list` (a design without timber answers exactly as before):

- With profiled boards (*Profiled boards* below) the answer adds
  `profiled: true` and `totals.area`, and every row `profile`, `cover`
  and `area` (null for other rows).

### BUILD: timber construction > Profiled boards

Tongue and groove boards, shiplap and feather-edge cladding and deck boards
(mitcad#477; `build/profiled.rs`, tests `build/profiled_tests.rs`) are
timber members with a `board` block (docs/libraries.md, *Timber parts*):

- `profile`: `tongue_and_groove`, `shiplap`, `feather_edge` or `deck`;
  `cover` the width a board covers in a row (a deck board's: its width,
  when left out); `area` the section's area in mm²; `tongue`, `overlap`,
  `edge_radius` and `grooves` the sizes of its joint or edges (a row's own
  through `build.rows`). The section's box lies as any member's (centred,
  `section.width` its full width along X, the thickness along Y), its
  visible face towards +Y.

- **Against another board.** `build_place` with `at.geometry` a board's
  `tongue` frame mates the new board's `groove` there (its `tongue` in a
  `groove` frame): a `rigid` joint, flipped, so the new board lies beside
  it the cover width on, tongue into groove, its ends level (its length as
  `length` gives). The profiles must match: both boards of one `profile`
  and thickness, with the same tongue (length and thickness) or overlap
  within 0.01 mm; otherwise refused (`the profiles do not match: the
  tongues of <new> and <target> differ`). The answer's `place` is `frame`.

- **Lists.** A profiled board's `mass` and `volume` come from its
  `board.area`. With profiled boards the cut list adds `profiled: true`,
  each row `profile`, `cover` (mm) and `area` (m², the area covered: the
  cover width × length × quantity; a ripped board covers what is left of
  it up to its cover width), and `totals.area`. `build_parts` gives each
  part's `board`.

## Motion links

| `coupling` | Fields | `b` follows `a` |
|---|---|---|
| `ratio` | `ratio` (unitless, not zero) | `b = ratio · a + offset` (mm or radians each) |
| `gear` | `ra`, `rb` (sizes), `internal` | two turns: `b = −(ra / rb) · a + offset` (`+` for an internal, ring gear) |
| `rack_pinion` | `radius` (a size) | a turn and a slide, either way round: the slide travels `radius` per radian |
| `screw` | `lead` (a size) | a turn and a slide (a cylindrical joint's own two, or a revolute joint and a slider): `lead` per turn |
| `cam` | `profile`, `follower`, `tip` | the follower rides the cam's profile (below) |

- **Cam:** `a` is a revolute joint (the cam), `b` a slider (a translating
  follower) or a revolute joint (an oscillating one). `profile` is a joint
  origin on the side of `a` that turns: a planar face (its outer boundary)
  or curves of a sketch (`{"sketch": "F3", "curves": [...]}`: the profile
  they bound, the one sharing most of them, the largest with none). In the
  cam's fixed frame (the other side's frame) the profile lies square to
  the axis and turns by a's value. The follower's guide is the side of
  `b` on the part the cam turns against (else `b`'s own side `b`); a
  translating follower comes along its slide axis through its tip, from
  the side of the cam's axis its tip is on now; an oscillating one swings
  about its axis (along the cam's) from its arm pointing away from the
  cam's axis, toward the cam the way its arm is turned now. `follower`:
  `{"type": "knife"}` (default), `{"type": "roller", "radius": <size>}`
  or `{"type": "flat"}` (a sliding follower only). `tip`: the knife's
  point or the roller's centre on the follower (a joint origin; a roller
  picked by its round face is its own tip); without it a sliding follower's
  tip is its joint frame's origin; a swinging one needs it. Over one turn
  of the cam the follower stands where it first touches the profile (360
  samples, followed sample by sample for a swinging one; a jump off the
  profile is refused), its value there with its tip where it is now along
  its line (or arm): it touches the cam, `offset` added. Between samples a
  monotone cubic.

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

| Query | Fields | Result |
|---|---|---|
| `pulley_values` | `uid` (a pulley feature) or `def` (a definition as `add_feature` takes it, without `type`); `belt_lengths` (optional: catalogue belt lengths in mm) | `kind`, `tooth_width` (the toothed width), `length` (along the axis); `bore_diameter` (given, or a seated pulley's from its shaft at the timeline marker, with `shaft_diameter` and the `seat` as `seat_frame` gives it); `flange_diameter` and `hub_diameter` (given or worked out, with flanges and a hub) and `computed` (those worked out, so that a panel shows them as computed until one is typed); with a profile `profile`, `pitch`, `pitch_line_offset`, `min_teeth`; the toothed kinds' `teeth`, `pitch_diameter`, `outside_diameter`, `root_diameter`; an idler's `diameter` (and `outside_diameter`); `section_area` (the toothed or running section's, without bore and flanges); with `belt_with` `center_distance`, `mate` (the other pulley's uid), `belt_length` (the belt's pitch length), `wrap_angles` (on the smaller and the larger pulley), `belt_teeth` (belt_length / pitch, with a profile), `teeth_in_mesh` (whole teeth on the smaller toothed pulley), `catalogue_length` (the nearest of `belt_lengths`, only when given); `error` when the values make no pulley or no belt |

## Print profiles

**The `Print` property sets.** On a component (`C0` the root: the
design's), an occurrence or a body ([Properties](#properties)):

- `Print Printer` and `Print Process` hold the profile chosen there
  (`profile`, of the own type `Print printer profile` or `Print process
  profile`, whose values are the design's profiles of the kind) and
  values set there under MitCad's keys, typed by the key: yes/no,
  integers, lengths in mm (`length`, shown in the design's units), areas
  and volumes, other numbers with their unit as a label (`°C`, `mm/s`,
  percentages `%`), a number or a percentage, text, colours and outlines
  as text, choices as an own type `Print <key>` with the choices as its
  values. `set_property` takes the key and a value of it (its `type` and
  `unit` are the key's); a key of another set, a value not of the key, a
  profile the design has not and a key kept per slicer are refused.
  The queries give each such property its plain `name` too. The profile
  choice is the undo step `Use Printer Bench printer` (`Use Process
  ...`); with `library` (`base`, `user`, `project`) and `project` the
  `profile` value is that library's item, copied in first (or the
  design's copy of it reused) in the same undo step (mitcad#655).

| Query | Fields | Result |
|---|---|---|
| `print_profiles` | | the design's profiles: their fields (without `raw`), `raw_slicers`, `chosen_by` (the owners that chose each) |
| `print_settings` | `body` (uid or name) with `occurrence` (the path that places it), or `occurrence` (a path), or `component`; the root's when none is given | `levels` (`owner`, `level`, `name`: nearest first), `printer` and `process`: `profile` (`id`, `name`, `owner`, `level`, `owner_name`: the nearest chosen) and `values`, `filament`: `material` (`id`, `name`) and `values`; each value `key`, `name`, `value`, `text`, `unit`, `from` (`property`: `owner`, `level`, `owner_name`; `profile`: `profile`, `profile_name`, `owner`, `level`, `owner_name`; `material`: `material`, `material_name`); `slicer`: each slicer key's `slicer`, `key`, `value` and where it comes from |
| `build_volume` | | the root's printer: `printer` (`id`, `name`) or null, `bed` (its outline moved so that its middle is on the origin; null without one), `excluded`, `height`, `shift` (what the bed was moved by), `outside`: the shown bodies whose box is beyond the bed's outline or height, below the bed or over an excluded area: `body`, `occurrence` (uids `O1/O4`), `name`, `path_name`, `min`, `max`, `reasons` |

- **Chosen in one step.** `set_body_material`, `set_component_material`
  and `set_property` (the `profile` of `Print Printer` or `Print
  Process`) take `library` (`base`, `user`, `project`) beside the id, and
  `project`: the design's copy of that item is used, else the item is
  copied in, in the same undo step as the choice (named as the choice).

### Placement by picked geometry > Belt Drive

| Query | Fields | Result |
|---|---|---|
| `belt_drive` | `first`, `second` (`at` placements, or seats with their link as `gear_pair`'s), `ratio` (z2 / z1), `profile` (`gt2_2mm`, `gt2_3mm`, `htd_3m`, `htd_5m`, `t5`, `xl`); optional `belt_lengths` (catalogue pitch lengths, mm), `whole_teeth` (false), `min_teeth` (the table above), `max_teeth` (150; at most 1000, mitcad#748: a larger one, meant as "no limit", is refused with `max_teeth must be at most 1000 teeth, got …`; the search stops anyway at the first tooth count whose pulleys no longer fit between the axes), `min_teeth_in_mesh` (6), `ratio_tolerance` (0.02), `belts` (the nearest belts per candidate, 3), `limit` (20) | `center_distance` (`C`), `axial_offset`, `warning` (as `gear_pair`'s: the axes pointing opposite ways, else `… put the pulleys in one plane so that they run in one belt's plane`), `catalogue` (`given`, `library` or `whole_teeth`), `candidates`: `teeth` (`[z1, z2]`), `ratio`, `ratio_deviation`, `pitch_diameters`, `belt_length` (the pitch length at `C`), `teeth_in_mesh` (on the smaller pulley), `belts` (`length`, `teeth`, `center_distance`, `travel`, `fit`, and for a library belt `library`, `name`, `width`; the smallest travel first), `travel` and `fit` (the first belt's), `first` and `second` (`kind`: `toothed`, `profile`, `teeth`); an error when the axes are not parallel |
| `belt_check` | `pulleys` (two pulley features of one component, as built), optional `belt_lengths`, `whole_teeth` (false), `belts` (3) | the same check for a pair of pulleys already made, from their axes as built (their mount frames `bore`): `center_distance`, `axial_offset`, `warning` (as `belt_drive`'s, the opposite axes included), `belt_length`, `belt_teeth`, `wrap_angles`, `teeth_in_mesh`, `catalogue`, `belts` with their `travel` and `fit`, `fit` (the first belt's); an error when the pulleys share no belt (different profiles, overlapping pitch circles) or their axes are not parallel |
| `place_frame` | `at` (as a feature takes it) | where the placement puts a part at the timeline marker: `origin`, `x_axis`, `y_axis`, `axis` (the normal); with an `axis` form also `seat` (as `seat_frame` gives it; `diameter` null on an axis on its own); an error with the reason when a reference does not resolve |

### Flex > The `flex` feature

- `profile`: `{"sketch": "F4", "region": "r{…}"}`, a closed region of a
  sketch before the feature as the section instead of the item's
  `section`, followed when the sketch changes. The sketch's own
  coordinates are the section coordinates above (its origin on the route,
  its y axis away from the surface); where the sketch lies in the model
  does not matter. Saved as a type, its loops become an `outline`.

### Flex > Commands

| Command | Fields | Result |
|---|---|---|
| `flex.add_node` | `flex` (the feature's uid), `at` [x, y, z], `on` or `port` (optional, as a node's); with `occurrence` and `context` for geometry of another component, `twist` (optional), `place`: `"end"` (default: after the last node, the item grows), `"start"` (before the first) or `{"after": "n2"}` (between that node and the next) | `node` the new id |
| `flex.move_node` | `flex`, `node`, `at` [x, y, z] | the node put there: a free node at the point, an attached one at the point of its face, edge or point nearest to it (its attachment stays) |
| `flex.attach_node` | `flex`, `node`, one of `on` (a reference), `port` (a cap face) or `"free": true`; `at` (optional: where on the new face or edge; left out, where the node is now) | the node attached to that instead, or free in space where it is |
| `flex.delete_node` | `flex`, `node` | the route goes straight from the node before to the node after; refused when two nodes would not be left |
| `flex.set_twist` | `flex`, `node`, `twist` (radians) | |
| `flex.set_item` | `flex`, and what changes: `item` (the whole item, as in the definition) or `type` (the id of a [Flex type](#flex-types), copied into the item: a built-in one, or with `library` (`user`, `project`; `project` then the project's folder) one of that library), `profile` (`null`: the item's own section again), `bend_radius`, `bend_radius_edge`, `fixed_length` (values; `null` takes one away) | |

### Sheet process profiles > Standard boxes

`add_glue_flap` makes the flange's profile sketch on its wall
(`sheet_flange_profile`), turns its rectangle into a trapezoid (its root
along the edge `inset`, default 0, in from each end, its sides slanting in
by `taper` degrees, default 15, 0 to 60) and adds the flange with that
`profile`, one undo step "Glue Flap"; the answer has the flange's `uid` and
its `profile`. A taper and inset that leave no flap are refused in words;
a refused glue flap leaves nothing, not its profile's plane and sketch
either (mitcad#2527).
OCCT: `cli.sheet_glue_flap`; a **reverse crease** is a fold whose inside is on the
sheet's back: its crease row is matched as `inner`/`outer` by its side, and
the die line writes it on `CREASE_REVERSE`.

## CAM: turning on a lathe

Code: `core/cam/src/turning/` (`lathe`, `tool`, `profile`, `ops`,
`post`, `check`, `stock`), `core/model/src/document/cam/turning.rs`.
Tests: `core/cam/src/turning/` (the exact Fanuc program of a pin; a
shaft with a groove, a thread and a bore through every operation, both
posts, the program and lathe checks and the simulation),
`core/model-tests/cam/src/turning_tests.rs`.
