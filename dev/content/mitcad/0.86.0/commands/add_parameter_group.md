{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "add_parameter_group",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/add_parameter_group.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/add_parameter_group.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/add_parameter_group.json)

## Native command JSON Schema

Makes a group of user parameters, with the parent groups it lacks; a group may hold no parameter. Result: group (its path). Its reference: model\_reference \{"command": "add\_parameter\_group"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_parameter_group" ` | Yes |  |  |
| ` group ` | ` string ` | Yes | Its path, nested with / (Cabinet/Doors) | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_parameter_group",
    "group": "Cabinet/Doors"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a group of user parameters, with the parent groups it lacks; a group may hold no parameter. Result: group (its path). Its reference: model_reference {\"command\": \"add_parameter_group\"}.",
  "examples": [
    {
      "cmd": "add_parameter_group",
      "group": "Cabinet/Doors"
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_parameter_group"
    },
    "group": {
      "description": "Its path, nested with / (Cabinet/Doors)",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "group"
  ],
  "title": "add_parameter_group",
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

Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `add_parameter_group` | `group`: a path nested with `/` (`Cabinet/Doors`); the parent groups it lacks are made too ([Parameter groups](#parameter-groups-mitcad2180)) | `group`: its path |

## Parameter groups

- **Groups without parameters are kept.** `add_parameter_group` makes a
  group before anything is in it (`Add Parameter Group Cabinet`); a
  group whose parameters all moved away stays.
