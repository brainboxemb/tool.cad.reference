{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_feature_appearance",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_feature_appearance.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_feature_appearance.json)

Appearances that follow a feature's faces

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_feature_appearance.json)

## Native command JSON Schema

Gives features an appearance that follows their faces: the faces each feature makes or changes at the timeline marker (as the feature\_faces query lists them) show it, found again after every edit; a face's own appearance still comes first. One undo step. Its reference: model\_reference \{"command": "set\_feature\_appearance"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_feature_appearance" ` | Yes |  |  |
| ` features ` | ` array ` of (` string `) | Yes | The features (F7) | minItems: ` 1 ` |
| ` appearance ` | ` string \| null ` | No | An appearance's id; null or left out: the features' faces no longer follow one (Default) |  |


### Structure: ` features `

- ` Array item ` — ` string `: pattern: ` "^F(0\|[1-9][0-9]*)$" `

### Upstream examples (not replay-verified)

```json
[
  {
    "appearance": "paint_red",
    "cmd": "set_feature_appearance",
    "features": [
      "F4"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Gives features an appearance that follows their faces: the faces each feature makes or changes at the timeline marker (as the feature_faces query lists them) show it, found again after every edit; a face's own appearance still comes first. One undo step. Its reference: model_reference {\"command\": \"set_feature_appearance\"}.",
  "examples": [
    {
      "appearance": "paint_red",
      "cmd": "set_feature_appearance",
      "features": [
        "F4"
      ]
    }
  ],
  "properties": {
    "appearance": {
      "description": "An appearance's id; null or left out: the features' faces no longer follow one (Default)",
      "type": [
        "string",
        "null"
      ]
    },
    "cmd": {
      "const": "set_feature_appearance"
    },
    "features": {
      "description": "The features (F7)",
      "items": {
        "pattern": "^F(0|[1-9][0-9]*)$",
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "features"
  ],
  "title": "set_feature_appearance",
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

Appearances that follow a feature's faces

| Command | Fields | Result |
|---|---|---|
| `set_feature_appearance` | `features` (feature uids), `appearance` (an id, or null: the link goes, Default) | undo step `Set Appearance of Emboss1` / `Set Appearance of 2 Features` / `Clear Appearance of Emboss1` unless nothing changes; a feature that is not there, or with an appearance one without faces at the marker, is refused |

## Discard History

- **Bodies.** Every body the component has at the timeline marker (solid,
  surface, mesh; hidden ones stay hidden) becomes a body of the new base
  feature, its id new (`<base>.b<n>`, not `replaces`), with its name,
  colour, appearance, material, visibility, print orientation (a piece of
  a split for the print bed: the one it took from the body that was split,
  as a direction), per-face appearances
  (renamed to the base feature's faces) and stored properties
  (`set_property` on the body: written as the new body's,
  the old body's entry removed; with Flatten every placement's new body
  gets the placed body's properties, and a compound body of several the
  first body's value where they hold the same set and key). The faces an
  appearance that follows a removed feature's faces paints
  (`set_feature_appearance`) get that appearance as per-face appearances
  of the new body, so they look the same; the link goes with its feature,
  and undo brings it back. A body of a
  base feature that no
  later feature changed (`body_last_features` is that base feature) keeps
  its base feature as it is (`kept_bodies`): an imported mesh is not
  copied. The base feature goes where the component's first removed
  feature was, or the feature that made the component (Flatten: or one that
  goes with it), before the marker.

## Convert to Features

A saved [Display State](app-and-agents.md#display-states) keeps the light bulbs and the
isolation of the part's bodies for the bodies that took their place, and a
body's place in a construction set is that of the body it became. An
appearance given to the part's feature
([`set_feature_appearance`](app-and-agents.md#appearances-that-follow-a-features-faces))
goes to each new feature that makes or changes faces, before any the source
gave them, so the faces it painted show it still. The part's feature in a
selection set becomes the feature of its first body, as a comment on it does
(`convert_keeps_6311_tests.rs` in `core.model.links`).

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **Painted faces:** a face that shows another appearance than its body in
  the source design shows it in the linked body too, when the
  link is made and when it is read again, also in a design linked with its
  components: one of its own (`set_face_appearance`), that of a feature
  whose face it is (`set_feature_appearance`), or the look it keeps of the
  body it came from (`keep_appearances` of a Combine and other features).
  Each such face is found on the body's shape
  there; it is the linked face `<feature>:import(<n>)` at the
  same place among the body's faces (`n`: the body's first face plus that
  place). The appearance comes as a body's does, and the base body's entry
  records it (`face_appearances`: appearance ids by `n`, written as text,
  `{"2": "blue"}`). When the link is read again, a face whose appearance
  is still the one its source gave (or that has none where the source
  gave none) takes the new one, or loses it when the source's face shows
  its body's look again; a face painted on the linked body by hand
  (`set_face_appearance`) or bound to an expression keeps its own. The
  other faces show the body's appearance. A component linked with options
  (a derived part) brings them by the same rules: its part names each face
  of the source's bodies `<part>:part(<name>)` after the name the face has
  there, so each painted face found is the part's face
  `<part>:part(<name>)`; a square end's face of a part cut to length (its
  library's `build` names the length's parameter) is the part's end face
  `<part>:end_a` or `<part>:end_b`, as the part names it. The link's
  `given` records them per body (`faces`: appearance ids by the part's
  face name).

### Appearances > Appearances of faces

- The wall of a hole that an ordinary feature cut into a sheet has two names
  ([Names after a sketch
  change](core.md#names-after-a-sketch-change)). Its
  appearance is kept by the cut's own, `F5:side(c1)`, whichever name
  `set_face_appearance` is given, so `face` can differ from the name given;
  `faces` has the name the wall has at the marker. The appearance stays when
  a Sheet Cut comes, is suppressed or is deleted, and either name changes or
  clears it. The filament material, the print appearance, the print bed
  face, support regions and an appearance that follows the cut's faces
  (`set_feature_appearance`) find the wall the same way.

## Appearances that follow a feature's faces

```json
{"cmd": "set_feature_appearance", "features": ["F4"], "appearance": "paint_red"}
{"query": "feature_faces", "uid": "F4"}
{"cmd": "set_feature_appearance", "features": ["F4"], "appearance": null}
```
