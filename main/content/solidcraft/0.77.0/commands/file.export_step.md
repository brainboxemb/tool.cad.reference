{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "file.export_step",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/file.export_step.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/file.export_step.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/file.export_step.json)

## Input JSON Schema

Export bodies as a STEP file. By default a design with components exports as an assembly, with \`bodies\` only of the components those are in, and a design without as one product. The file is STEP whatever the path's extension; \`.stpx\`, STEP written as XML, is refused.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The file to write. |  |
| ` ap242_edition ` | [` StepEditionParam `](#input-json-schema-type-stepeditionparam) \| ` null ` | No | The edition of AP242 the file declares, for a receiver that asks for a later one. The model and PMI records are the same in each. Default: 1. |  |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to export, by name. Default: every body. |  |
| ` face_names ` | ` object ` | No | Per-export names by placed body and persistent face reference. Each name can appear on several faces. | default: ` {} ` |
| ` instance_suffix ` | ` boolean \| null ` | No | Keep the \`:1\`, \`:2\`, ... occurrence index suffix on exported STEP assembly occurrence names. \`false\` strips the trailing \`:n\` suffix to preserve clean base names (#31153). Default: true. | default: ` null ` |
| ` named_selections ` | ` boolean \| null ` | No | Use the names of saved face-only selections as STEP face names in a flat export. Default: false. A face cannot have two different names. | default: ` null ` |
| ` persistent_face_names ` | ` boolean \| null ` | No | Name every exported face that \`face\_names\` leaves out by its persistent name, the one \`model.faces\` lists. Default: false. | default: ` null ` |
| ` pmi ` | ` boolean \| null ` | No | Write the model annotations' datums, geometric tolerances and dimensions, and the sketch dimensions that have a tolerance or are exact, as AP242 semantic PMI on the faces and edges they control (a flat export: an assembly needs \`bodies\`). What can't be written yet is listed in the reply's \`pmi.not\_written\`. Default: false, no PMI. | default: ` null ` |
| ` sketch_curves ` | [` SketchCurvesParam `](#input-json-schema-type-sketchcurvesparam) \| ` null ` | No | The curves of sketches to write beside the bodies: true for every sketch the view shows, or the sketches by name or id, hidden ones too. Each sketch is one named set of curves at its place in the assembly; lines, arcs, circles, ellipses and splines are exact, and the reply's \`warnings\` name each curve that is not. Construction curves and points are left out. A design without bodies exports with it. Default: false, no curves. |  |
| ` stamp ` | ` boolean \| null ` | No | Add the design's provenance stamp to the header's FILE\_DESCRIPTION, for \`file.verify\_export\`. Default: false, the header as before. | default: ` null ` |
| ` structure ` | [` StepStructureParam `](#input-json-schema-type-stepstructureparam) \| ` null ` | No | \`products\` writes each placed body as a separate product named after it under one assembly. \`component\` exports the only top-level occurrence as the root. It must have no rotation or translation, the design must have no root bodies, no bodies may be selected, and with \`visible\_only\` no body may be hidden. Face names, named selections and PMI need a flat export, so omit them with either choice. \`instance\_suffix: false\` is refused with \`products\`. |  |
| ` visible_only ` | ` boolean \| null ` | No | True writes only the bodies the view shows, leaving hidden bodies out. Refused with a non-empty \`bodies\`, and when no body is visible. Default: false, every body. | default: ` null ` |


### Structure: ` ap242_edition `

- ` anyOf 1 ` — [` StepEditionParam `](#input-json-schema-type-stepeditionparam)
- ` anyOf 2 ` — ` null `

### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch_curves `

- ` anyOf 1 ` — [` SketchCurvesParam `](#input-json-schema-type-sketchcurvesparam)
- ` anyOf 2 ` — ` null `

### Structure: ` structure `

- ` anyOf 1 ` — [` StepStructureParam `](#input-json-schema-type-stepstructureparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchCurvesParam

` boolean ` \| ` string ` \| ` array ` of (` string ` \| ` integer `)

True for the sketches the view shows, the name of one sketch, or a list of names and ids. In the list a number is an id; a string is an exact name, then an id.

- ` anyOf 1 ` — ` boolean `
- ` anyOf 2 ` — ` string `
- ` anyOf 3 ` — ` array ` of (` string ` \| ` integer `): maxItems: ` 10000 `
    - ` Array item ` — ` string ` \| ` integer `
        - ` anyOf 1 ` — ` string `
        - ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type StepEditionParam

` integer `

1 (ISO 10303-242:2014, the default), 3 (2022) or 4 (2025); enum: ` [1, 3, 4] `


#### Input JSON Schema type StepStructureParam

` "component" ` \| ` "products" `

How to group the bodies of a STEP export.

- ` oneOf 1 ` — ` "component" `: Use the sole, untransformed top-level occurrence as the root, keeping its assembly tree.
- ` oneOf 2 ` — ` "products" `: One product per placed body under a single assembly.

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
    "SketchCurvesParam": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "type": "string"
        },
        {
          "items": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "minimum": 0,
                "type": "integer"
              }
            ]
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "True for the sketches the view shows, the name of one sketch, or a list of names and ids. In the list a number is an id; a string is an exact name, then an id."
    },
    "StepEditionParam": {
      "description": "1 (ISO 10303-242:2014, the default), 3 (2022) or 4 (2025)",
      "enum": [
        1,
        3,
        4
      ],
      "type": "integer"
    },
    "StepStructureParam": {
      "description": "How to group the bodies of a STEP export.",
      "oneOf": [
        {
          "const": "component",
          "description": "Use the sole, untransformed top-level occurrence as the root, keeping its assembly tree.",
          "type": "string"
        },
        {
          "const": "products",
          "description": "One product per placed body under a single assembly.",
          "type": "string"
        }
      ]
    },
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
  "description": "Export bodies as a STEP file. By default a design with components exports as an assembly, with\n`bodies` only of the components those are in, and a design without as one product. The file is\nSTEP whatever the path's extension; `.stpx`, STEP written as XML, is refused.",
  "properties": {
    "ap242_edition": {
      "anyOf": [
        {
          "$ref": "#/$defs/StepEditionParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "The edition of AP242 the file declares, for a receiver that asks for a later one. The model\nand PMI records are the same in each. Default: 1."
    },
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
    "instance_suffix": {
      "default": null,
      "description": "Keep the `:1`, `:2`, ... occurrence index suffix on exported STEP assembly occurrence names.\n`false` strips the trailing `:n` suffix to preserve clean base names (#31153). Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "named_selections": {
      "default": null,
      "description": "Use the names of saved face-only selections as STEP face names in a flat export.\nDefault: false. A face cannot have two different names.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "path": {
      "description": "The file to write.",
      "type": "string"
    },
    "persistent_face_names": {
      "default": null,
      "description": "Name every exported face that `face_names` leaves out by its persistent name, the one\n`model.faces` lists. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "pmi": {
      "default": null,
      "description": "Write the model annotations' datums, geometric tolerances and dimensions, and the sketch\ndimensions that have a tolerance or are exact, as AP242 semantic PMI on the faces and edges\nthey control (a flat export: an assembly needs `bodies`). What can't be written yet is\nlisted in the reply's `pmi.not_written`. Default: false, no PMI.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sketch_curves": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchCurvesParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "The curves of sketches to write beside the bodies: true for every sketch the view shows, or\nthe sketches by name or id, hidden ones too. Each sketch is one named set of curves at its\nplace in the assembly; lines, arcs, circles, ellipses and splines are exact, and the reply's\n`warnings` name each curve that is not. Construction curves and points are left out. A\ndesign without bodies exports with it. Default: false, no curves."
    },
    "stamp": {
      "default": null,
      "description": "Add the design's provenance stamp to the header's FILE_DESCRIPTION, for\n`file.verify_export`. Default: false, the header as before.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "structure": {
      "anyOf": [
        {
          "$ref": "#/$defs/StepStructureParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "`products` writes each placed body as a separate product named after it under one assembly.\n`component` exports the only top-level occurrence as the root. It must have no rotation\nor translation, the design must have no root bodies, no bodies may be selected, and with\n`visible_only` no body may be hidden. Face names, named selections and PMI need a flat\nexport, so omit them with either choice.\n`instance_suffix: false` is refused with `products`."
    },
    "visible_only": {
      "default": null,
      "description": "True writes only the bodies the view shows, leaving hidden bodies out. Refused with a\nnon-empty `bodies`, and when no body is visible. Default: false, every body.",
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
  "description": "What `file.export_step`, `file.export_stl`, `file.export_3mf` and `file.export_obj` return.",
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
path; bodies?: [names] (default: every body; a design with components then exports as a STEP assembly); visible_only?: bool (default false: true writes only the bodies the view shows, leaving hidden bodies out, and a design with components keeps the components of the bodies shown, unless structure is products; refused with bodies, and when no body is visible); structure?: products (one product per placed body under one assembly, without instance_suffix: false) or component (use the sole top-level occurrence as the root, with no root bodies, translation, rotation, bodies selection or body hidden under visible_only); both omit face names, named selections and PMI; face_names?: {body: {persistent_face_name: export_name}}; persistent_face_names?: bool (default false; true: every face not in face_names is named by its persistent name, the one model.faces lists); named_selections?: bool (default false; true: use saved face-only selections as names and write a flat STEP file, refusing missing faces or conflicting names); for other named-face exports, a design with components and several bodies lists the placed bodies for flat export; stamp?: bool (default false: the header as before; true: the design's provenance stamp as extra FILE_DESCRIPTION strings, solidcraft:design-hash=<hex> and the like, for file.verify_export, and stamp in the reply); sketch_curves?: bool or [sketches by name or id] (default false: no curves; true: also the curves of every sketch the view shows, beside the given bodies only of sketches placed with them; named sketches are written shown or not; each sketch is one GEOMETRIC_CURVE_SET with its name at its place in the assembly, without construction curves and points, exact but for the curves that warnings name with their deviation; a design without bodies then exports too); instance_suffix?: bool (default true: keep :1, :2 occurrence index suffixes in STEP assembly exports; false: omit the :n suffix to preserve clean base names); ap242_edition?: 1|3|4 (default 1: the edition of AP242 the file declares, for a receiver that asks for Edition 3 or 4; the model and PMI records are the same) → {path, bytes, format, ap242_edition?, warnings?, skipped?}: STEP, whatever the path's extension, but .stpx is refused: it names STEP as XML, which is not written
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export_step",
  "label": "Export STEP",
  "panel": "",
  "params": "path; bodies?: [names] (default: every body; a design with components then exports as a STEP assembly); visible_only?: bool (default false: true writes only the bodies the view shows, leaving hidden bodies out, and a design with components keeps the components of the bodies shown, unless structure is products; refused with bodies, and when no body is visible); structure?: products (one product per placed body under one assembly, without instance_suffix: false) or component (use the sole top-level occurrence as the root, with no root bodies, translation, rotation, bodies selection or body hidden under visible_only); both omit face names, named selections and PMI; face_names?: {body: {persistent_face_name: export_name}}; persistent_face_names?: bool (default false; true: every face not in face_names is named by its persistent name, the one model.faces lists); named_selections?: bool (default false; true: use saved face-only selections as names and write a flat STEP file, refusing missing faces or conflicting names); for other named-face exports, a design with components and several bodies lists the placed bodies for flat export; stamp?: bool (default false: the header as before; true: the design's provenance stamp as extra FILE_DESCRIPTION strings, solidcraft:design-hash=<hex> and the like, for file.verify_export, and stamp in the reply); sketch_curves?: bool or [sketches by name or id] (default false: no curves; true: also the curves of every sketch the view shows, beside the given bodies only of sketches placed with them; named sketches are written shown or not; each sketch is one GEOMETRIC_CURVE_SET with its name at its place in the assembly, without construction curves and points, exact but for the curves that warnings name with their deviation; a design without bodies then exports too); instance_suffix?: bool (default true: keep :1, :2 occurrence index suffixes in STEP assembly exports; false: omit the :n suffix to preserve clean base names); ap242_edition?: 1|3|4 (default 1: the edition of AP242 the file declares, for a receiver that asks for Edition 3 or 4; the model and PMI records are the same) → {path, bytes, format, ap242_edition?, warnings?, skipped?}: STEP, whatever the path's extension, but .stpx is refused: it names STEP as XML, which is not written",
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
| 0.76.0 | metadata changed | input: modified |
| 0.75.0 | metadata changed | input: modified |
| 0.74.0 | metadata changed | input: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | input: modified, output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | metadata changed | input: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
