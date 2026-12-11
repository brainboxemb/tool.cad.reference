{
  "referenceBackend": "solidcraft",
  "referenceCategory": "settings",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "settings.profile.delete",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/settings.profile.delete.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/settings.profile.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/settings.profile.delete.json)

## Input JSON Schema

\`settings.profile.delete\`: remove a profile.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | [` ProfileName `](#input-json-schema-type-profilename) | Yes | The profile to remove. |  |


### Referenced types

#### Input JSON Schema type ProfileName

` string `

A settings profile's name: 1 to 64 characters, without control characters. Surrounding whitespace is trimmed away, so the name that is kept can be shorter.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ProfileName": {
      "description": "A settings profile's name: 1 to 64 characters, without control characters. Surrounding whitespace is trimmed away, so the name that is kept can be shorter.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`settings.profile.delete`: remove a profile.",
  "properties": {
    "name": {
      "$ref": "#/$defs/ProfileName",
      "description": "The profile to remove."
    }
  },
  "required": [
    "name"
  ],
  "title": "ProfileDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`settings.profile.delete\` returns: the echo. The app answers with \`deleted\` instead, as its \`params\` text says.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The profile's name, with surrounding whitespace trimmed away. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `settings.profile.delete` returns: the echo. The app answers with `deleted` instead, as its\n`params` text says.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The profile's name, with surrounding whitespace trimmed away.",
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
  "required": [
    "name"
  ],
  "title": "ProfileDeleteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name → deleted
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "settings.profile.delete",
  "label": "Delete Settings Profile",
  "panel": "",
  "params": "name → deleted",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/settings.profile.delete.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/settings.profile.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/settings.profile.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/settings.profile.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/settings.profile.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/settings.profile.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/settings.profile.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/settings.profile.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/settings.profile.delete.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/settings.profile.delete.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/settings.profile.delete.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
