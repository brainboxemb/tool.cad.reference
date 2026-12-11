{
  "referenceBackend": "solidcraft",
  "referenceCategory": "settings",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "settings.profile.export",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/settings.profile.export.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/settings.profile.export.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/settings.profile.export.json)

## Input JSON Schema

\`settings.profile.export\`: a profile's document, written to a file when one is given.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | [` ProfileName `](#input-json-schema-type-profilename) | Yes | The profile to export. |  |
| ` path ` | [` ProfilePathOrNull `](#input-json-schema-type-profilepathornull) | No | Where to write it. Left out, nothing is written; the app answers with the document itself. |  |


### Referenced types

#### Input JSON Schema type ProfileName

` string `

A settings profile's name: 1 to 64 characters, without control characters. Surrounding whitespace is trimmed away, so the name that is kept can be shorter.


#### Input JSON Schema type ProfilePathOrNull

` string \| null `

A file path: not blank, at most 4096 bytes. \`null\` is the same as leaving it out.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ProfileName": {
      "description": "A settings profile's name: 1 to 64 characters, without control characters. Surrounding whitespace is trimmed away, so the name that is kept can be shorter.",
      "type": "string"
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
  "description": "`settings.profile.export`: a profile's document, written to a file when one is given.",
  "properties": {
    "name": {
      "$ref": "#/$defs/ProfileName",
      "description": "The profile to export."
    },
    "path": {
      "$ref": "#/$defs/ProfilePathOrNull",
      "description": "Where to write it. Left out, nothing is written; the app answers with the document itself."
    }
  },
  "required": [
    "name"
  ],
  "title": "ProfileExportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`settings.profile.export\` returns: the name, and the path when one was given. The app answers with the \`profile\` document too, as its \`params\` text says.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The profile's name, with surrounding whitespace trimmed away. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` path ` | ` string \| null ` | No | The file it was written to, when a path was given. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `settings.profile.export` returns: the name, and the path when one was given. The app\nanswers with the `profile` document too, as its `params` text says.",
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
    },
    "path": {
      "description": "The file it was written to, when a path was given.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "name"
  ],
  "title": "ProfileExportResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name, path?: file → profile (a `solidcraft-profile/1` document), written to `path` when given; never opens a dialog
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "settings.profile.export",
  "label": "Export Settings Profile",
  "panel": "",
  "params": "name, path?: file → profile (a `solidcraft-profile/1` document), written to `path` when given; never opens a dialog",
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
| [0.57.0](../../0.57.0/commands/settings.profile.export.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/settings.profile.export.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/settings.profile.export.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/settings.profile.export.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/settings.profile.export.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/settings.profile.export.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/settings.profile.export.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/settings.profile.export.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/settings.profile.export.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/settings.profile.export.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/settings.profile.export.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
