{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_parameter_group",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_parameter_group.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_parameter_group.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_parameter_group.json)

## Native command JSON Schema

Renames a group of user parameters: its subgroups and the parameters in them follow. Refused when another group has the new path. Result: group (the new path). Its reference: model\_reference \{"command": "rename\_parameter\_group"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_parameter_group" ` | Yes |  |  |
| ` group ` | ` string ` | Yes | The group's path | minLength: ` 1 ` |
| ` new_group ` | ` string ` | Yes | Its whole new path (Cabinet/Fronts) | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_parameter_group",
    "group": "Cabinet/Doors",
    "new_group": "Cabinet/Fronts"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a group of user parameters: its subgroups and the parameters in them follow. Refused when another group has the new path. Result: group (the new path). Its reference: model_reference {\"command\": \"rename_parameter_group\"}.",
  "examples": [
    {
      "cmd": "rename_parameter_group",
      "group": "Cabinet/Doors",
      "new_group": "Cabinet/Fronts"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_parameter_group"
    },
    "group": {
      "description": "The group's path",
      "minLength": 1,
      "type": "string"
    },
    "new_group": {
      "description": "Its whole new path (Cabinet/Fronts)",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "group",
    "new_group"
  ],
  "title": "rename_parameter_group",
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
| `rename_parameter_group` | `group`, `new_group` (the whole new path) | `group`: the new path |

### Parameters > Parameter groups

User parameters can be put in groups, so that a design with many of them
lists them by what they belong to (`Table`, `Cabinet`, `Material`). A
group is organization only, like a comment: no value, expression or
feature changes with it, and no group command recomputes. The commands
(`add_parameter_group`, `rename_parameter_group`,
`delete_parameter_group`, `set_parameter_group`) and the
`parameter_groups` query are in [Timeline and
parameters](core.md#timeline-and-parameters).

- **Rename.** `rename_parameter_group` gives a group a whole new path
  (`{"group": "Cabinet", "new_group": "Table"}`, `Rename Parameter Group
  Cabinet to Table`): its subgroups and every parameter in them follow
  (`Cabinet/Doors` becomes `Table/Doors`). A new path may put the group
  under another one (`Material/Fronts`); the parents it lacks are made.
  Refused: a group that does not exist, a path another group has, and a
  path within the group itself. The same path is no undo step.
