{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "scale_pattern",
  "type": "reference",
  "url": "/mitcad/0.83.0/features/scale_pattern.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.83.0/features/scale_pattern.json)

Scale Pattern

## Native reference text

## Scale Pattern

```json
{"type": "scale_pattern", "objects": {"type": "features", "features": ["F4"]},
 "quantity": 3, "scale": 1.5, "compute": "identical"}
{"type": "scale_pattern", "objects": {"type": "bodies", "bodies": ["F2.b0"]},
 "quantity": 2, "scale": 0.5, "combine": false}
```

Copies scaled where they are (mitcad#539; FreeCAD's Scaled transformation
alone or first in a MultiTransform): element e of `quantity` is the
objects scaled by 1 + (scale − 1) · e / (quantity − 1) about the centre
of mass of the first object (a feature's tool, the first body); element 0
is the original. Otherwise a [pattern](commands.md#patterns) whose elements do not
move: `objects` (bodies, features; not faces, fillets, chamfers or sheet
features), `compute`, `original_bodies`, `combine` (bodies) and
`suppressed_elements` as there; copies of bodies are new bodies
`<pattern>.b<k>`, faces `<pattern>:inst<e>(<face>)`. A pattern or mirror
of it (patterns of patterns) places its scaled copies, so that a scale
pattern and then a rectangular pattern of it give every scaled copy at
every place. A factor must be positive. `scale_center`, `scales` (one
run per element by default) and `skipped_copies` as for patterns
(mitcad#542).

The [patterns](commands.md#patterns)' and the [mirror](commands.md#mirror)'s `scale` scales the
copies they make instead of adding scaled ones: each copy (of an inner
pattern's copies too) about its own centre by its element's (or its
run's, `scale_groups`, over `scale_copies`) factor; `scales` multiply.

Code: `core/model/src/features/scale_pattern.rs`, the scaling in
`pattern.rs` (`Scaling`). Tests (mock kernel, `f4_tests.rs`):
`scale_patterns_scale_copies_where_they_are`,
`scale_groups_scale_runs_of_elements_alike`,
`scaled_patterns_of_patterns_scale_each_copy_about_its_own_centre`,
`a_mirror_scales_its_image_about_the_image_s_centre`,
`patterns_of_bodies_join_their_copies_with_combine`,
`scale_runs_over_the_copies_of_patterns_of_patterns`,
`several_scales_multiply_and_a_scale_centre_is_carried`,
`skipped_copies_are_not_made_but_patterns_of_the_pattern_place_them`; OCCT:
`tools/cli/tests/f4_pattern_scaled.json` (`cli.f4_pattern_scaled`).
