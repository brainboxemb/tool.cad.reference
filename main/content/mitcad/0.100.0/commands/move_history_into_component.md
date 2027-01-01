{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "move_history_into_component",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/move_history_into_component.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/move_history_into_component.json)

Moving items between components \> Moving features into components

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/move_history_into_component.json)

## Native command JSON Schema

Moves a base feature's history into the component its bodies are in. Result: component, name, features. Its reference: model\_reference \{"command": "move\_history\_into\_component"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "move_history_into_component" ` | Yes |  |  |
| ` feature ` | ` string ` | Yes | The feature | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "move_history_into_component",
    "feature": "F3"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves a base feature's history into the component its bodies are in. Result: component, name, features. Its reference: model_reference {\"command\": \"move_history_into_component\"}.",
  "examples": [
    {
      "cmd": "move_history_into_component",
      "feature": "F3"
    }
  ],
  "properties": {
    "cmd": {
      "const": "move_history_into_component"
    },
    "feature": {
      "description": "The feature",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "feature"
  ],
  "title": "move_history_into_component",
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

Moving items between components > Moving features into components

| Command | Fields | Result |
|---|---|---|
| `move_history_into_component` | `feature`: a `component_from_bodies` | `component`, `name`, `features` |

## Construction sets

- **A deleted item leaves its set** in the step that deletes it, and so
  does an item moved into another component (`move_to_component`,
  `move_history_into_component`); a deleted component takes its sets
  along. Undo brings them back with the item. A body that a later feature
  consumes or that the marker rolls back stays a member, inactive.

## Selection sets

- **A moved item takes its members along**, in the undo step that moves
  it: the features (and the bodies they made) that `move_to_component`
  (into new components or a `destination`) or
  `move_history_into_component` puts into another component are placed by
  the occurrence path that leads there now, and so are the bodies a
  `transfer_bodies` moves (seen at its source's path: at its
  destination's); an occurrence reparented (`reparent_occurrence`) takes
  the paths through it along (the occurrence's own member and what it
  places); Save Component as Design with Replace renames the members'
  references as it renames the comments'. A member that becomes one the
  set has already is kept once. Undo puts them back with the move. Deleting
  or rolling back a body transfer later does not take its bodies' members
  back to the source.

### Moving items between components > Moving features into components

- **Cut scopes follow.** A moved extrusion's `cut_scope` (also a saved
  one of an extrusion that does not cut) takes the destination as its
  `context` (the component and its occurrence path) and so do its targets
  in the component it left; any scope's `excluded_bodies` of the bodies
  that went name their new place. What the component keeps stays named
  where it is: an automatic scope's exclusion of it, and another
  component's cut into it, then name both places. The same holds for an
  explicit `destination` and for `move_history_into_component`.

- **`move_history_into_component`** with `feature`, a
  `component_from_bodies`: the features that made its bodies go into the
  component it made, which then has their history (Paste New copies it),
  and the feature goes. Refused when one of them also works on a body
  that stays.

## When components were made and copied

The `timeline` query, when the design has any:

- `entries`, in timeline order, each with
  - `occurrence`: the occurrence the operation placed (one entry each);
  - `kind`: `new_component` (`create_component`), `paste`
    (`copy_occurrence`), `paste_new`, `move_features` and
    `move_to_component` (`move_to_component` without and with a new
    `destination`; `move_history_into_component` is `move_features`, in the
    place of the feature it takes away), `insert_component` and
    `insert_from_library` (`insert_component` with `link` false, or of a
    component the design has already in the same values);
  - `name`: the occurrence's name now (`Bolt:2`); `component`: what it
    places; `parent`: the component it is placed in;
  - `position`: the number of features before it. Several entries can have
    the same one; `paste_new` is right before the features it copied;
  - `before_marker`: whether it is before the timeline marker.

## Decals

- **Its face** is a face reference (`{"body", "face"}`, see
  [References to geometry](core.md#references-to-geometry)) with an
  optional `occurrence` (the body's UID path from the design root). A
  face that unrolls flat takes a decal: a planar, cylindrical or conical
  face, and a general cylinder or cone (a face whose straight lines run
  side by side or meet in one point). The face is found again by its
  topological name at the timeline marker each time the decal is asked
  for (a face renamed by a sketch change is followed, as references
  are), so the decal follows it when the model changes; one whose face is
  gone keeps its settings and says why (`error`) until it is put on
  another face. The `occurrence` follows the edits that move the body's
  occurrence or the body: Reparent Occurrence, `move_to_component` (also
  with an explicit `destination`) and `move_history_into_component`, a
  linked design that comes back with its root and Save Component as
  Design with Replace.
