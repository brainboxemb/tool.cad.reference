{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_feature_visible",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_feature_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_feature_visible.json)

Visibility and display

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_feature_visible.json)

## Native command JSON Schema

The light bulb of a sketch or a construction feature. Its reference: model\_reference \{"command": "set\_feature\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_feature_visible" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The sketch or construction feature | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` visible ` | ` boolean ` | Yes | Shown or hidden |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_feature_visible",
    "uid": "F1",
    "visible": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The light bulb of a sketch or a construction feature. Its reference: model_reference {\"command\": \"set_feature_visible\"}.",
  "examples": [
    {
      "cmd": "set_feature_visible",
      "uid": "F1",
      "visible": false
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_feature_visible"
    },
    "uid": {
      "description": "The sketch or construction feature",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "visible": {
      "description": "Shown or hidden",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "uid",
    "visible"
  ],
  "title": "set_feature_visible",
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

Visibility and display

| Command | Fields | Result |
|---|---|---|
| `set_feature_visible` | `uid`: a feature the view draws that has no bodies of its own: a sketch (planar or 3D), a curve feature (Intersection Curve, Helix Curve, Equation Curve, Curve on Face, Offset Curve, Composite Curve, Curve through Points, Blend Curve, Isoparametric Curve, Silhouette Curve, Reference Edges, a cosmetic weld, a Move of curves), a construction plane, axis or point, a coordinate system or a joint origin; `visible` | undo step `Show Sketch1` / `Hide Plane1` / `Hide 3DSketch1`. Any other feature is refused (`Extrude1 has no visibility of its own; show or hide its bodies`) |

#### Feature definitions > spatial_sketch > A 3D sketch in the timeline and the browser

A 3D sketch is a sketch there: the `timeline` query gives its `dof` (when
it solved) and its light bulb (`visible`, `visible_set`), which
`set_feature_visible` sets as a planar sketch's (`Hide 3DSketch1`, one undo
step); it is shown unless hidden. The `timeline` query's `sketches` of a
feature lists the 3D sketches it uses beside the planar ones: the browser
lists a Pipe under its route's sketch, and editing the Pipe shows that
sketch for the edit. A 3D sketch is not hidden when a feature uses it
(planar sketches are): its route stays in view.

## Curve features

A curve feature makes one 3D curve and no body: `intersection_curve`,
`helix_curve`, `equation_curve`, `curve_on_face`, `offset_curve`,
`composite_curve`, `curve_through_points`, `isoparametric_curve` and
[`silhouette_curve`](#silhouette_curve) here,
and `blend_curve`, `reference_edges`, a cosmetic weld and a `move` of
curves elsewhere (`FeatureDef::makes_curve`). What they share:

- It has a light bulb as construction geometry has (`set_feature_visible`;
  View › Show's construction hides it too), the Browser files it in the
  Construction folder, and the [`feature_curves` query](#feature_curves)
  lists it; the view draws it as the construction geometry's lines, and a
  click picks the feature, which path inputs take (`app/COMMANDS.md`,
  "Intersection Curve").

### Feature definitions > coordinate_system

- It makes no body; it has a light bulb as construction geometry has
  (`set_feature_visible`; View › Show's construction hides it with the
  rest), and its datum is not kept in the result store. It has no path
  limits and no `drawn` extent.

#### Joints > Joint features > Joint origin feature: joint_origin

- Its datum is a plane with that frame (the `datums` query; a sketch can
  be placed on it); joints use it as `"F9"`. Where a feature wants a line
  or a point (a construction axis or point, a pattern's axis, a Flex item's
  node, a Curve on Face's end), `"F9"` is its z axis through its origin, or
  its origin, as a derived part's mount frame is. It has a light bulb like
  construction geometry (`set_feature_visible`), not a joint's eye.

### Joints > Joints drawn in the view

- `set_joint_shown` turns a joint's own eye on or off. Any other feature
  is refused (`Sketch1 is not a joint whose frames can be shown`): a
  constraint set, a rigid group and a motion link have no frame of their
  own, and a joint origin has its light bulb (`set_feature_visible`). A
  uid that is not in the design: `F9 does not exist`.

## Visibility and display

- **Sketches and construction features.** By default a sketch is hidden
  while a feature uses it and shown while none does
  ([Sketches hidden while features use them](#sketches-hidden-while-features-use-them));
  construction geometry, curve features, coordinate systems and joint
  origins are shown. A light bulb set with `set_feature_visible` wins; it
  is kept and saved with the feature (`"visible": true` or `false`) only
  where it differs from the default, so showing a hidden sketch that no
  feature uses forgets it. The `timeline` query gives a sketch's or
  construction feature's `visible` and `visible_set` (its light bulb was
  set). Deleting a feature forgets its visibility; `paste_new` and copied
  designs start with the defaults. Code: `document/browser.rs`
  (`has_visibility`).

### Visibility and display > Sketches hidden while features use them

- **A sketch shown again hides with its next consumer.** A planar sketch
  that a feature uses and that its light bulb shows again
  (`set_feature_visible`, the Browser's eye) hides again when a command
  gives it another consumer that hides it: a feature that did not use the
  sketch before the command and does after it, such as an `add_feature`
  of an Extrude of another of its regions, or an `edit_feature` that makes
  a feature use it. The command forgets the light bulb in its own undo
  step, so undo brings back the feature and the shown sketch together and
  redo both. Only a new pair of sketch and consumer counts: an edit that
  keeps which features use which sketches (another distance, another
  region of the same sketch, a reorder), a recompute, a parameter change,
  a timeline marker move, a preview and a refused command leave the light
  bulb as it was. Hiding a sketch by hand is never undone so.

### Visibility and display > View › Show of the whole design

- A hidden kind is left out of the view in every component, linked ones
  included: `origins` the design's origin planes, axes and point and the
  joint origins, `planes` the construction planes, `axes` the construction
  axes and coordinate systems, `points` the construction points, `curves`
  the Intersection Curves and the other curve features drawn with the
  construction geometry, `planar_sketches` and `sketches_3d` the sketches,
  `surface_bodies` and `mesh_bodies` the bodies of those kinds (by the
  kernel's kind, the `bodies` query's `kind`: `sheet` and `mesh`), `joints`
  the frames of joints and as-built joints, `annotations` the design's
  annotations. A hidden surface or mesh body is not `visible` in the
  `instances` query and not `shown`: File › Export's Visible bodies leaves
  it out. No light bulb (`set_feature_visible`, `set_body_visible`,
  `set_occurrence_visible`, `set_origin_visible`) changes: showing the kind
  again shows what the light bulbs show.

### Visibility and display > The eyes of a component's folders

- A hidden folder leaves everything in it out of the view: `bodies` the
  component's bodies (the `instances` query and what reads it, as an
  occurrence's light bulb does; the command previews too), `sketches` its
  sketches (planar and 3D), `construction` its construction planes, axes,
  points and Intersection Curves, `origins` the component's origin and
  joint origins. The component's folder is one for all its occurrences.
  No item's own light bulb (`set_feature_visible`, `set_body_visible`)
  and no body's Show When condition changes, and they can still be
  changed while the folder is hidden: showing the folder again shows what
  they show.
