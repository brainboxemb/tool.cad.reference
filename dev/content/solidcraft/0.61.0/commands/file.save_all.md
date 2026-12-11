{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "file.save_all",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/file.save_all.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/file.save_all.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/file.save_all.json)

## Input JSON Schema

Save every open design that has unsaved changes and a writable file.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Save every open design that has unsaved changes and a writable file.",
  "title": "SaveAllParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.save\_all\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` saved ` | ` array ` of ([` SaveResult `](#output-json-schema-type-saveresult)) | Yes | Files written, in tab order. |  |
| ` saved_count ` | ` integer ` | Yes | Number of designs saved. | minimum: ` 0 `; format: ` "uint" ` |
| ` skipped_count ` | ` integer ` | Yes | Number of dirty designs skipped. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` skipped ` | ` array ` of ([` SaveAllSkipped `](#output-json-schema-type-saveallskipped)) | No | Dirty tabs that were skipped without writing. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` saved `

- ` Array item ` — [` SaveResult `](#output-json-schema-type-saveresult)

### Structure: ` skipped `

- ` Array item ` — [` SaveAllSkipped `](#output-json-schema-type-saveallskipped)

### Referenced types

#### Output JSON Schema type SaveAllSkipped

` object `

A dirty open design skipped by \`file.save\_all\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document_id ` | ` string ` | Yes | The design's id (\`document\_id\`). |  |
| ` name ` | ` string ` | Yes | The design's name. |  |
| ` reason ` | ` string ` | Yes | Why it was not saved: \`untitled\`, \`read\_only\`, \`changed\_on\_disk\`, \`active\_form\`, \`uncaptured\_position\`, \`outside\_allowed\_paths\`, \`refreshing\`, \`busy\`, or \`error\`. |  |
| ` error ` | ` string \| null ` | No | Error detail when \`reason\` is \`error\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` path ` | ` string \| null ` | No | The design's file path, when it has one within the caller's allowed folders. |  |


#### Output JSON Schema type SaveResult

` object `

What \`file.save\` and \`file.save\_as\` return.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | Its size in bytes. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes | The design's name once saved (a design with no name of its own takes the file's). |  |
| ` path ` | ` string ` | Yes | The file written. |  |
| ` cache_not_saved ` | ` string \| null ` | No | A requested model cache was omitted and the next open will rebuild the design (#18815). Absent when the cache was included, disabled, or the format does not support it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` kept_format ` | ` string \| null ` | No | A file a newer SolidCraft saved: the format number it keeps. |  |
| ` link_warning ` | ` string \| null ` | No | Saving to a new file: the component link check stopped at a link graph limit, as opening the file will say. Also the last of \`warnings\`. |  |
| ` not_kept ` | ` array \| null ` | No | A newer file: what could not be kept, one item each, when something could not. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` signature ` | [` SignedSave `](#output-json-schema-type-signedsave) \| ` null ` | No | With \`sign: true\`: who signed the file that was written. |  |
| ` warnings ` | ` array \| null ` | No | Save notices shown in the desktop app, including an omitted model cache. |  |


#### Output JSON Schema type SignedSave

` object `

What a signed save put in the file.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fingerprint ` | ` string ` | Yes | The fingerprint of the (sub)key that signed, uppercase hex. |  |
| ` method ` | ` string ` | Yes | The signature scheme: \`gpg\` for an OpenPGP record made by GnuPG. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` user_id ` | ` string \| null ` | No | The primary user id of the signing key. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SaveAllSkipped": {
      "description": "A dirty open design skipped by `file.save_all`.",
      "properties": {
        "document_id": {
          "description": "The design's id (`document_id`).",
          "type": "string"
        },
        "error": {
          "description": "Error detail when `reason` is `error`.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The design's name.",
          "type": "string"
        },
        "path": {
          "description": "The design's file path, when it has one within the caller's allowed folders.",
          "type": [
            "string",
            "null"
          ]
        },
        "reason": {
          "description": "Why it was not saved: `untitled`, `read_only`, `changed_on_disk`, `active_form`,\n`uncaptured_position`, `outside_allowed_paths`, `refreshing`, `busy`, or `error`.",
          "type": "string"
        }
      },
      "required": [
        "document_id",
        "name",
        "reason"
      ],
      "type": "object"
    },
    "SaveResult": {
      "description": "What `file.save` and `file.save_as` return.",
      "properties": {
        "bytes": {
          "description": "Its size in bytes.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "cache_not_saved": {
          "description": "A requested model cache was omitted and the next open will rebuild the design (#18815).\nAbsent when the cache was included, disabled, or the format does not support it.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kept_format": {
          "description": "A file a newer SolidCraft saved: the format number it keeps.",
          "type": [
            "string",
            "null"
          ]
        },
        "link_warning": {
          "description": "Saving to a new file: the component link check stopped at a link graph limit, as opening\nthe file will say. Also the last of `warnings`.",
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "description": "The design's name once saved (a design with no name of its own takes the file's).",
          "type": "string"
        },
        "not_kept": {
          "description": "A newer file: what could not be kept, one item each, when something could not.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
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
          "description": "The file written.",
          "type": "string"
        },
        "signature": {
          "anyOf": [
            {
              "$ref": "#/$defs/SignedSave"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `sign: true`: who signed the file that was written."
        },
        "warnings": {
          "description": "Save notices shown in the desktop app, including an omitted model cache.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "path",
        "bytes",
        "name"
      ],
      "type": "object"
    },
    "SignedSave": {
      "description": "What a signed save put in the file.",
      "properties": {
        "fingerprint": {
          "description": "The fingerprint of the (sub)key that signed, uppercase hex.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "method": {
          "description": "The signature scheme: `gpg` for an OpenPGP record made by GnuPG.",
          "type": "string"
        },
        "user_id": {
          "description": "The primary user id of the signing key.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "method",
        "fingerprint"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.save_all` returns.",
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
    },
    "saved": {
      "description": "Files written, in tab order.",
      "items": {
        "$ref": "#/$defs/SaveResult"
      },
      "type": "array"
    },
    "saved_count": {
      "description": "Number of designs saved.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "skipped": {
      "description": "Dirty tabs that were skipped without writing.",
      "items": {
        "$ref": "#/$defs/SaveAllSkipped"
      },
      "type": "array"
    },
    "skipped_count": {
      "description": "Number of dirty designs skipped.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "saved",
    "saved_count",
    "skipped_count"
  ],
  "title": "SaveAllResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → {saved, skipped, saved_count, skipped_count}: saves every open design tab that has unsaved changes and a writable file path, without prompting for untitled tabs or overwriting read-only or externally changed files; clean tabs are ignored and ineligible dirty tabs are reported in `skipped`
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "save",
  "id": "file.save_all",
  "label": "Save All",
  "panel": "",
  "params": "no parameters → {saved, skipped, saved_count, skipped_count}: saves every open design tab that has unsaved changes and a writable file path, without prompting for untitled tabs or overwriting read-only or externally changed files; clean tabs are ignored and ineligible dirty tabs are reported in `skipped`",
  "shortcut": "Ctrl+Alt+S",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/file.save_all.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.save_all.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
