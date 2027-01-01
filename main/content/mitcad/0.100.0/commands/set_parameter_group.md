{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_parameter_group",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_parameter_group.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_parameter_group.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_parameter_group.json)

## Native command JSON Schema

Moves user parameters into a group in one undo step (the group made when it does not exist), or out of their groups with "". Result: group. Its reference: model\_reference \{"command": "set\_parameter\_group"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_parameter_group" ` | Yes |  |  |
| ` names ` | ` array ` of (` string `) | Yes | The user parameters | minItems: ` 1 ` |
| ` group ` | ` string ` | No | The group's path; empty for none | default: ` "" ` |


### Structure: ` names `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_parameter_group",
    "group": "Cabinet",
    "names": [
      "width",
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
  "description": "Moves user parameters into a group in one undo step (the group made when it does not exist), or out of their groups with \"\". Result: group. Its reference: model_reference {\"command\": \"set_parameter_group\"}.",
  "examples": [
    {
      "cmd": "set_parameter_group",
      "group": "Cabinet",
      "names": [
        "width",
        "depth"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_parameter_group"
    },
    "group": {
      "default": "",
      "description": "The group's path; empty for none",
      "type": "string"
    },
    "names": {
      "description": "The user parameters",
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
  "title": "set_parameter_group",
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
| `set_parameter_group` | `names` (user parameters), `group` (`""`: out of their groups) | `group` |

### Parameters > Parameter groups

User parameters can be put in groups, so that a design with many of them
lists them by what they belong to (`Table`, `Cabinet`, `Material`). A
group is organization only, like a comment: no value, expression or
feature changes with it, and no group command recomputes. The commands
(`add_parameter_group`, `rename_parameter_group`,
`delete_parameter_group`, `set_parameter_group`) and the
`parameter_groups` query are in [Timeline and
parameters](core.md#timeline-and-parameters).

- **A parameter is in at most one group.** `add_parameter` takes `group`
  (in the same undo step; the group is made when it does not exist), and
  `set_parameter`'s `group` moves a parameter (`""` takes it out of its
  group). `set_parameter_group` moves several in one undo step
  (`{"cmd": "set_parameter_group", "names": ["width", "depth"], "group":
  "Cabinet"}`, `Move 2 Parameters to Group Cabinet`). Only user
  parameters have groups: a dimension's or a feature's parameter is
  refused (`d1 is not a user parameter: only user parameters go in
  groups`). A parameter that is deleted, or that a feature adopts, leaves
  its group; a renamed one keeps it.

## A linked skeleton's parameters

- **Read only.** `set_parameter`, `rename_parameter`, `delete_parameter`,
  `set_parameter_group` and an import that changes one are refused
  (`parameter Width is a linked design's: change it in that design, then
  update the link`). `expression` is the value written out.
