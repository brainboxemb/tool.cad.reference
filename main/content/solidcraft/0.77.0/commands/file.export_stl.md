{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "file.export_stl",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/file.export_stl.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/file.export_stl.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/file.export_stl.json)

## Input JSON Schema

Export bodies as a binary STL file (\`file.export\_stl\`), whatever the path's extension.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The file to write. |  |
| ` ascii ` | ` boolean \| null ` | No | True writes ASCII STL instead of binary. Default: false. | default: ` null ` |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to export, by name. Default: every body. |  |
| ` chord ` | ` number \| null ` | No | Instead of \`quality\`: one chord tolerance for every body, in mm, from 0.001 to 1000 (the farthest a facet may stand off a curved face; coarser gives fewer triangles). Refused with \`quality\`. Default: none, \`quality\` decides. | default: ` null `; minimum: ` 0.001 `; maximum: ` 1000.0 ` |
| ` curved_faces ` | [` CurvedFacesParam `](#input-json-schema-type-curvedfacesparam) \| ` null ` | No | How the curved faces are meshed: shaped (refined to the chord, then shaped to a smallest angle of 25 degrees) or chord (refined to the chord alone; far fewer triangles on narrow or long faces, within the chord asked). Default: shaped. |  |
| ` flat_faces ` | [` FlatFacesParam `](#input-json-schema-type-flatfacesparam) \| ` null ` | No | How the faces on a plane are meshed: shaped (as every curved face) or compact (from the face's boundary alone; a box is 12 triangles). Default: shaped. |  |
| ` lay_on_print_faces ` | ` boolean \| null ` | No | True writes each body with a print face (\`body.print\_face\`) laid on it, as a slicer export lays it: turned so the face points down at Z = 0, its centre of mass over the origin. Each body is laid on its own, so several land on the origin together. Default: false, every body as it lies in the design. | default: ` null ` |
| ` quality ` | [` MeshQualityParam `](#input-json-schema-type-meshqualityparam) \| ` null ` | No | How closely the mesh follows curved faces. Default: standard. |  |
| ` solids ` | [` SolidsParam `](#input-json-schema-type-solidsparam) \| ` null ` | No | \`body\` (the default) writes one solid for the file; \`face\` writes one \`solid \<name\>\` block for each B-rep face, named by the face's persistent name, for CFD meshers (docs/formats/stl-face-solids.md). \`face\` needs \`ascii: true\`. |  |
| ` visible_only ` | ` boolean \| null ` | No | True writes only the bodies the view shows, leaving hidden bodies out. Refused with a non-empty \`bodies\`, and when no body is visible. Default: false, every body. | default: ` null ` |


### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` curved_faces `

- ` anyOf 1 ` — [` CurvedFacesParam `](#input-json-schema-type-curvedfacesparam)
- ` anyOf 2 ` — ` null `

### Structure: ` flat_faces `

- ` anyOf 1 ` — [` FlatFacesParam `](#input-json-schema-type-flatfacesparam)
- ` anyOf 2 ` — ` null `

### Structure: ` quality `

- ` anyOf 1 ` — [` MeshQualityParam `](#input-json-schema-type-meshqualityparam)
- ` anyOf 2 ` — ` null `

### Structure: ` solids `

- ` anyOf 1 ` — [` SolidsParam `](#input-json-schema-type-solidsparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type CurvedFacesParam

` "shaped" ` \| ` "chord" `

How a mesh export meshes the faces that do not lie on a plane (#25950).

- ` oneOf 1 ` — ` "shaped" `: Points a set side apart, refined to the chord, then shaped to a smallest angle of 25 degrees.
- ` oneOf 2 ` — ` "chord" `: Refined to the chord and the side alone, with no shaping to an angle: within the chord asked of the surface, in far fewer triangles on a narrow or long face (a 0.75 mm sheet 900 mm long, bent 60 degrees: 934 instead of 4,714). For 3D printing, where the count matters more than the triangles' shape.

#### Input JSON Schema type FlatFacesParam

` "shaped" ` \| ` "compact" `

How a mesh export meshes the faces that lie on a plane (#24520).

- ` oneOf 1 ` — ` "shaped" `: As every curved face: points a set side apart, shaped to a smallest angle of 25 degrees.
- ` oneOf 2 ` — ` "compact" `: From the face's boundary alone, as few triangles as it allows: a box is 12. Curved faces are meshed as \`curved\_faces\` says, and the mesh stays closed.

#### Input JSON Schema type MeshQualityParam

` "standard" ` \| ` "fine" ` \| ` "finest" `

How closely an exported mesh follows curved faces.

- ` oneOf 1 ` — ` "standard" `: A chord tolerance of 2e-4 of each body's size.
- ` oneOf 2 ` — ` "fine" `: 5e-5 of each body's size.
- ` oneOf 3 ` — ` "finest" `: 1e-5 of each body's size.

#### Input JSON Schema type SolidsParam

` "body" ` \| ` "face" `

What \`solids\` splits an STL export into.

- ` oneOf 1 ` — ` "body" `: One solid for the file, as always.
- ` oneOf 2 ` — ` "face" `: One named solid for each B-rep face (ASCII STL only).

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
    "CurvedFacesParam": {
      "description": "How a mesh export meshes the faces that do not lie on a plane (#25950).",
      "oneOf": [
        {
          "const": "shaped",
          "description": "Points a set side apart, refined to the chord, then shaped to a smallest angle of 25\ndegrees.",
          "type": "string"
        },
        {
          "const": "chord",
          "description": "Refined to the chord and the side alone, with no shaping to an angle: within the chord\nasked of the surface, in far fewer triangles on a narrow or long face (a 0.75 mm sheet 900 mm long,\nbent 60 degrees: 934 instead of 4,714). For 3D printing, where the count matters more\nthan the triangles' shape.",
          "type": "string"
        }
      ]
    },
    "FlatFacesParam": {
      "description": "How a mesh export meshes the faces that lie on a plane (#24520).",
      "oneOf": [
        {
          "const": "shaped",
          "description": "As every curved face: points a set side apart, shaped to a smallest angle of 25 degrees.",
          "type": "string"
        },
        {
          "const": "compact",
          "description": "From the face's boundary alone, as few triangles as it allows: a box is 12. Curved faces\nare meshed as `curved_faces` says, and the mesh stays closed.",
          "type": "string"
        }
      ]
    },
    "MeshQualityParam": {
      "description": "How closely an exported mesh follows curved faces.",
      "oneOf": [
        {
          "const": "standard",
          "description": "A chord tolerance of 2e-4 of each body's size.",
          "type": "string"
        },
        {
          "const": "fine",
          "description": "5e-5 of each body's size.",
          "type": "string"
        },
        {
          "const": "finest",
          "description": "1e-5 of each body's size.",
          "type": "string"
        }
      ]
    },
    "SolidsParam": {
      "description": "What `solids` splits an STL export into.",
      "oneOf": [
        {
          "const": "body",
          "description": "One solid for the file, as always.",
          "type": "string"
        },
        {
          "const": "face",
          "description": "One named solid for each B-rep face (ASCII STL only).",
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
  "description": "Export bodies as a binary STL file (`file.export_stl`), whatever the path's extension.",
  "properties": {
    "ascii": {
      "default": null,
      "description": "True writes ASCII STL instead of binary. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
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
    "chord": {
      "default": null,
      "description": "Instead of `quality`: one chord tolerance for every body, in mm, from 0.001 to 1000 (the\nfarthest a facet may stand off a curved face; coarser gives fewer triangles). Refused with\n`quality`. Default: none, `quality` decides.",
      "maximum": 1000.0,
      "minimum": 0.001,
      "type": [
        "number",
        "null"
      ]
    },
    "curved_faces": {
      "anyOf": [
        {
          "$ref": "#/$defs/CurvedFacesParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the curved faces are meshed: shaped (refined to the chord, then shaped to a smallest\nangle of 25 degrees) or chord (refined to the chord alone; far fewer triangles on narrow\nor long faces, within the chord asked). Default: shaped."
    },
    "flat_faces": {
      "anyOf": [
        {
          "$ref": "#/$defs/FlatFacesParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the faces on a plane are meshed: shaped (as every curved face) or compact (from the\nface's boundary alone; a box is 12 triangles). Default: shaped."
    },
    "lay_on_print_faces": {
      "default": null,
      "description": "True writes each body with a print face (`body.print_face`) laid on it, as a slicer export\nlays it: turned so the face points down at Z = 0, its centre of mass over the origin. Each\nbody is laid on its own, so several land on the origin together. Default: false, every body\nas it lies in the design.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "path": {
      "description": "The file to write.",
      "type": "string"
    },
    "quality": {
      "anyOf": [
        {
          "$ref": "#/$defs/MeshQualityParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "How closely the mesh follows curved faces. Default: standard."
    },
    "solids": {
      "anyOf": [
        {
          "$ref": "#/$defs/SolidsParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "`body` (the default) writes one solid for the file; `face` writes one `solid <name>` block\nfor each B-rep face, named by the face's persistent name, for CFD meshers\n(docs/formats/stl-face-solids.md). `face` needs `ascii: true`."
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
  "title": "ExportStlParams",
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
path; bodies?: [names] (default: every body; visible_only?: bool (default false: true writes only the bodies the view shows, leaving hidden bodies out; refused with bodies, and when no body is visible); quality?: standard|fine|finest (default standard); chord?: mm, 0.001 to 1000 (instead of quality: the farthest a facet may stand off a curved face, the same for every body; coarser gives fewer triangles); lay_on_print_faces?: bool (default false: as file.export); ascii?: bool (default false: true writes ASCII STL); solids?: body|face (default body; face, with ascii: true only: one named solid per B-rep face, as file.export) → {path, bytes, format, print_faces?, skipped?, warnings?}: STL (binary unless ascii), whatever the path's extension
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "mesh_export",
  "id": "file.export_stl",
  "label": "Export STL",
  "panel": "",
  "params": "path; bodies?: [names] (default: every body; visible_only?: bool (default false: true writes only the bodies the view shows, leaving hidden bodies out; refused with bodies, and when no body is visible); quality?: standard|fine|finest (default standard); chord?: mm, 0.001 to 1000 (instead of quality: the farthest a facet may stand off a curved face, the same for every body; coarser gives fewer triangles); lay_on_print_faces?: bool (default false: as file.export); ascii?: bool (default false: true writes ASCII STL); solids?: body|face (default body; face, with ascii: true only: one named solid per B-rep face, as file.export) → {path, bytes, format, print_faces?, skipped?, warnings?}: STL (binary unless ascii), whatever the path's extension",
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
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | input: modified, output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | metadata changed | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | metadata changed | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
