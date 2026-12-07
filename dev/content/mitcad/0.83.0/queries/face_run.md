{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "face_run",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/face_run.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/face_run.json)

Press Pull continued: \`press\_pull\` and the \`face\_run\` query

## Native reference text

## Press Pull continued: `press_pull` and the `face_run` query

Press Pull on a face has three ways to continue: **Offset**
([`offset_face`](commands.md#face-features-shell-draft-offset_face-delete_face-replace_face-split_body-split_face):
the face moves along its normal, its neighbours follow on their own
surfaces), **Straight** and **Along the walls**, the last two a feature
of their own:

```json
{"type": "press_pull", "body": "F2.b0", "faces": ["F2:end(r{c1})"], "continue": "along",
 "distance": 25}
{"type": "press_pull", "body": "F3.b0", "faces": ["F3:top"], "continue": "straight",
 "distance": 10, "taper_type": "scale", "end_scale": 1.1}
{"type": "press_pull", "body": "F3.b0", "faces": ["F3:top"], "continue": "straight",
 "distance": -10, "taper_type": "draft", "taper_angle": "-3 deg"}
```

| Field | Value |
|---|---|
| `body`, `faces` | planar faces of one body (each name every face it finds); each continues on its own |
| `continue` | `straight` (default): the face carried along its own normal, unturned, the new walls running straight from its outline (the face extruded as a profile and joined); `along`: the end follows the walls' course and the face turns with them, so that it stays square to the run (below) |
| `distance` | a value, mm, not zero: the length of the path of the face's area centre, an arc's along a turn. Positive out of the material (the new piece joined), negative into it (cut) |
| `taper_type` | `none` (default), `draft` or `scale` |
| `taper_angle` | `draft`: a value, between -85 and 85 degrees; each wall of the new piece leans by it from its edge on the face, outward positive, as Extrude's Taper Angle leans it (the outline grows, holes shrink; corners as Extrude's taper makes them), by `t tan(angle)` at run length `t` |
| `end_scale` | `scale`: a value, more than 0 (1.1 is 110 %): the face's whole outline grows or shrinks about its area centre, every point in proportion, linearly with the run's length to this at the end |

**Along the walls.** The faces beside the face (its walls) decide the run:

- all of revolution about one axis (tori, cones, cylinders and surfaces of
  revolution about it, spheres centred on it, planes square to it), as a
  Revolve or a bent sweep leaves them: the face is revolved about that
  axis. There is no limit at the walls' inner radius: the run can go
  round the whole bend, up to a closed ring (the end meeting the body's
  other end, both gone). A turn that would run into the body fails, "the
  turn runs into the body itself; make it shorter", the body's faces it
  reaches painted; one of a whole turn or more, "the turn comes round to
  the face itself; make it shorter";
- all parallel to one direction not in the face's plane (planes
  containing it, cylinders and extrusions along it): the face is carried
  along that direction, unturned;
- otherwise: "the walls do not continue as a turn or a straight run; use
  Offset or Straight", the walls that stop it painted.

Along a turn a taper grows linearly with the arc length: the end's
section is the face scaled (Scale) or as Extrude's taper leaves it at the
run's length (Draft), the sections between changing linearly along the
arc. On a round tube the two tapers make the same cone; on a profile with
corners and slots they differ (Draft narrows a slot as its walls lean,
Scale keeps its proportions). A face that is not flat fails ("the face is
not flat: Straight and Along the walls take a flat face; use Offset"), as
does a draft that closes the face before the end of the run ("the taper
closes the face to nothing before the end of the run; make the angle or
the distance smaller") and a scale of 0 or less.

**Names.** As an extrusion of a face (`extrude` with a face profile): the
new walls `<feature>:side(<edge>)` by the face's edge's name in the body,
the piece's cap on the face `<feature>:start(<face>)` (gone in the
result) and the moved end `<feature>:end(<face>)`, which also keeps the
face's own names, so that what referred to the face finds the moved end.
New walls on the surface of the walls they continue are joined with them
into one face holding both names. The body is not modified otherwise:
the feature changes `body` and keeps its uid
(`Kernel::press_pull`, `geometry/include/mitcad/geometry/press_pull.hpp`).

**The `face_run` query** tells Press Pull's panel how a face's walls
continue (its handle runs along the arc for a turn) and whether the face
is a feature's moving end, whose own edit Press Pull offers instead of a
new feature (`Kernel::face_run`):

| Fields | Result |
|---|---|
| `body`, `face` | `center` (its area center) and `normal` (out of the material) of the face, `reach` (mm, how far its outline reaches from the center at its farthest point: Scale's angle there is `atan(reach (end_scale - 1) / distance)`), `along`: `{"kind": "straight", "direction"}`, `{"kind": "turn", "origin", "axis", "radius"}` (the right hand turn about `axis` goes out of the material; `radius` the centre's distance from it) or `{"kind": "none", "refusal"}` (the error a person reads, with its places); `feature_end`: `{"uid", "name", "type", "input"}` where the face is the moving end of an `extrude` (Distance's end, both ends of Symmetric, Two Sides' start for `distance` and end for `distance2`, the end up to an object), a `revolve` (`angle`, `angle2` alike) or a `sweep` (`fraction`, `fraction2`), the input its panel moves it by (empty: none of its own); or the free end of a cut-to-length BUILD part (`derived_part`, input `length`, `name` the component's name, mitcad#2030: not the end it is placed from, none while its length is bound); else null |

A face that is not one face of the body, or not planar, is an error.

Tests: `geometry.suite.press_pull` (OCCT: a bent tube's end along the
bend past the walls' inner radius, past the bend's arc and round to a
closed ring, square to the run, by Pappus' volumes; Draft and Scale on a
T-slot bar's end and a round rod's, straight and along a bend, outward
and inward; the refusals), `core.model.features-surface`
(`press_pull_tests.rs`, mock kernel: fields, edit, undo, names after a
parameter change, the `face_run` query and its feature end), and the UI
test `tools/ui-scripts/press-pull-continued.mitcad-ui` on Linux, Windows
and macOS (`tools/ui-press-pull-continued-test.sh`,
`app.ui-windows-press-pull-continued`, `app.ui-macos-press-pull-continued`).


## BUILD: a part's automatic name

**Press Pull on a part's end.** The `face_run` query (*Press Pull
continued*) gives a cut-to-length BUILD part's free end a `feature_end`:
`{"uid": <its derived_part>, "name": <the component's name>, "type":
"derived_part", "input": "length"}`. The free end is the one its length
moves: not the end it is placed from (its joint's own frame, `end_b` for a
flipped part, else `end_a`), and neither end while its length is bound (to
a face, or along an edge). Press Pull then offers **Edit <part> Instead**,
which opens Derived Component at its Length; OK sends `build_edit` with
`length`, so the cut length, the cut list and the name follow.

Code: `core/model/src/build/auto_name.rs`
(`DocState::follow_build_designations`, called from `Document::apply`;
`is_automatic_name`), `core/model-api/src/press_pull.rs`
(`build_part_end`). Tests: `core/model-tests/build-frames/src/auto_name_tests.rs`
(a typed length and its undo, a suffixed name, a user's name, a bound
length, a formula, a row, a design saved before, the `face_run` ends),
`core/model-tests/build-timber/src/edge_tests.rs` (an along-edge member's
offsets), and the UI test `tools/ui-scripts/derived-part-edit.mitcad-ui`
(Press Pull on a profile's free end, Linux, Windows and macOS).
