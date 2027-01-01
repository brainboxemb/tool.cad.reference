{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "order_parameter_group",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/order_parameter_group.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/order_parameter_group.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/order_parameter_group.json)

## Native command JSON Schema

Puts a group's own parameters and/or its subgroups in a new form order, in one undo step that recomputes nothing; those not listed follow in their order. Result: group. Its reference: model\_reference \{"command": "order\_parameter\_group"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "order_parameter_group" ` | Yes |  |  |
| ` group ` | ` string ` | No | The group's path; "" for the top level (the parameters of no group and the groups at the top) | default: ` "" ` |
| ` parameters ` | ` array ` of (` string `) | No | The group's own parameters in the new order |  |
| ` subgroups ` | ` array ` of (` string `) | No | Its subgroups' own names in the new order |  |


### Structure: ` parameters `

- ` Array item ` — ` string `

### Structure: ` subgroups `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "order_parameter_group",
    "group": "",
    "subgroups": [
      "Size",
      "Holes"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Puts a group's own parameters and/or its subgroups in a new form order, in one undo step that recomputes nothing; those not listed follow in their order. Result: group. Its reference: model_reference {\"command\": \"order_parameter_group\"}.",
  "examples": [
    {
      "cmd": "order_parameter_group",
      "group": "",
      "subgroups": [
        "Size",
        "Holes"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "order_parameter_group"
    },
    "group": {
      "default": "",
      "description": "The group's path; \"\" for the top level (the parameters of no group and the groups at the top)",
      "type": "string"
    },
    "parameters": {
      "description": "The group's own parameters in the new order",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "subgroups": {
      "description": "Its subgroups' own names in the new order",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "order_parameter_group",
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
| `order_parameter_group` | `group` (`""`: the top), `parameters` and/or `subgroups` in form order | `group` |
