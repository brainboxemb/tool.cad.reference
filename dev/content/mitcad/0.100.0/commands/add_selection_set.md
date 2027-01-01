{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_selection_set",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_selection_set.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_selection_set.json)

Selection sets

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_selection_set.json)

## Native command JSON Schema

Adds a named selection set: links to bodies, components and features (sketches, construction geometry, joints) that leave them where they are. Changes no geometry, timeline or bill of materials. A name another set has is refused. Result: name, members (the count). Its reference: model\_reference \{"command": "add\_selection\_set"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_selection_set" ` | Yes |  |  |
| ` members ` | ` array ` of (` object `) | No | Its members, each once |  |
| ` name ` | ` string ` | No | Its name; the next free SelectionSet\<n\> when left out |  |


### Structure: ` members `

- ` Array item ` — ` object `: A body (body: uid or name at the marker) or a feature (feature: uid or name; sketches, construction geometry and joints are features), with occurrence: the path from the root that places it when it is not in the root; or a component placed in the design (occurrence alone)
    - ` body ` — ` string `: A body's uid (F2.b0) or name
    - ` feature ` — ` string `: A feature's uid (F5) or name
    - ` occurrence ` — ` string `: The occurrence path from the root, by uids (O1/O4) or names (Arm:1/Pin:2)

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_selection_set",
    "members": [
      {
        "body": "F2.b0"
      },
      {
        "feature": "F1"
      }
    ],
    "name": "Favorites"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a named selection set: links to bodies, components and features (sketches, construction geometry, joints) that leave them where they are. Changes no geometry, timeline or bill of materials. A name another set has is refused. Result: name, members (the count). Its reference: model_reference {\"command\": \"add_selection_set\"}.",
  "examples": [
    {
      "cmd": "add_selection_set",
      "members": [
        {
          "body": "F2.b0"
        },
        {
          "feature": "F1"
        }
      ],
      "name": "Favorites"
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_selection_set"
    },
    "members": {
      "description": "Its members, each once",
      "items": {
        "additionalProperties": false,
        "description": "A body (body: uid or name at the marker) or a feature (feature: uid or name; sketches, construction geometry and joints are features), with occurrence: the path from the root that places it when it is not in the root; or a component placed in the design (occurrence alone)",
        "properties": {
          "body": {
            "description": "A body's uid (F2.b0) or name",
            "type": "string"
          },
          "feature": {
            "description": "A feature's uid (F5) or name",
            "type": "string"
          },
          "occurrence": {
            "description": "The occurrence path from the root, by uids (O1/O4) or names (Arm:1/Pin:2)",
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "name": {
      "description": "Its name; the next free SelectionSet<n> when left out",
      "type": "string"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "add_selection_set",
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

Selection sets

| Command | Fields | Effect |
|---|---|---|
| `add_selection_set` | `name` (the next free `SelectionSet<n>` when left out or empty), `members` (default none) | undo step `Add Selection Set Favourites`; refused when another set has the name; result `name`, `members` (the count) |
