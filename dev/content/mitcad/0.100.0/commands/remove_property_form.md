{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "remove_property_form",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/remove_property_form.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/remove_property_form.json)

Properties \> Property forms

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/remove_property_form.json)

## Native command JSON Schema

Removes a property form; the properties it filled in stay. One undo step. Its reference: model\_reference \{"command": "remove\_property\_form"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "remove_property_form" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The form | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "remove_property_form",
    "name": "Purchasing"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes a property form; the properties it filled in stay. One undo step. Its reference: model_reference {\"command\": \"remove_property_form\"}.",
  "examples": [
    {
      "cmd": "remove_property_form",
      "name": "Purchasing"
    }
  ],
  "properties": {
    "cmd": {
      "const": "remove_property_form"
    },
    "name": {
      "description": "The form",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "remove_property_form",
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

Properties > Property forms

| Command | Fields | Result |
|---|---|---|
| `remove_property_form` | `name` | `{}`; undo step `Remove Property Form <name>`. The properties it filled in stay |
