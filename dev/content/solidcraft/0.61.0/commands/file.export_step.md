{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "file.export_step",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/file.export_step.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/file.export_step.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/file.export_step.json)

## Input JSON Schema

Export bodies as a STEP file. With no \`bodies\`, a design with components exports as a STEP assembly, otherwise its bodies as placed. The file is STEP whatever the path's extension.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The file to write. |  |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to export, by name. Default: every body. |  |
| ` face_names ` | ` object ` | No | Per-export names by placed body and persistent face reference. Each name can appear on several faces. | default: ` {} ` |
| ` pmi ` | ` boolean \| null ` | No | Write the model annotations' datums, geometric tolerances and dimensions as AP242 semantic PMI on the faces and edges they control (a flat export: an assembly needs \`bodies\`). What can't be written yet is listed in the reply's \`pmi.not\_written\`. Default: false, no PMI. | default: ` null ` |
| ` stamp ` | ` boolean \| null ` | No | Add the design's provenance stamp to the header's FILE\_DESCRIPTION, for \`file.verify\_export\`. Default: false, the header as before. | default: ` null ` |


### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Export bodies as a STEP file. With no `bodies`, a design with components exports as a STEP\nassembly, otherwise its bodies as placed. The file is STEP whatever the path's extension.",
  "properties": {
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to export, by name. Default: every body."
    },
    "face_names": {
      "additionalProperties": {
        "additionalProperties": {
          "type": "string"
        },
        "type": "object"
      },
      "default": {},
      "description": "Per-export names by placed body and persistent face reference. Each name can appear on several faces.",
      "type": "object"
    },
    "path": {
      "description": "The file to write.",
      "type": "string"
    },
    "pmi": {
      "default": null,
      "description": "Write the model annotations' datums, geometric tolerances and dimensions as AP242 semantic\nPMI on the faces and edges they control (a flat export: an assembly needs `bodies`). What can't be written yet is\nlisted in the reply's `pmi.not_written`. Default: false, no PMI.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "stamp": {
      "default": null,
      "description": "Add the design's provenance stamp to the header's FILE_DESCRIPTION, for\n`file.verify_export`. Default: false, the header as before.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "path"
  ],
  "title": "ExportStepParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.export\_step\`, \`file.export\_stl\`, \`file.export\_3mf\` and \`file.export\_obj\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | Its size in bytes. | minimum: ` 0 `; format: ` "uint" ` |
| ` format ` | ` string ` | Yes | The format written: Step, StlBinary, ThreeMf or Obj (and for \`file.export\` and \`file.save\_mesh\` also StlAscii or ThreeMfTagged, and for \`file.export\` also Design, Glb, Usd and Rhino). |  |
| ` path ` | ` string ` | Yes | The file written. |  |
| ` files ` | ` array ` of (` string `) | No | OBJ only: every file written, the material library first and the mesh file last. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` pmi ` | [` PmiWritten `](#output-json-schema-type-pmiwritten) \| ` null ` | No | STEP with \`pmi: true\`: the semantic PMI written and what was not. |  |
| ` print_faces ` | ` array ` of (` string `) | No | With \`lay\_on\_print\_faces\` only: the bodies that were written laid on their print face. |  |
| ` skipped ` | ` array ` of (` string `) | No | Bodies that could not be meshed and were skipped in the export (#18780). |  |
| ` stamp ` | [` StampReport `](#output-json-schema-type-stampreport) \| ` null ` | No | STEP with \`stamp: true\`: the provenance stamp its header carries. |  |
| ` warnings ` | ` array ` of (` string `) | No | STL, OBJ and 3MF: a warning for each face the mesh path left short of its smallest angle or chord tolerance (and each edge whose sampling stopped off it), led by its body's name. With \`lay\_on\_print\_faces\`, also one for each body that has a print face but was written as it lies. |  |


### Structure: ` files `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` pmi `

- ` anyOf 1 ` — [` PmiWritten `](#output-json-schema-type-pmiwritten)
- ` anyOf 2 ` — ` null `

### Structure: ` print_faces `

- ` Array item ` — ` string `

### Structure: ` skipped `

- ` Array item ` — ` string `

### Structure: ` stamp `

- ` anyOf 1 ` — [` StampReport `](#output-json-schema-type-stampreport)
- ` anyOf 2 ` — ` null `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type PmiWritten

` object `

What \`file.export\_step\` with \`pmi: true\` wrote as semantic PMI.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` datums ` | ` integer ` | Yes | Datums written, each with its datum feature. | minimum: ` 0 `; format: ` "uint" ` |
| ` dimensions ` | ` integer ` | Yes | Dimensions written, with their ± tolerances. | minimum: ` 0 `; format: ` "uint" ` |
| ` tolerances ` | ` integer ` | Yes | Geometric tolerances written. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` not_written ` | ` array ` of (` string `) | No | Each datum, frame or dimension not written, with why. |  |


#### Output JSON Schema type StampReport

` object `

What a provenance stamp says, as an export carries it. Digests are SHA-256 in lowercase hex.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` design ` | ` string ` | Yes | The design's name. |  |
| ` design_hash ` | ` string ` | Yes | The design's content fingerprint: SHA-256 of its document and every authoritative part, the content a signature binds (caches, previews and signatures left out). |  |
| ` version ` | ` string ` | Yes | The SolidCraft version that wrote the export. |  |
| ` drawing ` | ` string \| null ` | No | The drawing the export shows (drawing exports only). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` line ` | ` string \| null ` | No | The line drawn on the sheet (drawing exports only). It names the signer by name and the last 8 hex digits of its key's fingerprint, never the user id's email address. |  |
| ` provenance_head ` | ` string \| null ` | No | The SHA-256 of the newest record of the design's provenance chain, when it had one. |  |
| ` revision ` | ` string \| null ` | No | The drawing's newest revision when it was exported. |  |
| ` signer ` | ` string \| null ` | No | Who signed exactly the content exported: an OpenPGP user id, or a key's short id. |  |
| ` signer_fingerprint ` | ` string \| null ` | No | That signer's key fingerprint. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "PmiWritten": {
      "description": "What `file.export_step` with `pmi: true` wrote as semantic PMI.",
      "properties": {
        "datums": {
          "description": "Datums written, each with its datum feature.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "dimensions": {
          "description": "Dimensions written, with their ± tolerances.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "not_written": {
          "description": "Each datum, frame or dimension not written, with why.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "tolerances": {
          "description": "Geometric tolerances written.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "datums",
        "tolerances",
        "dimensions"
      ],
      "type": "object"
    },
    "StampReport": {
      "description": "What a provenance stamp says, as an export carries it. Digests are SHA-256 in lowercase hex.",
      "properties": {
        "design": {
          "description": "The design's name.",
          "type": "string"
        },
        "design_hash": {
          "description": "The design's content fingerprint: SHA-256 of its document and every authoritative part,\nthe content a signature binds (caches, previews and signatures left out).",
          "type": "string"
        },
        "drawing": {
          "description": "The drawing the export shows (drawing exports only).",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "line": {
          "description": "The line drawn on the sheet (drawing exports only). It names the signer by name and the\nlast 8 hex digits of its key's fingerprint, never the user id's email address.",
          "type": [
            "string",
            "null"
          ]
        },
        "provenance_head": {
          "description": "The SHA-256 of the newest record of the design's provenance chain, when it had one.",
          "type": [
            "string",
            "null"
          ]
        },
        "revision": {
          "description": "The drawing's newest revision when it was exported.",
          "type": [
            "string",
            "null"
          ]
        },
        "signer": {
          "description": "Who signed exactly the content exported: an OpenPGP user id, or a key's short id.",
          "type": [
            "string",
            "null"
          ]
        },
        "signer_fingerprint": {
          "description": "That signer's key fingerprint.",
          "type": [
            "string",
            "null"
          ]
        },
        "version": {
          "description": "The SolidCraft version that wrote the export.",
          "type": "string"
        }
      },
      "required": [
        "design",
        "design_hash",
        "version"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.export_step`, `file.export_stl`, `file.export_3mf` and `file.export_obj` return.",
  "properties": {
    "bytes": {
      "description": "Its size in bytes.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "files": {
      "description": "OBJ only: every file written, the material library first and the mesh file last.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "description": "The format written: Step, StlBinary, ThreeMf or Obj (and for `file.export` and\n`file.save_mesh` also StlAscii or ThreeMfTagged, and for `file.export` also Design, Glb, Usd\nand Rhino).",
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
      "description": "The file written.",
      "type": "string"
    },
    "pmi": {
      "anyOf": [
        {
          "$ref": "#/$defs/PmiWritten"
        },
        {
          "type": "null"
        }
      ],
      "description": "STEP with `pmi: true`: the semantic PMI written and what was not."
    },
    "print_faces": {
      "description": "With `lay_on_print_faces` only: the bodies that were written laid on their print face.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "skipped": {
      "description": "Bodies that could not be meshed and were skipped in the export (#18780).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "stamp": {
      "anyOf": [
        {
          "$ref": "#/$defs/StampReport"
        },
        {
          "type": "null"
        }
      ],
      "description": "STEP with `stamp: true`: the provenance stamp its header carries."
    },
    "warnings": {
      "description": "STL, OBJ and 3MF: a warning for each face the mesh path left short of its smallest angle\nor chord tolerance (and each edge whose sampling stopped off it), led by its body's name.\nWith `lay_on_print_faces`, also one for each body that has a print face but was written\nas it lies.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "path",
    "bytes",
    "format"
  ],
  "title": "ExportResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path; bodies?: [names] (default: every body; a design with components then exports as a STEP assembly); face_names?: {body: {persistent_face_name: export_name}}; stamp?: bool (default false: the header as before; true: the design's provenance stamp as extra FILE_DESCRIPTION strings, solidcraft:design-hash=<hex> and the like, for file.verify_export, and stamp in the reply); for an assembly, list the placed bodies for flat export → {path, bytes, format, warnings?, skipped?}: STEP, whatever the path's extension
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export_step",
  "label": "Export STEP",
  "panel": "",
  "params": "path; bodies?: [names] (default: every body; a design with components then exports as a STEP assembly); face_names?: {body: {persistent_face_name: export_name}}; stamp?: bool (default false: the header as before; true: the design's provenance stamp as extra FILE_DESCRIPTION strings, solidcraft:design-hash=<hex> and the like, for file.verify_export, and stamp in the reply); for an assembly, list the placed bodies for flat export → {path, bytes, format, warnings?, skipped?}: STEP, whatever the path's extension",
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
| 0.61.0 (current) | unchanged | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/file.export_step.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.export_step.md) | metadata changed | input: modified, output: modified |
| [0.54.1](../../0.54.1/commands/file.export_step.md) | metadata changed | input: modified |
| [0.53.0](../../0.53.0/commands/file.export_step.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.export_step.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.export_step.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.export_step.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.export_step.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/file.export_step.md) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/file.export_step.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/file.export_step.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
