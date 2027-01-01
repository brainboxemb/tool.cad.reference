{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.replace_reference",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.replace_reference.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.replace_reference.json)

3D sketch commands \> Linked references of 3D sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.replace_reference.json)

## Native command JSON Schema

Points an attachment or a reference curve at another source of its kind. Its reference: model\_reference \{"command": "sketch3d.replace\_reference"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.replace_reference" ` | Yes |  |  |
| ` item ` | ` string ` | Yes | An attachment (k\<n\>) or a reference curve (c\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` source ` | ` string \| object ` | Yes | The new source: "origin", or an object that names its kind by its keys (\{"body", "vertex"\}, \{"body", "edge", "at"\}, \{"body", "face"\}, \{"sketch", "point"\}, \{"sketch", "curve", "at"\}, \{"feature"\}), with "occurrence" (and "context") for another component's geometry |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.replace_reference",
    "item": "k3",
    "sketch": "F2",
    "source": "origin"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Points an attachment or a reference curve at another source of its kind. Its reference: model_reference {\"command\": \"sketch3d.replace_reference\"}.",
  "examples": [
    {
      "cmd": "sketch3d.replace_reference",
      "item": "k3",
      "sketch": "F2",
      "source": "origin"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.replace_reference"
    },
    "item": {
      "description": "An attachment (k<n>) or a reference curve (c<n>)",
      "type": "string"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "source": {
      "description": "The new source: \"origin\", or an object that names its kind by its keys ({\"body\", \"vertex\"}, {\"body\", \"edge\", \"at\"}, {\"body\", \"face\"}, {\"sketch\", \"point\"}, {\"sketch\", \"curve\", \"at\"}, {\"feature\"}), with \"occurrence\" (and \"context\") for another component's geometry",
      "type": [
        "string",
        "object"
      ]
    }
  },
  "required": [
    "cmd",
    "sketch",
    "item",
    "source"
  ],
  "title": "sketch3d.replace_reference",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

3D sketch commands > Linked references of 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.replace_reference` | `item` (an attachment `k3`, a reference curve `c7` or an On Face relation `k4`), `source` | the record follows another source of the same kind (a point for an attachment, a curve the sketch has no record of yet for a reference curve, a face for an On Face relation); what uses it stays; refused with nothing changed when the new source is not eligible or the sketch does not solve with it; `Replace Reference` |

## Geometry a later feature moves

While a sketch edit holds the placements (`set_marker` with
`hold_placements`, [Where a sketch edit shows the
components](sketch-geometry.md#where-a-sketch-edit-shows-the-components)),
a feature after the sketch, a joint or a Move, may move another component
relative to the sketch's. A linked projection of its geometry would have it
where it is before that feature, away from where it is shown. So, for the
two components' geometry only when such a feature moves one against the
other (by more than the model's tolerance):

- `sketch3d.add_point`, `sketch3d.add_line`, `sketch3d.add_arc` and
  `sketch3d.attach` refuse such a source; with `unlink_if_moved` true the
  source is left out, the point stays where the command gives it, and
  `notes` say so (`sketch3d.attach` then changes nothing).
  `sketch3d.include` and `sketch3d.replace_reference` refuse it.

#### 3D sketch commands > Editing 3D sketches > Editing in the application

Editing in the application (app/COMMANDS.md "3D sketch editing") sends
these commands as an API client would: a relation or a dimension added
from the selection (`sketch3d.add_constraint`, `sketch3d.add_dimension`
without `value`: at what it measures; several alignments merged into one
step), `sketch3d.set_dimension` and `sketch3d.set_driven` from the list,
`sketch3d.remove` of a relation, a dimension or the selection
(`dependents` once the user takes them), `sketch3d.fix`,
`sketch3d.detach`, `sketch3d.attach` and `sketch3d.replace_reference` with
a source picked in the view, and `sketch3d.drag` with `preview` while a
point, a curve (its points by one offset) or a tangent handle is dragged,
without it on release. Tests: `core/model-tests/api/src/sketch3d_tests.rs`
(`tangent_handles_curves_and_dimensions_are_edited`),
`core/model/src/spatial_sketch_tests.rs` (`a_dragged_tangent_handle_stays`)
and CLI `sketch3d_edit` (W2, W3 and W17 through the commands).

## Replace Component

- **The other features' picks are re-pointed too**, in both modes: a
  feature outside the old component that picks its geometry through a
  replaced occurrence (a sketch's plane and projections, a derive's
  bodies, construction geometry, a combine's, split's or extrusion's tool
  and object bodies, a sweep's bodies, a move's points and axes, a seat's
  shaft, the axes, path and plane of a Circular Pattern, a Pattern on Path
  and a Mirror of components) keeps its links and occurrence paths, and
  its picks go to the replacement: faces, edges and vertices by name, else by place, as above
  (one face, edge or vertex of the replacement for each old one, shared
  with the joints); bodies, sketches, sketch curves, construction geometry
  and mount frames by the feature map. Which occurrence a pick is seen
  through is the link its feature reads it through, at the place each
  feature type declares (`links_of` in `replace_component/picks.rs`, a
  match that names every feature type): its own link or occurrence path
  (a projection's `link`, a combine tool's or a pattern point's
  `occurrence`, an edge frame's or a body transfer's for the whole
  feature), the one beside its field (`plane_link`, `from_occurrence`,
  `axis_occurrence`, `path_occurrence`, `plane_occurrence`; for the
  `support` of a 3D sketch converted from a planar one its
  `planar.plane_link`, so that plane goes where a planar sketch's goes;
  tests: `core/model-tests/links/src/replace_component_7076_tests.rs`), or
  the map of links by body or feature (`links`, `tool_links`,
  `object_links`, `body_links`, `datum_links`); a link that sees its
  geometry in a [saved Position](assemblies.md#positions-of-an-assembly)
  keeps its `position`; a pick with none is the
  feature's own component's, as its evaluation reads it, and stays; but one
  in the sketch of the feature's linked profiles (a surface sweep's
  `curves`, the axis of a revolution, a path) is read through the profiles'
  link, and goes where they go. So a
  feature that sees the component both through the occurrence replaced
  and through one that keeps it (This one; a sketch projecting a face of
  each) has the picks through the replaced occurrence re-pointed and the
  others kept, each told by its own link; nothing is refused for it. A
  pick through an occurrence that keeps the old component stays. Each
  pick re-pointed or marked is a row of `references` (`slot` the
  feature's field: `projections 1`, `plane`, `bodies 2`). Unmatched, it
  is marked, and the feature stays and fails on the timeline (a
  projection is lost) until it is given other geometry:
  - a face, edge or vertex becomes one on the replacement that no face
    is (`F12:replaced(F7:import(3))`); a Flex item whose end was at such a
    face (`port`) stays where it was and warns that the end is gone. So does
    one whose end was at a face the replacement matches with a face that is
    no end of a pipe or of a Flex item (an imported body's): only that `port`
    is marked, other picks of the face go to the match, and its row says so
    ("the replacement's face there is not an end of a pipe or of a flex item;
    it stays, marked as broken, until it is given new geometry");
  - a body becomes a body of the replacement that is not there, one for
    each body (`BodyUid::missing`, `core/model-base/src/ids.rs`: indices
    counted down from 4294967294, which a design file reads back); the
    feature's error says it in words (`it uses a body of a replaced
    component that the replacement does not have; give it another
    body`), not with the number;
  - a sketch, sketch curve or point, construction geometry or mount frame
    the feature map finds nothing for becomes a face of the replacement's
    first body that no face is (`{"body": "F12.b0", "face":
    "F12:replaced"}`), keeping its own link. A field that takes no face (a
    line's, a point's) gets the edge between that face and itself instead
    (`{"body": "F12.b0", "edge": "E{F12:replaced|F12:replaced}"}`), each
    field by itself, so a feature may name one frame both as a plane and as
    a point; a path (a Pipe's, a Sweep's, a Loft's center line, a plane's or
    a point's along a path, the curve an end of a Curve on Face meets) gets a
    path along that edge (`"edges": [...]`), and so do the `curves` of a
    surface sweep ([Surface sweeps](sweeps-surfaces.md#surface-sweeps)),
    which fails with `the curves it sweeps are on a sketch of a replaced
    component that the replacement does not have; give it other curves`. A
    point of a 3D sketch attached to such geometry (a construction point, a
    sketch's point, the start, middle or end of a curve) gets the vertex of
    that face alone (`{"body": "F12.b0", "vertex": "V{F12:replaced}"}`), its
    own link kept: the 3D sketch fails with `the source of an attachment: the
    component it was on no longer has it; attach the point to another one`
    (`sketch3d.replace_reference` gives it one). A Move/Copy's start or target frame
    ([Coordinate System to Coordinate
    System](solid-features.md#coordinate-system-to-coordinate-system)) takes
    the marker face. A projection of a sketch's or construction geometry
    (a datum; also one that a sketch turned into a 3D sketch keeps) becomes a
    projection of that face (its `source` the face, its
    `body` beside it), a sketch's plane on construction geometry a plane on that
    face, and a link a map by feature kept (`datum_links`) moves to the map
    by body (`links`) under that body; a Pipe or a Loft has no such map, and
    the link goes. The path of a Pattern on
    Path of components becomes a path along an edge of that body that no
    edge is (`{"body": "F12.b0", "edges": ["E{F12:replaced|F12:replaced}"]}`):
    the pattern fails with `its path is on a sketch of a replaced component
    that the replacement does not have; give it another path`. Its row says so
    in words ("the replacement has no sketch geometry that matches it; it stays,
    marked as broken, until it is given new geometry");
  - a profile, which has no place for a face or an edge, names a sketch no
    design has (`FeatureUid::MISSING`, `core/model-base/src/ids.rs`), its
    link gone and its region or curves kept: a region (`{"sketch":
    "F18446744073709551614", "region": "r{c5,c6}"}`; the `profiles` of an
    Extrude, a Revolve, a Sweep, a sheet feature and the others that take
    them, a Cell Grid's `keepouts`, a Loft's `profile` section, a Flex item's
    profile, the `boundary` of a Rectangular Pattern), an entry of
    `profile_curves` (a Sweep's, a Loft's section's) and a Loft's section of
    a sketch's or a curve feature's curves. The `curves` beside marked
    `profiles` are marked so too, both being of one sketch. The feature
    fails with `its profiles or curves are of a replaced component and the
    replacement does not have them; give it others`; its panel opens without
    them;
  - a mark no longer says which sketch or point it was, so two picks may get
    equal marks: two sections of a Loft, two points of a Sweep
    (`profile_points`), a profile and a keep-out of a Cell Grid. Both stay,
    and are not taken for one picked twice, which is refused as ever. Marks
    of two bodies' faces or edges may go to one body of the replacement: two
    `sources` of a Reference Faces or Reference Edges on it stay likewise.
    And one of a body whose other faces matched may go to another body: a
    Curve on Face over several faces stays with them on two bodies;
  - the mate of a hub's Shaft Spline (`slot` `mate`) goes to the
    replacement's shaft spline by the feature map; a spline that mates
    itself is no counterpart. Without one, `mate` names a feature of the
    replacement that is no spline, its `mate_link` kept, and the hub's
    spline fails in words (`the component it mates with has no such
    spline: pick the shaft's spline`) until it is given another mate. The
    mate of a hub's keyway goes to the replacement's keyway likewise; a
    ring's groove is no counterpart of a keyway;
  - a pick into a component inside the replaced one that has no
    counterpart is marked likewise, its link cut at the replaced
    occurrence;
  - an origin plane, axis or point of a component inside the replaced one
    goes to that of the replacement's component paired with it, whether
    that has bodies or not: the definition stays, the link or path goes
    through the new component ("its origin plane is that of the
    replacement's component of the same name"). Such an origin is one a
    construction plane links in its `origin_links` ([Planes from
    another component's origin](construction-measure.md#planes-from-another-components-origin)),
    and one read through the link or occurrence path beside its field or
    its object's own: a sketch's `plane` (`plane_link`), a projected
    `datum`, a move's axis, points, pivot point and frames, the axes of a
    Circular or Rectangular Pattern of components with what the latter
    measures `from` and `to`, the plane of a Mirror of components, a point
    of a Pattern at Points. Without a counterpart it is marked: a plane as
    a face of the replacement's first body that no face is, an axis or a
    point as an edge that no edge is (`{"body": "F12.b0", "edge":
    "E{F12:replaced|F12:replaced}"}`), a projection as above; its path is
    cut at the replaced occurrence, and its link in `origin_links` goes to
    `links` under that body. It is never read from the replacement's own
    origin. An origin of the replaced component itself stays as it is,
    without a row, as a joint's does. Tests:
    `core/model-tests/links/src/replace_component_origins_7081_tests.rs`
    (construction planes) and
    `core/model-tests/links/src/replace_component_origin_paths_7089_tests.rs`
    (patterns, mirrors, moves and sketches).
