{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_contact_set",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_contact_set.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_contact_set.json)

Motion studies and contact sets \> Motion study and contact set commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_contact_set.json)

## Native command JSON Schema

Renames a contact set, replaces its occurrences or suppresses it. Its reference: model\_reference \{"command": "edit\_contact\_set"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_contact_set" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The contact set by its name |  |
| ` new_name ` | ` string ` | No | Its new name |  |
| ` occurrences ` | ` array ` of (` string `) | No | Its occurrences, replacing all |  |
| ` suppressed ` | ` boolean ` | No | Suppressed |  |


### Structure: ` occurrences `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_contact_set",
    "name": "Stops",
    "suppressed": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a contact set, replaces its occurrences or suppresses it. Its reference: model_reference {\"command\": \"edit_contact_set\"}.",
  "examples": [
    {
      "cmd": "edit_contact_set",
      "name": "Stops",
      "suppressed": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "edit_contact_set"
    },
    "name": {
      "description": "The contact set by its name",
      "type": "string"
    },
    "new_name": {
      "description": "Its new name",
      "type": "string"
    },
    "occurrences": {
      "description": "Its occurrences, replacing all",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "suppressed": {
      "description": "Suppressed",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "edit_contact_set",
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
| `edit_contact_set` | `name` (required), `new_name`, `occurrences` (all, replacing them), `suppressed` | `name` (the new one); undo steps `Suppress Contact1`, `Unsuppress Contact1`, `Edit Contact1`; a change that changes nothing is no undo step |
