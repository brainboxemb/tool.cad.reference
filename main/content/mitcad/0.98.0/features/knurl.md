{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "knurl",
  "type": "reference",
  "url": "/mitcad/0.98.0/features/knurl.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.98.0/features/knurl.json)

Feature definitions \> knurl

## Native reference text

### knurl

```json
{"type": "knurl", "faces": [{"body": "F1.b0", "face": "F1:side0"}],
 "form": "crossed_raised", "pitch": "1 mm", "length": "10 mm", "offset": "5 mm",
 "location": "low_end"}
```

A knurled band of DIN 82 / ISO 13444 on cylindrical faces, modelled into
the geometry (Solid › Modify › Knurl, app/COMMANDS.md "Knurl").

- `faces`: cylindrical faces on the outside of their bodies (`{body,
  face}`), one or more, of one body or several, each once. Refused: none
  (`no faces selected`), a face listed twice (`a face is listed more than
  once`), a face that is not cylindrical (`the face is not cylindrical: a
  knurl goes on the round side of a shaft`) and a hole's wall (`the face
  is a hole's wall: a knurl goes on the outside of a shaft`).
- `form`: `straight` (RAA, grooves along the axis), `diagonal_left` (RBL)
  and `diagonal_right` (RBR, grooves winding as a left-hand or right-hand
  thread's, at 30 degrees to the axis), `crossed_raised` (RGE: both
  diagonal sets, raised points) and `crossed_sunken` (RGV: sunken points).
- `pitch`: across the grooves on the face, a length above 0 (the
  standard's series 0.5, 0.6, 0.8, 1.0, 1.2, 1.6 mm, or any other). The
  grooves round a face of diameter D number round(π D cos β / pitch) (β
  the grooves' angle to the axis), at least 6 and at most 2000
  (`knurl_size`; `the pitch is too coarse for the face: fewer than 6 teeth
  fit round it`, `the pitch is too fine for the face: more than 2000 teeth
  would go round it`); the pitch they give is π D cos β / N. A remark of
  the feature says so per face: `54 teeth close round the face, 1.0077 mm
  apart across the grooves`.
- The profile: developed onto the face, each groove is a 90-degree V with
  a sharp root, 0.45 × that pitch deep; each tooth keeps a flat on the
  face's own cylinder a tenth of the pitch wide. Crossed forms keep where
  both sets leave material (RGE) or where either does (RGV).
- `length`, `offset`, `location` (`high_end`, the default, left out of the
  file, or `low_end`): a band of each face as a thread's part, `length`
  (above 0) from `offset` (not negative) measured from the end the axis
  of the face's cylinder points to, or the other; without `length` the
  whole face, and then no `offset` (`a knurl over the whole face has no
  offset`). A band past the face's end is refused (`the knurl runs past
  the end of the face`).

The kernel (`Kernel::knurl`, `geometry::knurl` in
`geometry/src/knurl.cpp`) builds each face's band at once over the
developed face: the faces of one column of teeth (straight lines in the
face's parameters; the teeth's flats exact pieces of the face's
cylinder, the flanks within 1e-7 mm of their screw surfaces), the other
columns the same surfaces and curves turned round the axis, every edge
made once and shared by its two faces (no sewing). The ring of material
under the band (from 1.5 × the depth below the face) is cut out of the
body.

- Where each end of the band meets one flat face across the axis (the
  body ends with the band, or a shoulder wider than the knurl), the
  knurled body is built at once: that face takes the knurled surface's rim
  in place of the ring's circle, nothing is glued.
- A band that ends inside the face (Full Length off, or a face that runs
  on into a chamfer or a cone from its edge) is built at once too: the
  teeth's tops end on the edge of the face going on, which is split at
  their ends, so the tops and that face share the arcs between; each
  groove ends in a flat wall (named `knurl_end_low` or `knurl_end_high`)
  between the groove's flanks and the arc between two tops.
- Only where an end meets the body otherwise (no single flat face across
  the axis there) is the knurled band, closed by planar ends and a core
  cylinder, glued in the ring's place.
- A crossed knurl's cells are placed along the axis so that no corner
  lies near a band's end (no slivers).
- Material under the face that is not whole all round the band (a flat, a
  cross hole, a wall thinner than the knurl is deep) is refused: the volume
  the ring's cut took must be the whole ring's, within 1e-5. It is measured
  on the faces the cut changed (`changed_volume`), so nothing elsewhere on
  the body, a modelled thread on a stud say, takes part.

The bodies keep their ids; the knurl's faces are
`<feature>:knurl(<face>)#k`, the grooves' end walls
`<feature>:knurl_end_low(<face>)` and `<feature>:knurl_end_high(<face>)`.
The feature's tool (the preview) is the knurled bands.

Code: `core/model/src/features/knurl.rs`, `Kernel::knurl`
(`core/model-base/src/kernel.rs`), `core/ffi-kernel/src/kernel/knurl.rs`,
`core/cpp/bridge/knurl.cpp`, `geometry/src/knurl.cpp`.
Tests: `geometry.knurl`, `cli.knurls`, `cli.knurl_after_thread_reported`, `knurl_tests`
(`core/model-tests/parts`), `app.ui-windows-knurl`, `app.ui-macos-knurl`
and the Linux UI script `knurl.mitcad-ui`.
