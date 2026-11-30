{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "remove_property",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/remove_property.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/remove_property.json)

Properties

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/remove_property.json)

## Native command JSON Schema

Removes a stored property; an occurrence's component value shows again. Its reference: model\_reference \{"command": "remove\_property"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "remove_property" ` | Yes |  |  |
| ` key ` | ` string ` | Yes | The key |  |
| ` owner ` | ` string ` | Yes | The owner by id or name: a component (C2, C0 the root), an occurrence (O3, Wall:2, O1/O4) or a body (F7.b0) | minLength: ` 1 ` |
| ` set ` | ` string ` | Yes | The property set |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "remove_property",
    "key": "Mark",
    "owner": "C0",
    "set": "Identity"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes a stored property; an occurrence's component value shows again. Its reference: model_reference {\"command\": \"remove_property\"}.",
  "examples": [
    {
      "cmd": "remove_property",
      "key": "Mark",
      "owner": "C0",
      "set": "Identity"
    }
  ],
  "properties": {
    "cmd": {
      "const": "remove_property"
    },
    "key": {
      "description": "The key",
      "type": "string"
    },
    "owner": {
      "description": "The owner by id or name: a component (C2, C0 the root), an occurrence (O3, Wall:2, O1/O4) or a body (F7.b0)",
      "minLength": 1,
      "type": "string"
    },
    "set": {
      "description": "The property set",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "owner",
    "set",
    "key"
  ],
  "title": "remove_property",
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

Properties

| Command | Fields | Result |
|---|---|---|
| `remove_property` | `owner`, `set`, `key` | `{}`; an occurrence's component value shows again. Refused when there is none |

## A body's own print values from the Make tab

- **Remove** is `remove_property` with the same `owner`, `set` and `key`:
  one undo step, `Remove perimeters`; the body prints with the value it
  inherits again (an occurrence's, a component's or the profile's).
