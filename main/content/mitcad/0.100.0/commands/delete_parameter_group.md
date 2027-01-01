{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_parameter_group",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_parameter_group.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_parameter_group.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_parameter_group.json)

## Native command JSON Schema

Deletes a group of user parameters: its parameters move to its parent group (out of any group at the top) and its subgroups up a level; no parameter is deleted. Result: moved (the parameters that were in it). Its reference: model\_reference \{"command": "delete\_parameter\_group"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_parameter_group" ` | Yes |  |  |
| ` group ` | ` string ` | Yes | The group's path | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_parameter_group",
    "group": "Cabinet"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a group of user parameters: its parameters move to its parent group (out of any group at the top) and its subgroups up a level; no parameter is deleted. Result: moved (the parameters that were in it). Its reference: model_reference {\"command\": \"delete_parameter_group\"}.",
  "examples": [
    {
      "cmd": "delete_parameter_group",
      "group": "Cabinet"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_parameter_group"
    },
    "group": {
      "description": "The group's path",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "group"
  ],
  "title": "delete_parameter_group",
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

Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `delete_parameter_group` | `group`: its parameters move to its parent group, its subgroups up a level | `moved`: the parameters that were in it |

### Parameters > Parameter groups

User parameters can be put in groups, so that a design with many of them
lists them by what they belong to (`Table`, `Cabinet`, `Material`). A
group is organization only, like a comment: no value, expression or
feature changes with it, and no group command recomputes. The commands
(`add_parameter_group`, `rename_parameter_group`,
`delete_parameter_group`, `set_parameter_group`) and the
`parameter_groups` query are in [Timeline and
parameters](core.md#timeline-and-parameters).

- **Delete.** `delete_parameter_group` never deletes a parameter: the
  group's own parameters move to its parent group (out of any group when
  it is at the top), and its subgroups with their parameters move up a
  level, merged with a group of the same path there (`Delete Parameter
  Group Cabinet`). The result's `moved` lists the parameters that were in
  the group itself.
