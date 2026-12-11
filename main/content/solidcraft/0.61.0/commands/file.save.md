{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "file.save",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/file.save.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/file.save.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/file.save.json)

## Input JSON Schema

Write the design to a file and make that file the design's own: the next \`file.save\` writes it again. With no \`path\`, the design's current file is written; a design that has none yet needs a \`path\`. A name that opens as another kind of file (\`.step\`, \`.stl\`, \`.dxf\` and the like) is refused: \`file.export\` writes those. Not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cache ` | ` boolean \| null ` | No | Keep the evaluated model in the file, so the design opens without rebuilding. Default: true. Plain json has no room for it. | default: ` null ` |
| ` cache_level ` | ` integer ` | No | How hard this save compresses the saved model (the evaluated bodies kept in a container): a whole number from 1 (fastest) to 9 (smallest). Default: 6. Only the size of the file and the time to save change; every release opens any level. The handler refuses a number outside the range. | minimum: ` 1 `; maximum: ` 9 ` |
| ` compression ` | ` string ` | No | fast or compact. Default: fast. The handler refuses any other word. | enum: ` ["fast", "compact"] ` |
| ` format ` | ` string ` | No | container (\`.sc\`) or json. Default: json for a path ending in \`.json\`, otherwise container. The handler refuses any other word. | enum: ` ["container", "json"] ` |
| ` linked_bodies ` | ` boolean \| null ` | No | Keep the bodies of linked designs (Insert Design) and linked STEP files (Insert STEP) in the file, with the mesh bodies a linked design brings. false: the file keeps each link without its bodies, and opening the design reads them from the linked files again; a container then has no saved model either. A link whose file cannot be read now keeps its bodies, and the reply's warnings name it. Default: as the design was last saved or opened; true for a new design. | default: ` null ` |
| ` overwrite ` | ` boolean \| null ` | No | Replace the design's file even though another program or computer changed it since it was opened or saved; without it that save is refused. Only matters when the path is the design's own file. Default: false. | default: ` null ` |
| ` path ` | ` string \| null ` | No | The design file to write. Default: the design's current file. A blank value counts as left out. | default: ` null ` |
| ` preview ` | ` boolean \| null ` | No | Keep the display meshes in the file. Default: false. | default: ` null ` |
| ` sign ` | ` boolean \| null ` | No | Sign the saved design with GnuPG, appending one record to its provenance. Default: false. Accepted only from the app's own Save (the user chose the key); a script or agent is refused. | default: ` null ` |
| ` signing_key ` | ` string \| null ` | No | The GnuPG key to sign with: a fingerprint or user id. Default, or a blank value: GnuPG's default signing key. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Write the design to a file and make that file the design's own: the next `file.save` writes\nit again. With no `path`, the design's current file is written; a design that has none yet\nneeds a `path`. A name that opens as another kind of file (`.step`, `.stl`, `.dxf` and the\nlike) is refused: `file.export` writes those. Not an undo step.",
  "properties": {
    "cache": {
      "default": null,
      "description": "Keep the evaluated model in the file, so the design opens without rebuilding. Default:\ntrue. Plain json has no room for it.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "cache_level": {
      "description": "How hard this save compresses the saved model (the evaluated bodies kept in a container):\na whole number from 1 (fastest) to 9 (smallest). Default: 6. Only the size of the file\nand the time to save change; every release opens any level. The handler refuses a\nnumber outside the range.",
      "maximum": 9,
      "minimum": 1,
      "type": "integer"
    },
    "compression": {
      "description": "fast or compact. Default: fast. The handler refuses any other word.",
      "enum": [
        "fast",
        "compact"
      ],
      "type": "string"
    },
    "format": {
      "description": "container (`.sc`) or json. Default: json for a path ending in `.json`, otherwise\ncontainer. The handler refuses any other word.",
      "enum": [
        "container",
        "json"
      ],
      "type": "string"
    },
    "linked_bodies": {
      "default": null,
      "description": "Keep the bodies of linked designs (Insert Design) and linked STEP files (Insert STEP) in\nthe file, with the mesh bodies a linked design brings. false: the file keeps each link\nwithout its bodies, and opening the design reads them from the linked files again; a\ncontainer then has no saved model either. A link whose file cannot be read now\nkeeps its bodies, and the reply's warnings name it. Default: as the design was last saved\nor opened; true for a new design.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "overwrite": {
      "default": null,
      "description": "Replace the design's file even though another program or computer changed it since it was\nopened or saved; without it that save is refused. Only matters when the path is the\ndesign's own file. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "path": {
      "default": null,
      "description": "The design file to write. Default: the design's current file. A blank value counts as\nleft out.",
      "type": [
        "string",
        "null"
      ]
    },
    "preview": {
      "default": null,
      "description": "Keep the display meshes in the file. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sign": {
      "default": null,
      "description": "Sign the saved design with GnuPG, appending one record to its provenance. Default: false.\nAccepted only from the app's own Save (the user chose the key); a script or agent is\nrefused.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "signing_key": {
      "description": "The GnuPG key to sign with: a fingerprint or user id. Default, or a blank value: GnuPG's\ndefault signing key.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "SaveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.save\` and \`file.save\_as\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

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


### Structure: ` not_kept `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` signature `

- ` anyOf 1 ` — [` SignedSave `](#output-json-schema-type-signedsave)
- ` anyOf 2 ` — ` null `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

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
  "title": "SaveResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path? (default: current file; a name that opens as another kind of file, such as .step, .stl or .dxf, is refused: file.export writes those); format?: container|json (default: json for .json, otherwise container); compression?: fast|compact (default: fast); cache_level?: 1..9 (how hard the saved model is compressed, for this save: 1 is fastest, 9 is smallest; default: the design's own level, the `cache_level` of document.metadata.set, else 6; a container only); cache?: bool (the evaluated model, so the design opens without rebuilding; default: true; left out, without waiting, while an imported file's check of its parts still runs); linked_bodies?: bool (the bodies of linked designs and linked STEP files, with a linked design's mesh bodies; false: the file keeps each link without its bodies, opening the design reads them from the linked files again, and a container has no saved model; a link whose file cannot be read now keeps its bodies and is named in warnings; default: as the design was last saved or opened, true for a new design); preview?: bool (saved display meshes, default: false); overwrite?: bool (replace the design's file even though another program or computer changed it since it was opened or saved; without it that save is refused); sign?: bool (the app's own Save only: sign the save with GnuPG, appending a provenance record; container only; a script or agent is refused); signing_key?: fingerprint or user id (default: GnuPG's default signing key) → signature: {method, fingerprint, user_id?} when signed
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "save",
  "id": "file.save",
  "label": "Save",
  "panel": "",
  "params": "path? (default: current file; a name that opens as another kind of file, such as .step, .stl or .dxf, is refused: file.export writes those); format?: container|json (default: json for .json, otherwise container); compression?: fast|compact (default: fast); cache_level?: 1..9 (how hard the saved model is compressed, for this save: 1 is fastest, 9 is smallest; default: the design's own level, the `cache_level` of document.metadata.set, else 6; a container only); cache?: bool (the evaluated model, so the design opens without rebuilding; default: true; left out, without waiting, while an imported file's check of its parts still runs); linked_bodies?: bool (the bodies of linked designs and linked STEP files, with a linked design's mesh bodies; false: the file keeps each link without its bodies, opening the design reads them from the linked files again, and a container has no saved model; a link whose file cannot be read now keeps its bodies and is named in warnings; default: as the design was last saved or opened, true for a new design); preview?: bool (saved display meshes, default: false); overwrite?: bool (replace the design's file even though another program or computer changed it since it was opened or saved; without it that save is refused); sign?: bool (the app's own Save only: sign the save with GnuPG, appending a provenance record; container only; a script or agent is refused); signing_key?: fingerprint or user id (default: GnuPG's default signing key) → signature: {method, fingerprint, user_id?} when signed",
  "shortcut": "Ctrl+S",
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
| [0.57.0](../../0.57.0/commands/file.save.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.save.md) | metadata changed | input: modified |
| [0.54.1](../../0.54.1/commands/file.save.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/file.save.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.save.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.save.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.save.md) | metadata changed | input: modified |
| [0.48.1](../../0.48.1/commands/file.save.md) | metadata changed | output: modified |
| [0.45.0](../../0.45.0/commands/file.save.md) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/file.save.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/file.save.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
