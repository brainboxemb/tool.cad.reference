{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "set_feature_appearance",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/set_feature_appearance.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/set_feature_appearance.json)

Appearances that follow a feature's faces

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/set_feature_appearance.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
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
  colour, appearance, material, visibility, per-face appearances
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
  feature was, before the marker.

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

## Appearances that follow a feature's faces

```json
{"cmd": "set_feature_appearance", "features": ["F4"], "appearance": "paint_red"}
{"query": "feature_faces", "uid": "F4"}
{"cmd": "set_feature_appearance", "features": ["F4"], "appearance": null}
```
