{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "add_rigid_group",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/add_rigid_group.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/add_rigid_group.json)

Joints \> Commands and queries

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/add_rigid_group.json)

## Native command JSON Schema

Adds a rigid group: occurrences that move as one. Result: uid, name. Its reference: model\_reference \{"command": "add\_rigid\_group"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_rigid_group" ` | Yes |  |  |
| ` occurrences ` | ` array ` of (` string `) | Yes | The occurrences (uids or names), placed in the group's component |  |
| ` component ` | ` string ` | No | The component (uid or name) it goes into; the active component when left out |  |
| ` name ` | ` string ` | No | Its name |  |


### Structure: ` occurrences `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_rigid_group",
    "name": "Fastener",
    "occurrences": [
      "Bolt:1",
      "Nut:1"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a rigid group: occurrences that move as one. Result: uid, name. Its reference: model_reference {\"command\": \"add_rigid_group\"}.",
  "examples": [
    {
      "cmd": "add_rigid_group",
      "name": "Fastener",
      "occurrences": [
        "Bolt:1",
        "Nut:1"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_rigid_group"
    },
    "component": {
      "description": "The component (uid or name) it goes into; the active component when left out",
      "type": "string"
    },
    "name": {
      "description": "Its name",
      "type": "string"
    },
    "occurrences": {
      "description": "The occurrences (uids or names), placed in the group's component",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "occurrences"
  ],
  "title": "add_rigid_group",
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

Joints > Commands and queries

| Command | Fields | Result |
|---|---|---|
| `add_rigid_group` | `occurrences` (two or more, placed in the component), `name`, `component` | `uid`, `name` |
