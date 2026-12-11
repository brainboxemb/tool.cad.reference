{
  "referenceBackend": "solidcraft",
  "referenceCategory": "settings",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "settings.profile.rename",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/settings.profile.rename.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/settings.profile.rename.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/settings.profile.rename.json)

## Input JSON Schema

\`settings.profile.rename\`: call a profile something else.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | [` ProfileName `](#input-json-schema-type-profilename) | Yes | The profile to rename. |  |
| ` to ` | [` ProfileName `](#input-json-schema-type-profilename) | Yes | The name to call it. |  |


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
  "description": "`settings.profile.rename`: call a profile something else.",
  "properties": {
    "name": {
      "$ref": "#/$defs/ProfileName",
      "description": "The profile to rename."
    },
    "to": {
      "$ref": "#/$defs/ProfileName",
      "description": "The name to call it."
    }
  },
  "required": [
    "name",
    "to"
  ],
  "title": "ProfileRenameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`settings.profile.rename\` returns: the old name and the new one. The app answers with the new name under \`name\`, as its \`params\` text says.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The profile's name as it was given. |  |
| ` to ` | ` string ` | Yes | The name it has now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `settings.profile.rename` returns: the old name and the new one. The app answers with the\nnew name under `name`, as its `params` text says.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The profile's name as it was given.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "to": {
      "description": "The name it has now.",
      "type": "string"
    }
  },
  "required": [
    "name",
    "to"
  ],
  "title": "ProfileRenameResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name, to: 1..64 characters → name
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rename",
  "id": "settings.profile.rename",
  "label": "Rename Settings Profile",
  "panel": "",
  "params": "name, to: 1..64 characters → name",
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
| [0.57.0](../../0.57.0/commands/settings.profile.rename.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/settings.profile.rename.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/settings.profile.rename.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/settings.profile.rename.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/settings.profile.rename.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/settings.profile.rename.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/settings.profile.rename.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/settings.profile.rename.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/settings.profile.rename.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/settings.profile.rename.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/settings.profile.rename.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
