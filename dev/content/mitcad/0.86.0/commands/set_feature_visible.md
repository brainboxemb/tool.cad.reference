{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "set_feature_visible",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/set_feature_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/set_feature_visible.json)

Commands \> Visibility and display

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/set_feature_visible.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Commands > Visibility and display

| Command | Fields | Result |
|---|---|---|
| `set_feature_visible` | `uid` (a sketch or a construction plane, axis or point), `visible` | undo step `Show Sketch1` / `Hide Plane1` unless nothing changes; nothing recomputed |

### Commands > Visibility and display

- Sketches and construction features: by default a sketch is hidden
  while a feature uses it (a profile, curves or points; suppressed
  features and those after the marker count too) and shown while none
  does; construction geometry is shown. A sketch or a 3D sketch that
  projects or intersects another sketch's curves or points
  (`sketch.project`, also with `section`, and a 3D sketch's linked
  projections) does not use that sketch: the source stays shown while
  more of its curves are picked (mitcad#2045). A light bulb set with
  `set_feature_visible` wins; it is kept and saved with the feature
  (`"visible": true` or `false`) only where it differs from the default,
  so showing a hidden sketch that no feature uses forgets it.

#### Commands > Visibility and display > A sketch that stays shown when a feature uses it

A planar sketch is hidden by default while a feature uses it, and the
command that gives it its first consumer forgets its light bulb, so it
hides in that command's undo step (mitcad#7, see `set_feature_visible`).
The user's preference *Hide a sketch when a feature uses it* (Preferences ›
Sketch, GitHub mitcad/Mitcad#652) turns that off when set to None (for
construction features only with Non-construction features: see
[Sketches kept shown for construction features](#sketches-kept-shown-for-construction-features-mitcad3414)):

- `Document::set_used_sketch_hiding(UsedSketchHiding::None)` (runtime
  only: neither saved, undone nor recomputed;
  `Document::used_sketch_hiding`, `All` by default).
  The application's bridge holds the preference for the whole process
  (`set_used_sketch_hiding`, `core/ffi`) and sets it on the document
  before each `command`; a file's import (`import_f3d` and the others, as
  a command or in an array) runs with the default. The CLI, scripts and
  the headless MCP server keep the default.

- With None, a command after which a planar sketch has its first consumer
  (`add_feature`, `edit_feature`, a reorder, a move into a component, any
  command that changes which features use it) sets its light bulb on
  (`visible: true`, `visible_set: true` in the `timeline` query) when the
  sketch was there and shown before the command, in the command's own undo
  step (`Add Extrude1`); undo takes it back with the feature. A sketch the
  command made, and one hidden before (by hand or as used already),
  follows the default and stays hidden. Light bulbs already set or hidden
  do not change when the preference changes, and the losing of the last
  consumer works as before: the light bulb is forgotten and the sketch is
  shown by default.

- The light bulb set so is saved like one set by hand (`"visible": true`
  on the sketch), so the design opens the same with either preference. 3D
  sketches stay shown with their consumers either way.

- Code: `DocState::follow_sketch_use` (`document/browser.rs`). Tests:
  `core/model-tests/api/src/used_sketch_shown_2393_tests.rs`.

## A sketch shown again hides with its next consumer

With the preference *Hide a sketch when a feature uses it* set to All
features or Non-construction features
([Sketches kept shown for construction features](#sketches-kept-shown-for-construction-features-mitcad3414)),
a planar sketch that a feature uses and that its light bulb shows again
(`set_feature_visible`, the Browser's eye) hides again when a command gives
it another consumer that hides it (GitHub mitcad/Mitcad#1215): a feature
that did not use the sketch before the command and does after it, such as
an `add_feature` of an Extrude of another of its regions, or an
`edit_feature` that makes a feature use it (a profile, curves or points).
The command forgets the light bulb in its own undo step, so undo brings
back the feature and the shown sketch together and redo both.

## View › Show of the whole design

- A hidden kind is left out of the view in every component, linked
  ones included: `origins` the design's origin planes, axes and point
  and the joint origins, `construction` the construction planes, axes and
  points, `sketches` the sketches. No feature's own light bulb
  (`set_feature_visible`, `set_origin_visible`) changes: showing the kind
  again shows what the light bulbs show.

## Intersection Curve

- It makes no body. It has a light bulb as construction geometry has
  (`set_feature_visible`; View › Show's construction hides it too), and
  its results are not kept in the result store.

## 3D sketches: `spatial_sketch` and `sketch3d`

**In the timeline and the browser** (mitcad#1524) a 3D sketch is a sketch:
the `timeline` query gives its `dof` (when it solved) and its light bulb
(`visible`, `visible_set`), which `set_feature_visible` sets as a planar
sketch's (`Hide 3DSketch1`, one undo step); it is shown unless hidden.

## The eyes of a component's folders

- A hidden folder leaves everything in it out of the view: `bodies` the
  component's bodies (the `instances` query and what reads it, as an
  occurrence's light bulb does; the command previews too), `sketches`
  its sketches (planar and 3D), `construction` its construction planes,
  axes, points and Intersection Curves. The component's folder is one for
  all its occurrences. No item's own light bulb (`set_feature_visible`,
  `set_body_visible`) and no body's Show When condition changes, and
  they can still be changed while the folder is hidden: showing the
  folder again shows what they show.

## Coordinate System

- It makes no body; it has a light bulb as construction geometry has
  (`set_feature_visible`; View › Show's construction hides it with the
  rest), and its datum is not kept in the result store.
