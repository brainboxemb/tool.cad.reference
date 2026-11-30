{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "reset_render_settings",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/reset_render_settings.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/reset_render_settings.json)

Commands \> Render settings

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/reset_render_settings.json)

## Native command JSON Schema

Gives the render settings their defaults. Result: changed. Its reference: model\_reference \{"command": "reset\_render\_settings"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "reset_render_settings" ` | Yes |  |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "reset_render_settings"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Gives the render settings their defaults. Result: changed. Its reference: model_reference {\"command\": \"reset_render_settings\"}.",
  "examples": [
    {
      "cmd": "reset_render_settings"
    }
  ],
  "properties": {
    "cmd": {
      "const": "reset_render_settings"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "reset_render_settings",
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

Commands > Render settings

| Command | Fields | Result |
|---|---|---|
| `reset_render_settings` | | `changed`; the defaults, undo step `Reset Render Settings` unless they are already |

### Commands > Render lights

- At most 64 lights; ids are unique. Values out of range, unknown fields
  or kinds and unknown ids are refused with the light's place
  (``lights.light1.power must be between 0 and 1000000, got -1``);
  nothing changes then. `set_render_settings` has no `lights`;
  `reset_render_settings` removes them with the other settings.

### Commands > Render shots

- At most 256 shots; ids and names are unique. Values out of range,
  unknown fields, a camera that looks nowhere and unknown ids are refused
  with the shot's place (``shots.shot1: up must not be along the line of
  sight``); nothing changes then. `set_render_settings` has no `shots`,
  and `reset_render_settings` keeps them: they are cameras, not settings.
