{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "move_to_user_parameters",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/move_to_user_parameters.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/move_to_user_parameters.json)

Parameter commands and queries \> Move to User Parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/move_to_user_parameters.json)

## Native command JSON Schema

Moves model parameters (a feature's value, a sketch dimension's) to the user parameters in one undo step that recomputes nothing: each keeps its name, expression and value, and the value that used it uses it by name. Refused for a user parameter, a measured value (a driven dimension's) or a parameter more than one value uses. Result: user\_parameters (name, feature, feature\_name, slot). Its reference: model\_reference \{"command": "move\_to\_user\_parameters"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "move_to_user_parameters" ` | Yes |  |  |
| ` names ` | ` array ` of (` string `) | Yes | The model parameters | minItems: ` 1 ` |


### Structure: ` names `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "move_to_user_parameters",
    "names": [
      "depth"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves model parameters (a feature's value, a sketch dimension's) to the user parameters in one undo step that recomputes nothing: each keeps its name, expression and value, and the value that used it uses it by name. Refused for a user parameter, a measured value (a driven dimension's) or a parameter more than one value uses. Result: user_parameters (name, feature, feature_name, slot). Its reference: model_reference {\"command\": \"move_to_user_parameters\"}.",
  "examples": [
    {
      "cmd": "move_to_user_parameters",
      "names": [
        "depth"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "move_to_user_parameters"
    },
    "names": {
      "description": "The model parameters",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "names"
  ],
  "title": "move_to_user_parameters",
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

Parameter commands and queries > Move to User Parameters

| Command | Fields | Result |
|---|---|---|
| `move_to_user_parameters` | `names`: model parameters (kind `model` in the `parameters` query) | `user_parameters`: for each moved parameter its `name`, the `feature` that owned it (uid) with its `feature_name` (absent for a model parameter no feature owned) and the `slot` of that feature that uses it (`extent.distance`; empty when none does); one undo step `Move depth to User Parameters` (`Move 2 Parameters to User Parameters`) |

## Values

- **A feature value that uses the slot's own parameter**
  follows the same rule in `edit_feature`: `depth * 2` in the distance of
  an extrusion whose distance is `depth` (its own parameter) keeps `depth`,
  with its name, expression and value, as a user parameter, and the
  distance takes the value as a new parameter of the extrusion (the next
  free `d<n>`; `height = depth * 2` names it `height`), in the same command
  and undo step. Unlike a sketch dimension's, the bare own name (`depth`)
  leaves the slot as it is: definitions read back from the model (the
  `feature` query's `def`) name their own parameters so. A parameter
  another slot of the feature or another feature uses as well stays the
  feature's: the slot only gets a parameter of its own. The result's
  `user_parameters` lists what moved (`name`, `slot` such as
  `extent.distance`, and the `parameter` the slot uses now) and its `notes`
  say it (`depth is now a user parameter (10 mm); Extrude1 distance is d3
  = depth * 2`); a preview of the edit says it in its `infos` and moves
  nothing. `depth = depth * 2` is a circular reference, as above. To move
  a feature's own parameter as it is, use `move_to_user_parameters`
  ([Move to User Parameters](parameters.md#move-to-user-parameters)).

### Parameter commands and queries > Move to User Parameters

```json
{"cmd": "move_to_user_parameters", "names": ["depth", "ring_od"]}
```

Moves any model parameter, a feature's or a sketch dimension's, to the
user parameters as it is. A sketch dimension's own parameter also moves
with `sketch.set_dimension` and its bare name; a feature's value has only
this command (`edit_feature` with the bare own name leaves the slot as it
is; [Values](core.md#values)).
