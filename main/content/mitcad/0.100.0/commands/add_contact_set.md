{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_contact_set",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_contact_set.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_contact_set.json)

Motion studies and contact sets \> Motion study and contact set commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_contact_set.json)

## Native command JSON Schema

Adds a contact set: occurrences whose bodies stop each other's motion. Result: name. Its reference: model\_reference \{"command": "add\_contact\_set"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_contact_set" ` | Yes |  |  |
| ` occurrences ` | ` array ` of (` string `) | Yes | Its occurrences (paths of uids or names) |  |
| ` name ` | ` string ` | No | Its name, unique; default the next Contact\<n\> (Contact1, Contact2, ...) |  |
| ` suppressed ` | ` boolean ` | No | Suppressed | default: ` false ` |


### Structure: ` occurrences `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_contact_set",
    "name": "Stops",
    "occurrences": [
      "Arm:1",
      "Base:1"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a contact set: occurrences whose bodies stop each other's motion. Result: name. Its reference: model_reference {\"command\": \"add_contact_set\"}.",
  "examples": [
    {
      "cmd": "add_contact_set",
      "name": "Stops",
      "occurrences": [
        "Arm:1",
        "Base:1"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_contact_set"
    },
    "name": {
      "description": "Its name, unique; default the next Contact<n> (Contact1, Contact2, ...)",
      "type": "string"
    },
    "occurrences": {
      "description": "Its occurrences (paths of uids or names)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "suppressed": {
      "default": false,
      "description": "Suppressed",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "occurrences"
  ],
  "title": "add_contact_set",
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

Motion studies and contact sets > Motion study and contact set commands and queries

| Command | Fields | Result |
|---|---|---|
| `add_contact_set` | `name` (`Contact<n>` when left out; unique), `occurrences` (required: paths from the root by uids or names, or one occurrence placed once), `suppressed` (default false) | `name`; undo step `Add Contact1` |
