{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "group_features",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/group_features.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/group_features.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/group_features.json)

## Native command JSON Schema

Groups a run of features on the timeline. Result: name. Its reference: model\_reference \{"command": "group\_features"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "group_features" ` | Yes |  |  |
| ` features ` | ` array ` of (` string `) | Yes | The features (uids, in any order), next to each other on the timeline | minItems: ` 1 ` |
| ` name ` | ` string ` | No | The group's name; the next free Group\<n\> when left out |  |


### Structure: ` features `

- ` Array item ` — ` string `: pattern: ` "^F(0\|[1-9][0-9]*)$" `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "group_features",
    "features": [
      "F2",
      "F3"
    ],
    "name": "Base"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Groups a run of features on the timeline. Result: name. Its reference: model_reference {\"command\": \"group_features\"}.",
  "examples": [
    {
      "cmd": "group_features",
      "features": [
        "F2",
        "F3"
      ],
      "name": "Base"
    }
  ],
  "properties": {
    "cmd": {
      "const": "group_features"
    },
    "features": {
      "description": "The features (uids, in any order), next to each other on the timeline",
      "items": {
        "pattern": "^F(0|[1-9][0-9]*)$",
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    },
    "name": {
      "description": "The group's name; the next free Group<n> when left out",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "features"
  ],
  "title": "group_features",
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
| `group_features` | `features` (uids of a run of features next to each other in the timeline, in any order, none in a group yet), `name` (default the next free `Group<n>`) | `name` |
