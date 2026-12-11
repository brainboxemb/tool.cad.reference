{
  "referenceBackend": "solidcraft",
  "referenceCategory": "settings",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "settings.profile.import",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/settings.profile.import.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/settings.profile.import.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/settings.profile.import.json)

## Input JSON Schema

\`settings.profile.import\`: add a profile from a file or a document, without switching to it. One of \`path\` or \`profile\` is needed; the handler refuses giving both, in its own words.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | [` ProfileNameOrNull `](#input-json-schema-type-profilenameornull) | No | What to call the new profile. The app makes the name it uses unique. Default: the name the profile document carries. |  |
| ` path ` | [` ProfilePathOrNull `](#input-json-schema-type-profilepathornull) | No | The file to read the profile from. Give this or \`profile\`. |  |
| ` profile ` | ` object \| null ` | No | The profile to add, as \`settings.profile.export\` answers with one. Give this or \`path\`. | default: ` null ` |


### Referenced types

#### Input JSON Schema type ProfileNameOrNull

` string \| null `

A settings profile's name: 1 to 64 characters, without control characters. Surrounding whitespace is trimmed away, so the name that is kept can be shorter. \`null\` is the same as leaving it out.


#### Input JSON Schema type ProfilePathOrNull

` string \| null `

A file path: not blank, at most 4096 bytes. \`null\` is the same as leaving it out.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ProfileNameOrNull": {
      "description": "A settings profile's name: 1 to 64 characters, without control characters. Surrounding whitespace is trimmed away, so the name that is kept can be shorter. `null` is the same as leaving it out.",
      "type": [
        "string",
        "null"
      ]
    },
    "ProfilePathOrNull": {
      "description": "A file path: not blank, at most 4096 bytes. `null` is the same as leaving it out.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "path"
      ]
    },
    {
      "required": [
        "profile"
      ]
    }
  ],
  "description": "`settings.profile.import`: add a profile from a file or a document, without switching to it.\nOne of `path` or `profile` is needed; the handler refuses giving both, in its own words.",
  "properties": {
    "name": {
      "$ref": "#/$defs/ProfileNameOrNull",
      "description": "What to call the new profile. The app makes the name it uses unique.\nDefault: the name the profile document carries."
    },
    "path": {
      "$ref": "#/$defs/ProfilePathOrNull",
      "description": "The file to read the profile from. Give this or `profile`."
    },
    "profile": {
      "default": null,
      "description": "The profile to add, as `settings.profile.export` answers with one. Give this or `path`.",
      "type": [
        "object",
        "null"
      ]
    }
  },
  "title": "ProfileImportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`settings.profile.import\` returns: the source it read, and the name when one was given. The app answers with the name it added the profile under, as its \`params\` text says.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` name ` | ` string \| null ` | No | The name the profile is added under, when the call gave one. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` path ` | ` string \| null ` | No | The file the profile was read from, when \`path\` was given. |  |
| ` profile ` | ` object ` | No | The document that was added, when \`profile\` was given. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `settings.profile.import` returns: the source it read, and the name when one was given.\nThe app answers with the name it added the profile under, as its `params` text says.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The name the profile is added under, when the call gave one.",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The file the profile was read from, when `path` was given.",
      "type": [
        "string",
        "null"
      ]
    },
    "profile": {
      "description": "The document that was added, when `profile` was given.",
      "type": "object"
    }
  },
  "title": "ProfileImportResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: file | profile: `solidcraft-profile/1` document, name?: 1..64 characters → name; adds the profile without switching to it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "settings.profile.import",
  "label": "Import Settings Profile",
  "panel": "",
  "params": "path: file | profile: `solidcraft-profile/1` document, name?: 1..64 characters → name; adds the profile without switching to it",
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
| [0.57.0](../../0.57.0/commands/settings.profile.import.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/settings.profile.import.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/settings.profile.import.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/settings.profile.import.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/settings.profile.import.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/settings.profile.import.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/settings.profile.import.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/settings.profile.import.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/settings.profile.import.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/settings.profile.import.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/settings.profile.import.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
