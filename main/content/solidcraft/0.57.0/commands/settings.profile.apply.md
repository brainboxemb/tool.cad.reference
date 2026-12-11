{
  "referenceBackend": "solidcraft",
  "referenceCategory": "settings",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "settings.profile.apply",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/settings.profile.apply.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/settings.profile.apply.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/settings.profile.apply.json)

## Input JSON Schema

\`settings.profile.apply\`: switch to a profile, changing every setting it holds at once.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | [` ProfileName `](#input-json-schema-type-profilename) | Yes | The profile to apply. |  |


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
  "description": "`settings.profile.apply`: switch to a profile, changing every setting it holds at once.",
  "properties": {
    "name": {
      "$ref": "#/$defs/ProfileName",
      "description": "The profile to apply."
    }
  },
  "required": [
    "name"
  ],
  "title": "ProfileApplyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`settings.profile.apply\` returns: the echo. The app answers with \`applied\` and \`skipped\` too, as its \`params\` text says.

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
  "description": "What `settings.profile.apply` returns: the echo. The app answers with `applied` and `skipped`\ntoo, as its `params` text says.",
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
  "title": "ProfileApplyResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name → name, applied, skipped: [preference]; switches every setting the profile holds at once
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "settings.profile.apply",
  "label": "Apply Settings Profile",
  "panel": "",
  "params": "name → name, applied, skipped: [preference]; switches every setting the profile holds at once",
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
| [0.61.0](../../0.61.0/commands/settings.profile.apply.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/settings.profile.apply.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/settings.profile.apply.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/settings.profile.apply.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/settings.profile.apply.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/settings.profile.apply.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/settings.profile.apply.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/settings.profile.apply.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/settings.profile.apply.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/settings.profile.apply.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/settings.profile.apply.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
