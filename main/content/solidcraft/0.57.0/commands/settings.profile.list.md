{
  "referenceBackend": "solidcraft",
  "referenceCategory": "settings",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "settings.profile.list",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/settings.profile.list.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/settings.profile.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/settings.profile.list.json)

## Input JSON Schema

\`settings.profile.list\`: no parameters. The app answers it; without an app the call does nothing.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`settings.profile.list`: no parameters. The app answers it; without an app the call does nothing.",
  "title": "ProfileListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`settings.profile.list\` returns: the echo, which is empty. The app answers with \`profiles\` and \`active\` instead, as its \`params\` text says.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `settings.profile.list` returns: the echo, which is empty. The app answers with\n`profiles` and `active` instead, as its `params` text says.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "ProfileListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ profiles: [name], active: name|null; handled by the app
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "settings.profile.list",
  "label": "Settings Profiles",
  "panel": "",
  "params": "→ profiles: [name], active: name|null; handled by the app",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/settings.profile.list.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/settings.profile.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/settings.profile.list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/settings.profile.list.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/settings.profile.list.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/settings.profile.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/settings.profile.list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/settings.profile.list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/settings.profile.list.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/settings.profile.list.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/settings.profile.list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
