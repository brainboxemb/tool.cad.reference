{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "file.gpg_keys",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/file.gpg_keys.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/file.gpg_keys.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/file.gpg_keys.json)

## Input JSON Schema

\`file.gpg\_keys\` takes no parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`file.gpg_keys` takes no parameters.",
  "title": "GpgKeysParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

\`file.gpg\_keys\`'s reply: the GnuPG keys a save can sign with.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` available ` | ` boolean ` | Yes | Whether GnuPG was found on this computer. |  |
| ` keys ` | ` array ` of ([` GpgKeyInfo `](#output-json-schema-type-gpgkeyinfo)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` keys `

- ` Array item ` — [` GpgKeyInfo `](#output-json-schema-type-gpgkeyinfo)

### Referenced types

#### Output JSON Schema type GpgKeyInfo

` object `

One GnuPG secret key, as \`file.gpg\_keys\` lists it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fingerprint ` | ` string ` | Yes | The primary key's fingerprint, uppercase hex. |  |
| ` key_id ` | ` string ` | Yes | The primary key's long key id. |  |
| ` on_card ` | ` boolean ` | Yes | The secret key lives on an OpenPGP smartcard. |  |
| ` user_id ` | ` string ` | Yes | The primary user id. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "GpgKeyInfo": {
      "description": "One GnuPG secret key, as `file.gpg_keys` lists it.",
      "properties": {
        "fingerprint": {
          "description": "The primary key's fingerprint, uppercase hex.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "key_id": {
          "description": "The primary key's long key id.",
          "type": "string"
        },
        "on_card": {
          "description": "The secret key lives on an OpenPGP smartcard.",
          "type": "boolean"
        },
        "user_id": {
          "description": "The primary user id.",
          "type": "string"
        }
      },
      "required": [
        "fingerprint",
        "key_id",
        "user_id",
        "on_card"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "`file.gpg_keys`'s reply: the GnuPG keys a save can sign with.",
  "properties": {
    "available": {
      "description": "Whether GnuPG was found on this computer.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "keys": {
      "items": {
        "$ref": "#/$defs/GpgKeyInfo"
      },
      "type": "array"
    }
  },
  "required": [
    "available",
    "keys"
  ],
  "title": "GpgKeysResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ {available, keys: [{fingerprint, key_id, user_id, on_card}]}: the GnuPG secret keys a save can sign with (desktop only)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "shield",
  "id": "file.gpg_keys",
  "label": "Signing Keys",
  "panel": "",
  "params": "→ {available, keys: [{fingerprint, key_id, user_id, on_card}]}: the GnuPG secret keys a save can sign with (desktop only)",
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
| [0.57.0](../../0.57.0/commands/file.gpg_keys.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.gpg_keys.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/file.gpg_keys.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/file.gpg_keys.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.gpg_keys.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.gpg_keys.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.gpg_keys.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.gpg_keys.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/file.gpg_keys.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/file.gpg_keys.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/file.gpg_keys.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
