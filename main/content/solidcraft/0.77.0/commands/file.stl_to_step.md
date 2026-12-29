{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "file.stl_to_step",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/file.stl_to_step.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/file.stl_to_step.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/file.stl_to_step.json)

## Input JSON Schema

Convert an STL file to a STEP file in a temporary design, leaving the open design unchanged.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` input ` | ` string ` | Yes | The STL file to convert: a \`.stl\` path (any case), not blank and fewer than 4096 UTF-8 bytes. | maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` output ` | ` string ` | Yes | The STEP file to write: a \`.step\` or \`.stp\` path (any case), not blank and fewer than 4096 UTF-8 bytes. | maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` tolerance ` | ` string \| null ` | No | How far the converted faces may lie from the mesh, as a length expression in text, not blank (\`"0.05 mm"\`). Default: 0.05 mm. | default: ` null `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` units ` | [` MeshUnits `](#input-json-schema-type-meshunits) \| ` null ` | No | The unit the STL's coordinates are in: \`mm\`, \`cm\`, \`m\`, \`in\` or \`ft\`, in any case. Default: mm. |  |


### Structure: ` units `

- ` anyOf 1 ` — [` MeshUnits `](#input-json-schema-type-meshunits)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type MeshUnits

` string `

\`mm\`, \`cm\`, \`m\`, \`in\` or \`ft\`, in any case. pattern: ` "^([mM][mM]\|[cC][mM]\|[mM]\|[iI][nN]\|[fF][tT])$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "MeshUnits": {
      "description": "`mm`, `cm`, `m`, `in` or `ft`, in any case.",
      "pattern": "^([mM][mM]|[cC][mM]|[mM]|[iI][nN]|[fF][tT])$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Convert an STL file to a STEP file in a temporary design, leaving the open design unchanged.",
  "properties": {
    "input": {
      "description": "The STL file to convert: a `.stl` path (any case), not blank and fewer than 4096 UTF-8 bytes.",
      "maxLength": 4095,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "output": {
      "description": "The STEP file to write: a `.step` or `.stp` path (any case), not blank and fewer than\n4096 UTF-8 bytes.",
      "maxLength": 4095,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "tolerance": {
      "default": null,
      "description": "How far the converted faces may lie from the mesh, as a length expression in text, not\nblank (`\"0.05 mm\"`). Default: 0.05 mm.",
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": [
        "string",
        "null"
      ]
    },
    "units": {
      "anyOf": [
        {
          "$ref": "#/$defs/MeshUnits"
        },
        {
          "type": "null"
        }
      ],
      "description": "The unit the STL's coordinates are in: `mm`, `cm`, `m`, `in` or `ft`, in any case.\nDefault: mm."
    }
  },
  "required": [
    "input",
    "output"
  ],
  "title": "StlToStepParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.stl\_to\_step\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | Its size in bytes. | minimum: ` 0 `; format: ` "uint" ` |
| ` converted_bodies ` | ` array ` of (` string `) | Yes | The mesh bodies converted, by name. |  |
| ` format ` | ` string ` | Yes | The format written: Step, StlBinary, ThreeMf or Obj (and for \`file.export\` and \`file.save\_mesh\` also StlAscii or ThreeMfTagged, and for \`file.export\` also Design, Glb, Usd and Rhino). |  |
| ` input ` | ` string ` | Yes | The STL file read, as given. |  |
| ` path ` | ` string ` | Yes | The file written. |  |
| ` ap242_edition ` | ` integer \| null ` | No | STEP with \`ap242\_edition\`: the edition the file declares. | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |
| ` files ` | ` array ` of (` string `) | No | OBJ only: every file written, the material library first and the mesh file last. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` modelled_threads ` | ` integer \| null ` | No | \`file.export\` with \`model\_threads\`: how many thread features were modelled in the copy the file is written from, those on bodies \`bodies\` leaves out included (a thread does not always record its body). | minimum: ` 0 `; format: ` "uint" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` pmi ` | [` PmiWritten `](#output-json-schema-type-pmiwritten) \| ` null ` | No | STEP with \`pmi: true\`: the semantic PMI written and what was not. |  |
| ` print_faces ` | ` array ` of (` string `) | No | With \`lay\_on\_print\_faces\` only: the bodies that were written laid on their print face. |  |
| ` skipped ` | ` array ` of (` string `) | No | Bodies that could not be meshed and were skipped in the export (#18780). |  |
| ` stamp ` | [` StampReport `](#output-json-schema-type-stampreport) \| ` null ` | No | STEP with \`stamp: true\`: the provenance stamp its header carries. |  |
| ` warnings ` | ` array ` of (` string `) | No | STL, OBJ and 3MF: a warning for each face the mesh path left short of its smallest angle or chord tolerance (and each edge whose sampling stopped off it), led by its body's name. With \`lay\_on\_print\_faces\`, also one for each body that has a print face but was written as it lies. |  |


### Structure: ` converted_bodies `

- ` Array item ` — ` string `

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
| ` not_written ` | ` array ` of (` string `) | No | Each datum, frame or dimension not written, with why, and one line with how many notes were left out (notes are not written to STEP). |  |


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
          "description": "Each datum, frame or dimension not written, with why, and one line with how many notes\nwere left out (notes are not written to STEP).",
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
  "description": "What `file.stl_to_step` returns.",
  "properties": {
    "ap242_edition": {
      "description": "STEP with `ap242_edition`: the edition the file declares.",
      "format": "uint8",
      "maximum": 255,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "bytes": {
      "description": "Its size in bytes.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "converted_bodies": {
      "description": "The mesh bodies converted, by name.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "input": {
      "description": "The STL file read, as given.",
      "type": "string"
    },
    "modelled_threads": {
      "description": "`file.export` with `model_threads`: how many thread features were modelled in the copy the\nfile is written from, those on bodies `bodies` leaves out included (a thread does not always\nrecord its body).",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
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
    "format",
    "input",
    "converted_bodies"
  ],
  "title": "StlToStepResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
input: STL (.stl) file path; output: STEP (.step or .stp) file path; units?: mm|cm|m|in|ft (default mm); tolerance?: length expression (default 0.05 mm); → {input, path, bytes, format, converted_bodies}: converts the STL in a temporary design, leaving the open design unchanged
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.stl_to_step",
  "label": "Convert STL to STEP",
  "panel": "",
  "params": "input: STL (.stl) file path; output: STEP (.step or .stp) file path; units?: mm|cm|m|in|ft (default mm); tolerance?: length expression (default 0.05 mm); → {input, path, bytes, format, converted_bodies}: converts the STL in a temporary design, leaving the open design unchanged",
  "ribbon": [],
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
| 0.77.0 (current) | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: introduced, output: introduced |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
