{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_component_color",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_component_color.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_component_color.json)

Components and occurrences \> A component's chosen color

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_component_color.json)

## Native command JSON Schema

Gives a component (not the root) one of the application's eight component palette colors, which its Browser rows, timeline band, Component Colors and section caps take, or the automatic color again. Result: component, color. Its reference: model\_reference \{"command": "set\_component\_color"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_component_color" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The component: its uid (C2; C0 the root) or name |  |
| ` color ` | ` integer \| null ` | No | The palette's color, 0 to 7; null or left out: the automatic one | minimum: ` 0 `; maximum: ` 7 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_component_color",
    "color": 3,
    "component": "C2"
  },
  {
    "cmd": "set_component_color",
    "color": null,
    "component": "C2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Gives a component (not the root) one of the application's eight component palette colors, which its Browser rows, timeline band, Component Colors and section caps take, or the automatic color again. Result: component, color. Its reference: model_reference {\"command\": \"set_component_color\"}.",
  "examples": [
    {
      "cmd": "set_component_color",
      "color": 3,
      "component": "C2"
    },
    {
      "cmd": "set_component_color",
      "color": null,
      "component": "C2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_component_color"
    },
    "color": {
      "description": "The palette's color, 0 to 7; null or left out: the automatic one",
      "maximum": 7,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "component": {
      "description": "The component: its uid (C2; C0 the root) or name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "component"
  ],
  "title": "set_component_color",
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

Components and occurrences > A component's chosen color

| Command | Fields | Result |
|---|---|---|
| `set_component_color` | `component` (uid or name; not the root), `color` (the palette's slot, 0 to 7; null or left out: the automatic color again) | `component`, `color` |

### Components and occurrences > A component's chosen color

- A design exported as a script sets it with `set_component_color` after
  the components' policies. The application gives a variants' family (one
  component to the user) its first component's color, and its Color ▸ sets
  it there.
