{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_notebook_pins_visible",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_notebook_pins_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_notebook_pins_visible.json)

Notebook

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_notebook_pins_visible.json)

## Native command JSON Schema

The eye of a component's Notebook: shows or hides its pins. Result: changed. Its reference: model\_reference \{"command": "set\_notebook\_pins\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_notebook_pins_visible" ` | Yes |  |  |
| ` visible ` | ` boolean ` | Yes |  |  |
| ` component ` | ` string ` | No | The component whose Notebook it is (C2); left out: the root's |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_notebook_pins_visible",
    "visible": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The eye of a component's Notebook: shows or hides its pins. Result: changed. Its reference: model_reference {\"command\": \"set_notebook_pins_visible\"}.",
  "examples": [
    {
      "cmd": "set_notebook_pins_visible",
      "visible": false
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_notebook_pins_visible"
    },
    "component": {
      "description": "The component whose Notebook it is (C2); left out: the root's",
      "type": "string"
    },
    "visible": {
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "visible"
  ],
  "title": "set_notebook_pins_visible",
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

Notebook

| Command | Fields | Result |
|---|---|---|
| `set_notebook_pins_visible` | `visible`, `component` | `changed` |
