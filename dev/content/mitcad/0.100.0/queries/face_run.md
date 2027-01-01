{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "face_run",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/face_run.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/face_run.json)

Feature definitions \> press\_pull and face\_run \> The \`face\_run\` query

## Upstream example (not replay-verified)

```json
{
  "body": "F2.b0",
  "face": "F2:end_b",
  "query": "face_run"
}
```

## Native reference text

Feature definitions > press_pull and face_run > The `face_run` query

| Query | Fields | Result |
|---|---|---|
| `face_run` | `body`, `face` | `center` (its area centre) and `normal` (out of the material) of the face, `reach` (mm, how far its outline reaches from the centre at its farthest point: Scale's angle there is `atan(reach (end_scale - 1) / distance)`), `along`: `{"kind": "straight", "direction"}`, `{"kind": "turn", "origin", "axis", "radius"}` (the right hand turn about `axis` goes out of the material; `radius` the centre's distance from it) or `{"kind": "none", "refusal"}` (the error a person reads, with its places); `feature_end`: `{"uid", "name", "type", "input"}` where the face is the moving end of an `extrude` (Distance's end, both ends of Symmetric, Two Sides' start for `distance` and end for `distance2`, the end up to an object), a `revolve` (`angle`, `angle2` alike) or a `sweep` (`fraction`, `fraction2`), the input its panel moves it by (empty: none of its own); or the free end of a cut-to-length BUILD part (`derived_part`, input `length`, `name` the component's name; not the end it is placed from, none while its length is bound: [BUILD: a part's automatic name](build.md#a-parts-automatic-name)); else null |

### BUILD: profile assemblies > A part's automatic name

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
length, a formula, a row, a design without `named_after`, the `face_run` ends),
`core/model-tests/build-timber/src/edge_tests.rs` (an along-edge member's
offsets), and the UI test `tools/ui-scripts/derived-part-edit.mitcad-ui`
(Press Pull on a profile's free end, Linux, Windows and macOS).
