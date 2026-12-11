{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "measurements",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/measurements.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/measurements.json)

Measurement objects

## Native reference text

## Measurement objects

Measurements kept in the design (mitcad#649; since mitcad#702 they are
[Annotations](#annotations), and these commands are their short forms;
`core/model/src/document/annotations.rs`, `api/measurements.rs`): the
application's Annotations window. Each has a `name` (`Distance1`, `Angle1`,
…), a `color` (`#rrggbb`, or `auto`: [Annotations' look](#annotations-look-text-height-auto-colour-and-placement)), a light bulb (`visible`), the `kind` of value
it shows and one or two picks `a` and `b`, given as the `measure` query's
selections as fields (*Analysis queries*: `{"body", "face" | "edge" |
"vertex", "occurrence"}` or `{"datum", "occurrence"}`). The picks refer to
geometry by topological names, so a measurement follows the model: it is
measured at the timeline marker whenever it is asked for, as the `measure`
query measures its picks (in the design's coordinates, *Measure in the
design*, *Measure with axes*).

| Command | Fields | Result |
|---|---|---|
| `add_measurement` | `a`, `b` (optional), `kind` (optional), `name` (the next free `<Kind><n>` when left out), `color` (`auto` when left out) | `name`, `kind`; undo step `Add Distance1` |
| `rename_measurement` | `name`, `new_name` | undo step `Rename Distance1` |
| `set_measurement_color` | `name`, `color` (`#rrggbb` or `auto`, any case; stored in lower case) | undo step `Colour of Distance1` unless nothing changes |
| `set_measurement_visible` | `name`, `visible` | undo step `Show Distance1` / `Hide Distance1` unless nothing changes |
| `set_measurement_kind` | `name`, `kind` | undo step `Kind of Distance1` unless nothing changes |
| `delete_measurement` | `name` | undo step `Delete Distance1` |

The kinds (`kind`) and the picks they take:

| `kind` | Picks | Value | Default name |
|---|---|---|---|
| `distance` | two | the closest distance (`between.distance`), mm | `Distance<n>` |
| `angle` | two, each with a normal, a direction or an axis | `between.angle`, radians | `Angle<n>` |
| `offset` | two parallel planes (planar faces, datum planes) | `between.offset`, mm | `Offset<n>` |
| `axis_distance` | two, one with an axis at least | `between.axis_distance`, mm | `AxisDistance<n>` |
| `center_distance` | two circles or arcs | `between.center_distance`, mm | `CenterDistance<n>` |
| `radius` | one with a circle (a round edge or face) | the circle's radius, mm | `Radius<n>` |
| `diameter` | one with a circle | twice the radius, mm | `Diameter<n>` |

- **Kept.** `add_measurement` measures the picks first and refuses those
  that are not there (`the measurement's picks: …`) and a kind they do not
  have (`the picks have no offset; they have distance, angle`). Without a
  `kind` it takes the first the picks have of: a circle's `diameter` (an
  arc's `radius`); of two picks `offset`, then `axis_distance`, then
  `center_distance`, then `distance` (each when longer than 1e-6 mm), then
  `angle` (two picks that touch), else `distance`. One pick without a
  circle has nothing to keep. Names are the measurements' own (an
  analysis or a body may have the same). `set_measurement_kind` refuses a
  kind the picks do not have now.
- **Nothing recomputed.** The commands are undo steps that change no
  geometry and recompute nothing. The measurements are saved in the
  design file (`"measurements": [{"name", "kind", "color", "visible"
  (only when false), "a", "b"}]`, left out when there are none; as
  `"annotations"` once one has a field of the annotations, *Annotations*
  below; their values are not stored), the comparison of versions lists
  them by name, and Move to
  another parent rewrites their picks' occurrence paths.

The `measurements` query (the same as `annotations`) lists them in the
order added: the file form (`name`, `kind`, `color`, `visible`, `a`, `b`,
and the annotations' fields) and, measured at the marker:

- `values`: every value the picks have now, by kind (`{"distance": 40,
  "angle": 0, "offset": 40}`);
- `value`: the one of its own `kind`;
- where its dimension is drawn, in the design's coordinates: `points`
  (`[p, q]`: a length's two ends — the closest points, for `offset` the
  closest point on `a` and its foot on `b`'s plane along the normal, for
  `axis_distance` the `axis_points`, for `center_distance` the two
  centres; a `radius` from the centre to a point of the circle, a
  `diameter` across it) with, for a circle, `center`, `axis` (its unit
  normal) and `radius`; for an `angle` `arc`: `{"center", "from", "to"}`,
  the corner and the unit rays that bound the sector measured (the angle
  between them is the value): where two lines come closest, where two
  planes meet nearest the closest points (the rays in the planes, square
  to where they meet), where a line meets a plane (the line and its shadow
  in the plane); parallel picks have the middle of the closest points and
  no sector;
- or `error` instead of `value` and the geometry: `a pick is not there:
  <why>` (a body or a face that is gone, rolled back or no longer named so)
  or `the picks have no <kind> now`. Such a measurement is broken: it stays
  in the design and is measured again when its picks come back (an undo,
  the marker rolled forward). A broken one is a warning about it (`level`
  `warning` and its `notices`, mitcad#1040), unless its picks (its plane's
  pick, a frame's dimension's picks) name a feature after the timeline
  marker (mitcad#1756: a sketch edited rolls the timeline back to it): then
  it is `"rolled_back": true`, with its `error` and without `level` or
  `notices`, rolled back as those features are
  (`Document::annotation_rolled_back`, `MeasurePick::features`: a body's
  maker, the features of a face's, an edge's or a vertex's name, a datum
  feature). With the marker at the end a pick that is gone is broken.

When the values are worked out (mitcad#716):

- **Hidden ones only when asked.** A hidden one (`"visible": false`) is
  not drawn, so it is not measured: it is listed in its file form with
  `"measured": false` and without `values`, `value`, the geometry,
  `label` (a leader's `label` stays) and `deviations`; `error` only when a
  pick's body or datum is not there at the marker (known without
  measuring). `{"query": "annotations", "measure_hidden": true}` (or
  `measurements`) measures them too, answering every one as shown ones
  are answered; the application asks so for its Annotations window and
  the editor of one.
- **Measured again only when changed.** The model keeps what each pair of
  picks gave, keyed by the picks as named, each picked body's shape
  version (the recompute's, which changes whenever the shape does: the
  `bodies` query's `version`), its component and placement, and each
  picked datum as placed. A command that changes none of these — a
  rename, a colour, a light bulb, a change to other bodies, an annotation
  hidden or shown — answers from what was kept; an undo back to a shape
  measured before as well. Failures are measured again each time. The
  last 256 kept are held, in memory only, or twice as many as there are
  annotations when that is more, so that every annotation's picks and
  plane's pick stay kept (mitcad#758).
- Two planar faces in parallel planes are measured from a few points of
  each (a point inside it, its vertices) whose foot on the other's plane
  lies in the other face: the gap of the planes, with that point and its
  foot as the closest points, instead of the general distance of every
  edge and vertex of the two faces (seconds for two walls with rows of
  holes); when no such point is found, the general distance. The
  `measure` query's two faces take the same way.

The application (`app/COMMANDS.md`, *Measurement objects*, *Annotations*)
keeps a measurement from the Measure panel, lists them in its Annotations
window, draws the shown ones in the view and in its snapshots.

Tests: `measurement_tests` (kept with a default kind, name and colour;
measured again after a parameter change and its undo; refused picks and
kinds; renamed, recoloured, hidden, changed and deleted as undo steps;
saved and read back, measured after reopening, listed by the comparison of
versions, broken entries of a file refused; a pick that is gone breaks the
measurement until the marker or an undo brings it back),
`api::measurements::tests` (the corners and rays of angles between planes,
lines, an axis and a plane, parallel picks), `document::annotations::tests`
(colours, kinds, the picks a kind needs), on the mock kernel's measure of
the picks' boxes (`MockKernel::measures_selections`); `tools/ui-measurement-objects-test.sh`
and `tools/ui-windows-measurement-objects-test.ps1`
(`app.ui-windows-measurement-objects`).


## Queries

Other queries: [analysis](#analysis-queries), [components](#component-commands-and-queries),
`dxf_info` ([DXF](#dxf-into-sketches)), `cache` ([Caches](commands-2.md#caches)),
`tangent_chains` ([Tangent chains](commands-2.md#tangent-chains)), `measurements` and
`annotations`
([Measurement objects](commands-2.md#measurement-objects), [Annotations](commands-2.md#annotations)).

## Annotations scoped to the shown bodies and the edited feature

GitHub mitcad/Mitcad#891: a note on another body covered the note on the
body in view. Each entry of the `annotations` (and `measurements`) query
now says what the model view scopes it by; nothing stored changes, and
drawings (`model_items`) bring the annotations in as before.

## Annotations

Dimensions and leader notes kept in the design (mitcad#702,
`core/model/src/document/annotations.rs`, `api/annotations.rs`,
`iso286.rs`), grown from the [measurement objects](#measurement-objects):
every measurement object is an annotation and the measurement commands are
short forms of these. ISO 129 style and millimetres. An annotation is a
dimension (`kind` one of the measurement kinds) or a leader note (`kind`
`note`); it has the measurement's `name`, `color`, `visible` and picks, and:

- **The file.** While every annotation has only the fields of the
  measurement objects of mitcad#649 (a dimension's `name`, `kind`,
  `color`, `visible`, `a`, `b`: plain measurements made through the API)
  they are written as `measurements`, which older versions read; once one
  has another field, all are written as `annotations`. Both are read. The
  application's Keep stores a `plane` and the places from the view, so a
  design with dimensions kept from the view needs this version.

The `annotations` query lists them as the `measurements` query does (the
file form; `values`, `value`, `points` … of a dimension, or `error`), and,
where the annotation is not broken:

- `label`: a dimension's value in words — `main` (the own text before, the
  prefix, the value in the document's length unit — written after the
  value unless millimetres — or degrees, a symmetric tolerance `±0.1` or a
  fit code), `upper` and `lower` stacked after it (deviations `+0.2`
  `-0.1`, a zero as `0`; limits; a fit's deviations with `brackets`; a
  tolerance with the decimals it needs, up to four, both of a stack with
  the same, not the value's),
  `after`, `tolerance` (the tolerance alone in words), `warning`, and
  `text`, all on one line (`Ø20 H7 (+0.021/0) THRU`, `10.1/9.9`); a
  note's `lines` and `text` (`Deburr / all edges`, also when broken);

- `deviations`: `{"upper", "lower"}` of its tolerance (mm or degrees);

- `drawing`, in the design's coordinates: `plane` (`origin`; `x` and `y`,
  the unit axes `text_offset` is along — a length's dimension line and
  across it, the tangent at an angle's arc's middle and its radius there,
  a circle's `across` of its axis and square to it, a note's text and up —
  and `normal`; a right-handed frame), `line_offset` and `text_offset` (the
  ones in use: dragging adds to them), `extension_lines` (from a measured point
  to the dimension line: the application leaves a gap at the point and
  runs past the line), `dimension_lines` (a length's line, run on under
  text moved past an end; a radius from the centre or a diameter across,
  run on to text outside the circle; a note's leader from its text to its
  point), `arcs` (`center`, `radius`, `from`, `to` unit rays, `normal`),
  `arrows` (`tip` and the unit `direction` it points along: outwards at a
  length's ends and on a rim, along an angle's arc, at a note's point),
  `center` (a circle's, for its centre mark), `text` (`at`: its middle
  on the line, or a note's start; `direction` and `up`, unit vectors in
  the plane) and `text_height` (mm, the design's, mitcad#894). A length's
  extension line starts at its measured point, or at its bodies' outline
  on the line's side where its pick is a plane. The application keeps the
  text readable within its plane (ISO 129-1), sets it `text_height` high
  in the plane (at least 9 pixels on screen) and sizes arrowheads by it.

### Annotations > Datums and feature control frames

Tests: `annotation_tests` (added with a group, format, tolerance and
places, the stored form and reading back, refused fields; datums and
feature control frames: letters, ISO 1101's rules, a frame under a
dimension, edited, saved and read back, the characteristics' list, a
frame following its renamed dimension and not drawn under a hidden one,
`on` refused for a leader, itself and nothing and `null` for a leader,
datum names and frames' datums following their letters, letters past Z,
points refused, a frame under a dimension from a point, frames of a
deleted dimension on leaders again, the next datum letter (not one a
frame refers to), a new letter refused when a frame would refer to it
twice, a saved state opened again, a frame under a dimension from a
body, a frame's zone in inches; older files' `measurements` opened unchanged
in value, written so while they need nothing more, both lists read; a
note on a component's face following its occurrence, a body without a
point refused; a view seen along a length; a length's drawing in its
plane, its text and line moved,
following a parameter, back to the defaults, a picked plane and a broken
one; a view's plane and places; notes pointing at a face's point,
following it, refused fields, broken; fit codes' deviations and the size
range; several edited,
undone, renamed, given other picks and deleted as one step; rolled back
with the features after the marker without a warning, broken with the
marker at the end, mitcad#1756),
`api::annotations::tests` (values, prefixes, decimals, own text and every
tolerance in words, with their own decimals, a radius' fit; the layouts
of a length, a circle, an angle and a
note), `iso286::tests` (ISO 286-2's classes at 20 mm, range bounds,
intermediate ranges, Δ, K8, JS rounding and half micrometres, a size a
hair over a bound, codes refused),
`document::annotations::tests` (checks of fields, older measurements read
and written the same).
