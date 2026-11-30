{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "move_history_into_component",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/move_history_into_component.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/move_history_into_component.json)

Moving features into components

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/move_history_into_component.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Moving features into components

| Command | Fields | Result |
|---|---|---|
| `move_history_into_component` | `feature` | `component`, `name`, `features` |

## Moving features into components

A design often starts in the root: sketches, extrudes and fillets made
there, and components only later. The root then holds modelled bodies
and components (a hybrid assembly), and Create Components from Bodies
moves a body into a component without the features that made it.
`move_to_component` (mitcad#171, `document/move_features.rs`) moves the
features themselves into new components placed where they were, as if
they had been made there:

- **Cut scopes follow** (mitcad#859): a moved extrusion's `cut_scope`
  (also a saved one of an extrusion that does not cut) takes the
  destination as its `context` (the component and its occurrence path)
  and so do its targets in the component it left; any scope's
  `excluded_bodies` of the bodies that went name their new place. What
  the component keeps stays named where it is: an automatic scope's
  exclusion of it, and another component's cut into it, then name both
  places. The same holds for an explicit `destination` and for
  `move_history_into_component`.

- `move_history_into_component` with `feature`, a `component_from_bodies`:
  the features that made its bodies go into the component it made, which
  then has their history (Paste New copies it), and the feature goes.
  Refused when one of them also works on a body that stays.
