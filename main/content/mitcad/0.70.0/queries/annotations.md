{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "annotations",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/annotations.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/annotations.json)

Annotations

## Native reference text

## Annotations

Dimensions and leader notes kept in the design (mitcad#702,
`core/model/src/document/annotations.rs`, `api/annotations.rs`,
`iso286.rs`), grown from the [measurement objects](#measurement-objects):
every measurement object is an annotation and the measurement commands are
short forms of these. ISO 129 style and millimetres. An annotation is a
dimension (`kind` one of the measurement kinds) or a leader note (`kind`
`note`); it has the measurement's `name`, `color`, `visible` and picks, and:

| Field | Meaning |
|---|---|
| `group` | a group's name (`Manufacturing`), trimmed; left out for none. The application shows and hides a group at once and snapshots one. |
| `plane` | the plane it lies in: `{"normal": [x, y, z]}` (a direction in the first pick's own coordinates, so that it turns with the pick's occurrence; a length's plane is turned square to its ends), with `"x"` for a note or a diameter (the direction its text runs along, likewise), or `{"pick": <pick>}`, a planar face or a datum plane it lies parallel to and follows. Left out: chosen from the picks — a length's plane is square to the coordinate axis least along it (Z, then Y, then X), or, where a planar face at a pick holds the length and is not parallel to that, the face's nearest it (mitcad#894); a note's is its face's plane (else XY). A radius and an angle lie in the plane of their circle or rays and take no `plane`; a diameter does too unless it has one, which is its leader's (one added in a view takes the view's, mitcad#902: a leader from outside with its text level in that plane). |
| `line_offset` | a length's dimension line from its ends, mm, signed across the ends in the plane; left out, outside its bodies' extent in the plane (mitcad#894, [Annotations' look](#annotations-look-text-height-auto-colour-and-placement): 6 text heights past the bodies, stacked outside parallel lines; without a body, a quarter of the length, at least 1 mm); an angle's arc radius, more than 0 (half the distance from the corner to the nearer pick's point, else five text heights, mitcad#902). None for a radius, a diameter or a note. |
| `text_offset` | `[along, across]`, mm in the plane: a dimension's text from its default place (the dimension line's middle; a circle's one and a half radii out along `across` of its axis, at least three text heights past its rim; outside an angle's arc's middle, its near edge 1 mm clear of the arc); a note's (a datum's, a frame's, a hole callout's) text from its arrow's point (four and three text heights when left out, mitcad#902). |
| `format` | a dimension's `{"decimals"` (0 to 6; up to three without trailing zeros when left out), `"prefix"` (in place of the kind's: `Ø` for a diameter, `R` for a radius; `""` for none), `"before"`, `"after"` (own text, e.g. `4 x`, `THRU`), `"replace"` (a text in place of the value and its tolerance)`}`; left out when all are defaults. |
| `tolerance` | a dimension's `{"type": "symmetric", "value"}` (±), `{"type": "deviations", "upper", "lower"}` (signed, upper more than lower), `{"type": "limits", "upper", "lower"}` (the same deviations written as the largest and smallest size), or `{"type": "fit", "code", "deviations"}` (an ISO 286 code on a length, `H7` a hole's, `g6` a shaft's, of the size as written (its range by the value rounded as shown) — a radius' of its diameter's size, with half its deviations; `deviations: true` writes them in brackets); millimetres for lengths, degrees for angles. |
| `text` | a note's text, lines split at `\n`. |
| `at` | a note's, a datum's or a frame's point as picked, in the pick's own (its component's) coordinates: the arrow follows the pick's occurrence. |
| `letter` | a datum label's letter (*Datums and feature control frames* below). |
| `frame`, `on` | a feature control frame's tolerance, and the dimension (its name) it stands under instead of a leader (below). |

| Command | Fields | Result |
|---|---|---|
| `add_annotation` | `a`, `b`, `kind` (as `add_measurement` chooses it when left out; `note` when a `text` is given), `name`, `color`, `group`, `visible`, the fields above, `view`, and `preview` | `name`, `kind`; undo step `Add Distance1`; with `preview`, the annotation it would add (below), nothing stored |
| `edit_annotation` | `name`, or `names` of several; any of `new_name`, `kind`, `color`, `group`, `visible`, `a`, `b`, `plane`, `line_offset`, `text_offset`, `format` (only the format's fields given change), `tolerance`, `text`, `at`; `null` sets a field back to its default | `changed`; one undo step `Edit Distance1` / `Edit 3 annotations`, none when nothing changes |
| `delete_annotation` | `name`, or `names` of several | one undo step `Delete Distance1` / `Delete 3 annotations` |

- **A view's suggestion.** `add_annotation`'s `view` is `{"direction"`
  (the way the view looks, from the eye), `"up"`, `"pixel"` (mm a pixel
  near the picks; still taken, no longer used since mitcad#902)`}`: what
  it leaves out is placed as it was seen — a
  note's plane square to the view (its text along the view's right); a
  length's plane a plane of its part (mitcad#894): of the planar faces at
  its picks that hold it (a face picked and the faces it meets, the faces
  of an edge or a vertex) and the coordinate planes turned to hold it, the
  one most facing the view (seen along the length, closer than 1e-6, the
  one most square to the view's up), its normal towards the eye; both kept
  in the first pick's own coordinates; a length's dimension line outside
  its bodies' extent as when left out (the view's upper side when both
  sides are as clear; without a body 2.5 text heights off on the view's
  upper side), stacked outside the parallel lines there — and kept as
  `plane` and `line_offset`. The other places are left to the defaults,
  in text heights, which follow the design's text height (mitcad#902: none
  in the view's pixels frozen when an annotation is added).
- **A preview** (mitcad#1097). `add_annotation` with `"preview": true`
  checks and places the annotation as it would be added (the same
  checks, the same refusals, the same view's suggestion) and returns it
  as the `annotations` query will list it once added — its `name` (the
  next free one), `kind`, `label`, `drawing` laid out after the
  annotations there, its texts' height with it among them — with
  `"preview": true`, without storing anything: the document and the
  undo stack stay as they were (one that would be broken at once is
  refused with why). The Make tab's Annotate panels draw it,
  dimmed, before Add, so the preview and the annotation added come from
  the same code (`core/model-tests/analysis/src/annotation_tests.rs`,
  `a_preview_is_what_add_annotation_adds_and_changes_nothing`).
- **Checked.** A note points at one pick, which gives it a point (a body
  picked without `at` gives none), and needs a text; it has no format or
  tolerance, a dimension no `text`; a note stays a note and a dimension a
  dimension. A fit code is a length's (`a fit code is a length's
  tolerance`); codes not covered are refused with the reason. Several are
  edited without a new name or picks. Other picks or another kind draw
  the dimension afresh (its places back to the defaults; between an angle
  and a length its tolerance dropped too, here and in
  `set_measurement_kind`); picks whose kind is gone take their first (as
  `add_measurement`'s default). Another first pick drops a `plane` direction
  and a note's `at` (kept in the old pick's coordinates) unless given anew;
  a note edited so must still give a point, as when added.
- **ISO 286 fit codes** (`iso286.rs`): nominal sizes over 0 up to 500 mm
  (a range's bound taken up to 1e-6 mm over, the baseline tolerance),
  grades IT5 to IT11, the holes C, D, E, F, G, H, JS, K, M, N, P, R, S and
  the shafts c, d, e, f, g, h, js, k, m, n, p, r, s (ISO 286-1's
  fundamental deviations with the Δ of K, M, N up to IT8 and P, R, S up to
  IT7, M6's −9 µm of 250 to 315 mm; JS and js of grades 7 to 11 rounded
  down to even micrometres when the tolerance is odd, of the finer grades
  exactly half, to half a micrometre). A size over 500 mm keeps the code
  and says why in the label's `warning`.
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

### Datums and feature control frames

Phase 2 of mitcad#702: two more kinds of annotation on one pick, drawn
on a leader in their plane as a note is (the same `plane`, `text_offset`,
`at` and view suggestions; no value, format or tolerance of a
dimension's).

- **`datum`**, a datum label (ISO 5459) on a planar face, an edge, a
  round face (its axis) or a datum plane or axis: its `letter`, one or two
  capitals but I, O and Q, each letter once in the design; left out, the
  first free one (A, B, C, … Z, then AA, AB, …). Its default name is `Datum<letter>`
  (`DatumA`). Its leader ends on the feature in a filled triangle: the
  drawing's `terminator` is `datum`. The label is `{"text": "A", "datum":
  "A"}`.
- **`frame`**, a feature control frame (ISO 1101), default name
  `Frame<n>`: `frame` is `{"characteristic", "value", "diameter",
  "modifier", "datums"}` — the characteristic (`straightness`,
  `flatness`, `circularity`, `cylindricity`, `line_profile`,
  `surface_profile`, `parallelism`, `perpendicularity`, `angularity`,
  `position`, `concentricity`, `symmetry`, `circular_runout`,
  `total_runout`), the zone's width in mm (more than 0), `diameter: true`
  for a cylindrical zone (Ø; straightness, the orientations, position and
  concentricity only), a material condition `"M"` or `"L"` (Ⓜ, Ⓛ;
  straightness, the orientations, position, concentricity and symmetry
  only) and up to three datum letters in order of precedence, each once:
  none for a form tolerance (straightness, flatness, circularity,
  cylindricity), at least one for an orientation, concentricity,
  symmetry and runout, either way for the profiles and position. Its
  leader ends in an arrow on its pick; with `on` (a dimension's name) it
  has no leader and stands under that dimension's text: its drawing is
  that text's place and frame with `"attached": "<name>"` (the
  application sets the frame just under the dimension line), it is not
  drawn (no `drawing`) while that dimension is hidden, it follows the
  dimension's new name when the dimension is renamed (the same undo step),
  it becomes a leader to its own pick again (no `on`) when the dimension
  is deleted (the same step), as it does when a file or the document
  names no dimension of that name in `on`. Under a dimension its drawing
  and errors are that dimension's alone; its own pick (the dimension's
  first when it was put there) is only an anchor and is not checked, so
  it may be a vertex, a datum point or a whole body. A datum label or a
  frame on its leader whose pick is a point (one left so by a deleted
  dimension) is broken with the reason. `on` naming a note, a
  datum, a frame (itself too) or nothing is refused (`DatumA is no
  dimension`, `there is no dimension Width to stand under`). The label is
  `{"text": "⟂ | Ø0.05 Ⓜ | A | B", "frame": ["⟂", "Ø0.05 Ⓜ", "A", "B"],
  "tolerance": "Ø0.05 Ⓜ"}` — the cells of the
  frame: the ISO 1101 symbol (⏤ ⏥ ○ ⌭ ⌒ ⌓ ∥ ⟂ ∠ ⌖ ◎ ⌯ ↗ ⌰), the tolerance
  in the document's unit (none written), each datum — with a `warning`
  (`no datum label C`) for a letter no datum label has.

`add_annotation` makes a datum of a `letter` (or `kind: "datum"`), a
frame of a `frame`; `edit_annotation` changes `letter`, `frame` (whole)
and `on` (`null` for a leader again). A datum still named by its letter
(`DatumA`) is renamed with a new letter (`DatumD`); frames referring to a
datum whose letter changes refer to the new letter (the same step; refused
when a frame would then refer to a letter twice: `Frame1: datum C is
referred to twice`); the letters a frame refers to and its `on` are
stored trimmed. A datum or a frame on a leader stands on a face, an
edge, an axis or a plane: a vertex or a datum point is refused (`a
datum label stands on a face, an edge, an axis or a plane, not on a
point`). Common datums (`A-B`, one datum from two features) are not
supported yet: a frame's datum is one label's letter. A datum, a frame
and a note keep their kind (`a frame stays a frame, a dimension a
dimension`); a letter in use is refused (`datum A exists`). Files keep
them as `annotations`; a file with one letter on two labels is refused
on load as an edit would refuse it (`annotations[1]: datum A is
lettered on DatumA and on DatumB`, mitcad#713). A frame under a
dimension whose pick is a vertex, a datum point or a whole body goes
onto a leader with another pick in the same edit (`"on": null, "a": …,
"at": …`): the check takes the new pick.

`{"query": "next_datum_letter"}` gives the letter a new datum label
takes when none is given (`{"letter": "C"}`), for an application to
offer: neither a label's nor one a frame refers to; `every datum letter
is in use` when none is left (and so for `add_annotation` without a
letter).

`{"query": "geometric_characteristics"}` lists the characteristics in
that order, each with its rules, for an editor of frames:
`{"key": "position", "symbol": "⌖", "datums": "optional", "diameter":
true, "modifier": true}` (`datums`: `none`, `optional` or `required`;
`diameter`: whether it may have a cylindrical zone; `modifier`: whether
it takes Ⓜ or Ⓛ).

Errors besides the measurement's: `the plane: its pick is not there: …`,
`the plane: its pick is not a planar face or a datum plane`, `the note's
pick has no point to point at: …` (a body picked without a point).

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


## Queries

Other queries: [analysis](#analysis-queries), [components](#component-commands-and-queries),
`dxf_info` ([DXF](#dxf-into-sketches)), `cache` ([Caches](#caches)),
`tangent_chains` ([Tangent chains](#tangent-chains)), `measurements` and
`annotations`
([Measurement objects](#measurement-objects), [Annotations](#annotations)).

## Measurement objects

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

## Drawings in the design

| Command | Fields | Result |
|---|---|---|
| `add_drawing` | `component` (uid or name; the root when left out), `name` (the next free `Drawing<n>`), the first sheet's `size`, `orientation`, `projection`, `title_block`, `units`, `annotations` (below), `layout` (instead of an empty sheet: `export_drawing`'s fields without `path` and `format`, laid out as the export lays them out; the root's only) | `drawing`, `name`, `component`, `sheets`, `warnings`; undo step `Add Drawing1` |
| `edit_drawing` | `drawing`, `name` | undo step `Rename Drawing1` |
| `delete_drawing` | `drawing` | undo step `Delete Drawing1` |
| `add_drawing_sheet` | `drawing`, `sheet` (where it goes; the end), `name` (`Sheet<n>`), and the sheet's fields; the others are the last sheet's (not its views and text notes, mitcad#742) | `sheet`; undo step `Add Sheet2 to Drawing1` |
| `edit_drawing_sheet` | `drawing`, `sheet` (0), and the fields to change | undo step `Edit Sheet1 of Drawing1` |
| `delete_drawing_sheet` | `drawing`, `sheet`; refused for the last one | undo step `Delete Sheet2 of Drawing1` |
| `add_drawing_view` | `drawing`, `sheet` (0), `type`, and the fields of its type (below) | `view`; undo step `Add view 3 to Drawing1` |
| `edit_drawing_view` | `drawing`, `view`, and what changes (below) | undo step `Move view 3 of Drawing1` (a move alone) or `Edit view 3 of Drawing1` |
| `delete_drawing_view` | `drawing`, `view` | `deleted`: the view and the views that come from it; undo step `Delete view 3 of Drawing1` |

**Sheets.** `size`: `A4` (default) … `A0`, `ANSI_A` … `ANSI_E`;
`orientation`: `landscape` (default) or `portrait`; `projection`:
`third_angle` (default) or `first_angle`; `title_block`: `title` (the
component's name, or the design's: the query's `title`, else the root's
name unless it is `Root`), `number` (the drawing number; without one the
block names the bodies drawn), `author` (`DRAWN BY`; without one `MADE
WITH Mitcad`), `date` (today's when drawn); `""` clears a field;
`units`: a length unit symbol (the design's when left out, `""`);
`annotations`: `{"dimensions", "hole_table", "sketch_dimensions"}`,
File › Export Drawing's automatic annotations (all off for a new drawing;
those of its options for one laid out). A drawing of several sheets
numbers them in the title block (`A3 1/2`).

The `drawing` query (`drawing`, `sheet` (0), `geometry` (true), `title`,
`cached` (false)) gives the drawing's `sheets`, each with `name`, `size`, `orientation`,
`projection`, `width`, `height`, `title_block`, `units`, `annotations` and
`views`: `id`, `type`, `parent`, `place`, `scale` and `scale_text`,
`own_scale`, `automatic_scale` (what it would be without its own: its
parent's, twice that for a detail, 1:1 for a base view), `style`,
`own_style`, `label`, `aligned` (`"x"`, `"y"` or null), `breaks`, and a
base view's `direction` and `subject`, a projected view's `side`, a
section's `letter`, `hatch` and `span`, a detail's `letter` and `circle`
(`center` and `radius` on the sheet). The sheet asked for is drawn: each
view's `box` on the sheet (null when it shows nothing), a base view's
`warnings` (the recorded bodies and occurrences that are gone, the rest
drawn, mitcad#1293), or `error` (why
it is not drawn: `the body F9.b0 is gone` when nothing of its subject is
left, `the occurrence O3 is gone`,
`its parent, view 2, is not drawn`, a kernel failure) with `broken` and
a 30 mm `box` about its place, so that it can be picked and deleted; the
sheet's `scale` (the first base view's) and `warnings`, and
with `geometry` its `groups` as the export writes them (`class`, `id`,
`items`: `{"line": [a, b], "pen"}`, `{"arc": {"center", "radius",
"start", "end"}, "pen"}`, `{"polyline": points, "closed", "pen"}`,
`{"fill": points}`, `{"shade": points, "grey"}`, `{"text", "at",
"height", "angle", "anchor"}`; pens `thick`, `extra_thick`, `thin`,
`hidden`, `hatch`, `chain`, `frame`, and for lines and arcs drawn by
hand `dashed_thick`, `dashed_extra_thick`, `chain_thick`,
`chain_extra_thick`, mitcad#1447) and `pens`, the writers' widths and
dashes of those pens in sheet millimetres (`{"thick": {"width": 0.35,
"dashes": []}, "extra_thick": {"width": 0.7, …}, …}`, mitcad#1112 and
mitcad#1402: the application draws the sheet with them). Groups: `view` (`id` `view-front`, … by its direction,
`view-section`, `view-detail`, else `view-V<id>`), `view-label`,
`section-line`, `detail-circle`, the automatic annotations' groups,
`frame`, `title-block`. Each view drawn names the `group` of its lines
(`view-front`, mitcad#1997: the application draws them scaled while a
new scale is worked out).

## Annotations on drawing views

| Command | Fields | Result |
|---|---|---|
| `add_drawing_annotation` | `drawing`, `view`, `type` (below), `picks` (picks or sheet points), `along`, `at` (a sheet point: a dimension's line and text there, a leader's text, a symbol), `format`, `tolerance`, `text`, `letter`, `frame`, `finish`, `series`, `terminator` (a datum label's, mitcad#1296); a text note: `"type": "text"`, `sheet` (0), `at`, `text`, `height` (3.5 mm) | `annotation` (its id), `annotations` (all of a series); undo step `Add dimension 3 to Drawing1`, `Add note 4 to Drawing1`, `Add 2 dimensions to Drawing1` |
| `edit_drawing_annotation` | `drawing`, `annotation`, and what changes: `move` (`[dx, dy]`, a drag on the sheet), `slide` (`[dx, dy]`, a drag of a datum label's triangle or a frame's arrow: its tip slides along its pick, below; mitcad#1295), `at`, `picks` (drawn afresh), `along`, `format` (the fields that change; `null` back to the default), `tolerance` (`null`: none), `text`, `letter`, `frame`, `finish`, `line_offset`, `text_offset` (`null`: the default); a text note's `text`, `at`, `move`, `height` | undo step `Move dimension 3 of Drawing1` (a move alone) or `Edit dimension 3 of Drawing1` |
| `delete_drawing_annotation` | `drawing`, `annotation` or `annotations` | `deleted`; undo step `Delete annotation 3 of Drawing1` |

The `drawing` query's sheet asked for has `annotations`: each view
annotation in its file form with `view`, `broken`, `label` (its words on
one line: `40 ±0.1`, `Ø10 H7`, a note's lines joined by ` / `, a datum's
letter, a frame's cells joined by ` | `), `value` (a dimension's, mm or
radians), `measured` (a dimension's value as the sheet writes it without
its own texts: its prefix, value and tolerance, `40 ±0.1`, what a
`format.replace` stands in place of; mitcad#1292), `warning` (a fit code out of range, a datum referred to that no
label has), `box` (on the sheet), or `error`; then the text notes
(`"type": "text"`, `text`, `at`, `box`). Views list `center_marks`,
`retrieved_dimensions` and their annotations' ids. Groups: `dimension`
(`id` `A3`), `center-mark`, `note`, `datum`, `feature-control-frame`,
`surface-finish`, `retrieved-dimension`. The export draws them and counts
the dimensions in its `dimensions`.

Files: a view's `annotations` (`id`, `type`, `picks`, `along`,
`line_offset`, `text_offset`, `at`, `format`, `tolerance`, `text`,
`letter`, `frame`, `finish`), `center_marks`, `retrieved_dimensions`; a
sheet's `notes` (`id`, `text`, `at`, `height`); left out when empty or
off. Ids are unique among a drawing's annotations and notes; a drawing's
datum letters too. A component's copy maps its drawings' picks (bodies,
occurrences, the features in edge and face names).

## Tables on drawing views

The `drawing` query's entry of a table has `columns` (shown), `available`
(`column` and `header`: its type's own and a parts list's property
columns shown), `sort`, `rows` (how many), a parts list's
`empty_columns` (its shown `part_number` and `description` columns
that have an empty cell, for the panel's hint, mitcad#2138) and `label`: a hole table's
rows' cells (`A1 20 15 Ø6.6 THRU -; A2 60 5 Ø6.6 THRU -`, `no holes`),
a parts list's numbers, names and quantities (`1 Pin x1; 2 Plate x2`,
`no components`), a balloon's number. Groups: `hole-table` (its title,
cells, tags at their holes and its origin's cross), `parts-list`,
`balloon`, each `A<id>`; the export writes them (PDF, SVG, DXF). File ›
Export Drawing keeps its own sheet-wide hole table (`annotations`'
`hole_table`: every orthographic view's holes, tagged per view), which
is not one of these.

## Drawing defaults, sketches, patterns and turned views

**Lines, arcs and texts outside the model.** `add_drawing_annotation`
takes `"type": "line"` (`points`: its two ends), `"arc"` (`points`: its
centre, its start and its end, counter-clockwise from the start; an end
the way the start lies makes a whole circle) and `"text"` with a `view`
(`at`, `text`, `height`), each with `pen` (`thin` (default), `thick`,
`extra_thick` (0.7 mm, ISO 128's extra wide line, mitcad#1402), `hidden`,
`chain`; not a text's) and, instead of a view, a `sheet` (0):
points are sheet millimetres. On the sheet they are kept in sheet
millimetres (a text on the sheet is a text note); in a view in its
coordinates (model millimetres in the view's plane), so that they move,
scale and turn with the view; they pick nothing of the model and follow
nothing else. Their ids are the drawing's annotation ids:
`edit_drawing_annotation` takes `points` (as when added), `pen`, `text`,
`height`, `at` (a text's place) and `move` (a drag on the sheet), undo
steps `Add line 4 to Drawing1`, `Move arc 5 of Drawing1`, `Edit text 6
of Drawing1`; `delete_drawing_annotation` deletes them, and a view's
deletion takes its own along. The `drawing` query lists them among the
sheet's `annotations` in their file form (`type`, `id`, `from` and `to`;
`center`, `radius`, `start`, `end` in radians; `text`, `at`, `height`;
`pen`) with `view` (null on the sheet), `label` (a text's lines joined by
` / `, else `line` or `arc`) and `box`; a view lists their ids under
`sketch`. Group: `sketch` (`A<id>`). Files: a sheet's and a view's
`sketch`, left out when empty. Refused: other annotations' fields on
them, a line of no length, an arc of no size or turning backwards, a
text without its text or place, a pen for a text, `points` or `pen` for
other annotations, a text in a sheet's `sketch` in a file.

## Notices

- **Annotations.** A broken annotation is a warning: its entry in the
  `annotations` and `drawing` queries has `level` `warning` and a
  `notices` entry about it, its `error` the reason as before; one laid out
  with a caveat (`warning`) likewise.

## The model's items in drawing views

| Command | Fields | Result |
|---|---|---|
| `drawing_model_items` | `drawing`, `sheet` (0), `views` (ids; all the sheet's when left out or empty), `sketch_dimensions`, `model_annotations` (each `true` when left out: switched on; `false` leaves it as it is) | `views` (those acted on), `switched` (those that changed); one undo step `Model Items on Sheet1 of Drawing1`, none when nothing changes; refused for a cut sheet, a view the sheet has not, and both `false` |
| `keep_drawing_model_items` | `drawing`, `view`, `names` (the model annotations the view draws; all of them when left out) | `annotations` (the new ids), `kept`; one undo step `Keep Offset1 in Drawing1`, `Keep 3 model annotations in Drawing1` |

## The eyes of a component's folders

| Command | Fields | Result |
|---|---|---|
| `set_folder_visible` | `component` (an id such as `C1` or a component's name; left out: the root, `C0`), `folder` (`bodies`, `sketches`, `construction`, or the root's `annotations`, mitcad#2041), `visible` | undo step `Hide Sketches` / `Show Bodies` / `Hide Construction` / `Hide Annotations` unless nothing changes; nothing recomputed; a component that is not there is refused, and `annotations` of another component than the root (`only the root has an Annotations folder`) |

- `annotations` (mitcad#2041): the root's Annotations folder in the
  Browser, which holds all the design's annotations (the `annotations`
  query's). Hidden, the application draws none of them in the view and
  none can be picked there; each one's own light bulb
  (`set_measurement_visible`, `edit_annotation`'s `visible`) stays as it
  is and can still be changed, and the `annotations` query lists them
  with their own `visible` as before. A drawing brings in the annotations
  by their own light bulbs (`drawing_model_items`), as a hidden Bodies
  folder leaves a drawing's bodies as they are. Kept in the file as
  `"display": {"folders": {"C0": {"annotations": true}}}`.

- The `document` query's `display` has `"folders": {"C0": {"bodies":
  bool, "sketches": bool, "construction": bool, "annotations": bool}}`
  (true: shown; `annotations` only in the root's) for each component with
  a hidden folder (left out while every folder is shown).
