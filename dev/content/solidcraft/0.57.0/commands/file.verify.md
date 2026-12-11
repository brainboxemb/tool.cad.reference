{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "file.verify",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/file.verify.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/file.verify.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/file.verify.json)

## Input JSON Schema

\`file.verify\`'s parameters.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string \| null ` | No | The design file to verify. Default: the design's current file. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`file.verify`'s parameters.",
  "properties": {
    "path": {
      "default": null,
      "description": "The design file to verify. Default: the design's current file.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "VerifyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

\`file.verify\`'s reply: the path checked and what verification found.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes |  |  |
| ` records ` | ` array ` of ([` SignatureRecord `](#output-json-schema-type-signaturerecord)) | Yes | The records, oldest first; the last is the newest save. |  |
| ` status ` | ` string ` | Yes | \`unsigned\`, \`valid\`, \`not\_covered\`, \`invalid\` or \`unsupported\`. |  |
| ` truncated ` | ` boolean ` | Yes | Older records were dropped: the history is incomplete but the newest record names this file's first record. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | ` string \| null ` | No | Why the signature is invalid or unsupported. |  |


### Structure: ` records `

- ` Array item ` — [` SignatureRecord `](#output-json-schema-type-signaturerecord)

### Referenced types

#### Output JSON Schema type SignatureRecord

` object `

One signed save, as a signature check reports it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` covered ` | ` boolean ` | Yes | This record covers the file's current content. |  |
| ` format ` | ` string ` | Yes | The design format that save wrote. |  |
| ` key_id ` | ` string ` | Yes | The OpenPGP signing key's fingerprint, or the COSE key's SHA-256, in hex. |  |
| ` method ` | ` string ` | Yes | \`ed25519\` for a COSE record, \`openpgp\` for a GnuPG one. |  |
| ` author ` | ` string \| null ` | No | The name the signer wrote, if any. |  |
| ` created ` | ` integer \| null ` | No | The signer's clock, in Unix seconds, if it wrote one; not authenticated. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` user_id ` | ` string \| null ` | No | The OpenPGP key's primary user id. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SignatureRecord": {
      "description": "One signed save, as a signature check reports it.",
      "properties": {
        "author": {
          "description": "The name the signer wrote, if any.",
          "type": [
            "string",
            "null"
          ]
        },
        "covered": {
          "description": "This record covers the file's current content.",
          "type": "boolean"
        },
        "created": {
          "description": "The signer's clock, in Unix seconds, if it wrote one; not authenticated.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "format": {
          "description": "The design format that save wrote.",
          "type": "string"
        },
        "key_id": {
          "description": "The OpenPGP signing key's fingerprint, or the COSE key's SHA-256, in hex.",
          "type": "string"
        },
        "method": {
          "description": "`ed25519` for a COSE record, `openpgp` for a GnuPG one.",
          "type": "string"
        },
        "user_id": {
          "description": "The OpenPGP key's primary user id.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "method",
        "key_id",
        "format",
        "covered"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "`file.verify`'s reply: the path checked and what verification found.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "path": {
      "type": "string"
    },
    "reason": {
      "description": "Why the signature is invalid or unsupported.",
      "type": [
        "string",
        "null"
      ]
    },
    "records": {
      "description": "The records, oldest first; the last is the newest save.",
      "items": {
        "$ref": "#/$defs/SignatureRecord"
      },
      "type": "array"
    },
    "status": {
      "description": "`unsigned`, `valid`, `not_covered`, `invalid` or `unsupported`.",
      "type": "string"
    },
    "truncated": {
      "description": "Older records were dropped: the history is incomplete but the newest record names this\nfile's first record.",
      "type": "boolean"
    }
  },
  "required": [
    "path",
    "status",
    "truncated",
    "records"
  ],
  "title": "VerifyResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path? (default: the design's current file) → {path, status, reason?, truncated, records: [{method, key_id, user_id?, author?, created?, format, covered}]}: status is unsigned, valid, not_covered (signed earlier, saved since without a key), invalid or unsupported
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "shield",
  "id": "file.verify",
  "label": "Verify Signature",
  "panel": "",
  "params": "path? (default: the design's current file) → {path, status, reason?, truncated, records: [{method, key_id, user_id?, author?, created?, format, covered}]}: status is unsigned, valid, not_covered (signed earlier, saved since without a key), invalid or unsupported",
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
| [0.61.0](../../0.61.0/commands/file.verify.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.verify.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/file.verify.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/file.verify.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.verify.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.verify.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.verify.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.verify.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/file.verify.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/file.verify.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/file.verify.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
