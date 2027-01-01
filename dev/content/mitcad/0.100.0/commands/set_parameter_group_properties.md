{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_parameter_group_properties",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_parameter_group_properties.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_parameter_group_properties.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_parameter_group_properties.json)

## Native command JSON Schema

Changes a parameter group's properties as a section of the design's form, in one undo step that recomputes nothing. Result: group. Its reference: model\_reference \{"command": "set\_parameter\_group\_properties"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_parameter_group_properties" ` | Yes |  |  |
| ` group ` | ` string ` | Yes | The group's path | minLength: ` 1 ` |
| ` collapsed ` | ` boolean ` | No | The section starts collapsed |  |
| ` help ` | ` string \| null ` | No | A sentence shown under the title; null or "" clears it |  |
| ` icon ` | ` string \| null ` | No | An icon name of the app's icon set; null or "" clears it |  |
| ` label ` | ` string \| null ` | No | The section's title; null or "": the group's own name |  |
| ` order ` | ` array ` of (` string `) | No | The group's own parameters in form order; those not listed follow in the order they were made |  |
| ` published ` | ` boolean \| null ` | No | Its parameters are on the form (true) or not (false); null: as its parent group. A parameter's own flag goes first |  |
| ` visible_when ` | ` string \| null ` | No | A condition: the section and everything in it is shown only while it holds; null or "" removes it |  |


### Structure: ` order `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_parameter_group_properties",
    "group": "Size",
    "label": "Overall size",
    "published": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a parameter group's properties as a section of the design's form, in one undo step that recomputes nothing. Result: group. Its reference: model_reference {\"command\": \"set_parameter_group_properties\"}.",
  "examples": [
    {
      "cmd": "set_parameter_group_properties",
      "group": "Size",
      "label": "Overall size",
      "published": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_parameter_group_properties"
    },
    "collapsed": {
      "description": "The section starts collapsed",
      "type": "boolean"
    },
    "group": {
      "description": "The group's path",
      "minLength": 1,
      "type": "string"
    },
    "help": {
      "description": "A sentence shown under the title; null or \"\" clears it",
      "type": [
        "string",
        "null"
      ]
    },
    "icon": {
      "description": "An icon name of the app's icon set; null or \"\" clears it",
      "type": [
        "string",
        "null"
      ]
    },
    "label": {
      "description": "The section's title; null or \"\": the group's own name",
      "type": [
        "string",
        "null"
      ]
    },
    "order": {
      "description": "The group's own parameters in form order; those not listed follow in the order they were made",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "published": {
      "description": "Its parameters are on the form (true) or not (false); null: as its parent group. A parameter's own flag goes first",
      "type": [
        "boolean",
        "null"
      ]
    },
    "visible_when": {
      "description": "A condition: the section and everything in it is shown only while it holds; null or \"\" removes it",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "cmd",
    "group"
  ],
  "title": "set_parameter_group_properties",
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
| `set_parameter_group_properties` | `group`, any of `label`, `help`, `icon`, `collapsed`, `visible_when`, `published`, `order` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)) | `group` |
