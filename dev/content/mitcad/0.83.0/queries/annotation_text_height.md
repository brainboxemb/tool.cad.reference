{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "annotation_text_height",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/annotation_text_height.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/annotation_text_height.json)

Annotations' look: text height, Auto colour and placement

## Native reference text

## Annotations' look: text height, Auto colour and placement

mitcad#894 (`core/model/src/document/annotations.rs`,
`core/model-api/src/annotations.rs`, `api/analysis.rs`): the
[annotations](#annotations) of the model drawn as a technical drawing's
dimensions (ISO 129-1, ISO 3098, ISO 1101).

**Text height.** The annotations' texts are one height in model units
(mm), in their planes, so that they grow and shrink with the model like
their lines: the design's setting, or, left unset, the automatic one —
of the ISO 3098 series 2.5, 3.5, 5, 7 and 10 mm the largest at most a
fiftieth of the size of what is annotated (the diagonal of the box of the
bodies the shown annotations' picks are on), at least 2.5 mm; 3.5 mm when
no body is known (datums only). Each annotation's `drawing` has it as
`text_height`. The application keeps a text at least about 9 pixels high
on screen when zoomed out.

| Command | Fields | Result |
|---|---|---|
| `set_annotation_text_height` | `text_height`: mm, 0.1 to 1000, or `null` for the automatic one | undo step `Annotation Text Height` (nothing to recompute), none when nothing changes; out of range refused (`an annotation text height is 0.1 to 1000 mm, got 0`) |

`{"query": "annotation_text_height"}` gives `{"text_height"` (the one
set, `null` for the automatic one)`, "in_use"` (mm), `"automatic"` (the
one the size gives), `"series": [2.5, 3.5, 5.0, 7.0, 10.0]}`. The design
file keeps a height set as `annotation_text_height`.

**Auto colour.** A new annotation's `color` is `auto` when none is given
(`add_annotation`, `add_measurement`): no colour of its own, the neutral
annotation colour the application draws it in, which follows the view's
background tone (near-black on a light background, light grey on a dark
one). `color` takes `auto` in any case as it takes `#rrggbb`. The six
colours new annotations took in turn before (`#d9480f`, `#1971c2`,
`#2f9e44`, `#c2255c`, `#7048e8`, `#e67700`) were the program's, not the
user's: an annotation stored in a design file with one of them is read as
`auto` (and saved so). A colour given in a command, or any other stored
one, stays the annotation's own.

**Placement of a length.** Left out (`line_offset` not set: added
without a view, or set back to the default with `null`, the editor's
Automatic), a length's dimension line lies outside its bodies' extent in
its plane: of the corners of the boxes of the bodies its picks are on,
projected across the ends in the plane, on the side they reach less far
past the ends (`y`'s when as far; when added in a view, the side towards
the view's eye, mitcad#902), 6 text heights past the farthest corner
there (1.5 before mitcad#902); a parallel line laid out before it (by the
order of the annotations, a shown length in a parallel plane, along the
same direction, overlapping it along the length) that it would come
within 2.5 text heights of moves it 2.5 text heights past that line, on
its side. A line set (by a view
when added, or dragged) keeps its place. The places are worked out from
what `measure_picks` keeps for the picks (`MeasuredPicks::extent`,
`MeasuredPicks::faces`: the bodies' boxes placed by their occurrences, the
planar faces at the picks), measured again only when the picks' bodies
change (mitcad#716).

Tests: `api::annotations::tests` (a length outside a box's extent and a
second one stacked outside it, one elsewhere along it not, one set by hand
kept; an offset of planes leaving the box at its outline; a view's plane
of the part), `document::annotations::tests` (old default colours read
as Auto, the ISO 3098 series by size, heights refused),
`core/model-tests/analysis/src/annotation_tests.rs`
(`lengths_are_placed_outside_the_body_and_stack_outside_each_other`,
`old_default_colours_are_read_as_auto`,
`the_text_height_is_automatic_or_set_for_the_design`).
