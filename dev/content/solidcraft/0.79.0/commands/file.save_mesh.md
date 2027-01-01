{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.save_mesh",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.save_mesh.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.save_mesh.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.save_mesh.json)

## Input JSON Schema

Save bodies as a mesh file: binary or ASCII STL, 3MF, or 3MF with a face tag on each triangle. The format is \`format\`, else the extension of \`path\`, else STL. With \`slicer\`, the saved file is then sent to that program. Nothing is added to undo.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | [` MeshPath `](#input-json-schema-type-meshpath) | Yes | The file to write: not blank, fewer than 4096 UTF-8 bytes. |  |
| ` ascii ` | ` not specified ` | No | STL only: true writes ASCII STL instead of binary, whether \`format\` is \`stl\` or the STL format comes from \`path\`. Its type is checked only when \`format\` is \`stl\`. Default: false. |  |
| ` bodies ` | [` MeshBodies `](#input-json-schema-type-meshbodies) \| ` null ` | No | The bodies to save, by name. Default: every body. |  |
| ` chord ` | ` number \| null ` | No | Instead of \`quality\`: one chord tolerance for every body, in mm, from 0.001 to 1000 (the farthest a facet may stand off a curved face; coarser gives fewer triangles). Refused with \`quality\`. Default: none, \`quality\` decides. | default: ` null `; minimum: ` 0.001 `; maximum: ` 1000.0 ` |
| ` curved_faces ` | [` CurvedFacesParam `](#input-json-schema-type-curvedfacesparam) \| ` null ` | No | How the curved faces are meshed: shaped (refined to the chord, then shaped to a smallest angle of 25 degrees) or chord (refined to the chord alone; far fewer triangles on narrow or long faces, within the chord asked). Default: shaped. |  |
| ` flat_faces ` | [` FlatFacesParam `](#input-json-schema-type-flatfacesparam) \| ` null ` | No | How the faces on a plane are meshed: shaped (as every curved face) or compact (from the face's boundary alone; a box is 12 triangles). Default: shaped. |  |
| ` format ` | [` MeshFormat `](#input-json-schema-type-meshformat) \| ` null ` | No | The file format, in any case: \`stl\`, \`3mf\`, or \`3mf-tagged\` (3MF with a face tag on each triangle, docs/formats/3mf-face-tags.md). Default: from the extension of \`path\` (\`.3mf\` gives 3mf), else stl. |  |
| ` lay_on_print_faces ` | ` boolean \| null ` | No | True saves each body with a print face (\`body.print\_face\`) laid on it, as a slicer export lays it: turned so the face points down at Z = 0, its centre of mass over the origin. Each body is laid on its own, so several land on the origin together; a part of a 3MF object (\`objects: component\`) stays as it lies. A file sent to \`slicer\` is laid on them whatever this says. Default: false. | default: ` null ` |
| ` objects ` | [` MeshObjects `](#input-json-schema-type-meshobjects) \| ` null ` | No | 3MF only: \`body\` is one object per body; \`component\` is one object for each placed component with two or more bodies, with those bodies as its parts, so a slicer loads them as one object with parts (other bodies stay objects of their own). \`component\` is refused for other formats. Default: body. |  |
| ` quality ` | [` MeshQualityParam `](#input-json-schema-type-meshqualityparam) \| ` null ` | No | How closely the mesh follows curved faces (STL, OBJ and 3MF), in any case: \`standard\`, \`fine\` or \`finest\`, a chord tolerance of 2e-4, 5e-5 or 1e-5 of each body's size. Default: standard. |  |
| ` single_instance ` | ` not specified ` | No | Read only when \`slicer\` is given: true opens the file in the window the slicer already has open, for slicers that load files that way (see \`file.send\_to\_slicer\`). Default: true. |  |
| ` slicer ` | ` string \| null ` | No | A slicer to send the saved file to, after it is written where \`path\` says, through the same steps as \`file.send\_to\_slicer\`: an id or a name from \`file.slicers\`, the program path it lists, or a program the user added under Custom…. A slicer that has to be started first is waited for. Kept for scripts; may be deprecated later in favour of \`file.send\_to\_slicer\` or a Send to App workflow. Default: none. | default: ` null ` |


### Structure: ` bodies `

- ` anyOf 1 ` — [` MeshBodies `](#input-json-schema-type-meshbodies)
- ` anyOf 2 ` — ` null `

### Structure: ` curved_faces `

- ` anyOf 1 ` — [` CurvedFacesParam `](#input-json-schema-type-curvedfacesparam)
- ` anyOf 2 ` — ` null `

### Structure: ` flat_faces `

- ` anyOf 1 ` — [` FlatFacesParam `](#input-json-schema-type-flatfacesparam)
- ` anyOf 2 ` — ` null `

### Structure: ` format `

- ` anyOf 1 ` — [` MeshFormat `](#input-json-schema-type-meshformat)
- ` anyOf 2 ` — ` null `

### Structure: ` objects `

- ` anyOf 1 ` — [` MeshObjects `](#input-json-schema-type-meshobjects)
- ` anyOf 2 ` — ` null `

### Structure: ` quality `

- ` anyOf 1 ` — [` MeshQualityParam `](#input-json-schema-type-meshqualityparam)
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

#### Input JSON Schema type MeshBodies

` string ` \| ` array ` of (` string `)

A body name, or a list of body names (at most 10000).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type MeshFormat

` string `

stl, 3mf or 3mf-tagged, in any case. pattern: ` "^([Ss][Tt][Ll]\|3[Mm][Ff]\|3[Mm][Ff]-[Tt][Aa][Gg][Gg][Ee][Dd])$" `


#### Input JSON Schema type MeshObjects

` string `

body (one object per body) or component (one object for each placed component with two or more bodies, with those bodies as its parts). Lower case only. enum: ` ["body", "component"] `


#### Input JSON Schema type MeshPath

` string `

The file to write: not blank, fewer than 4096 UTF-8 bytes. maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `


#### Input JSON Schema type MeshQualityParam

` string `

standard (a chord tolerance of 2e-4 of each body's size), fine (5e-5) or finest (1e-5), in any case. pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Ss][Tt][Aa][Nn][Dd][Aa][Rr][Dd]\|[Ff][Ii][Nn][Ee]\|[Ff][Ii][Nn][Ee][Ss][Tt])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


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
    "MeshBodies": {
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
      "description": "A body name, or a list of body names (at most 10000)."
    },
    "MeshFormat": {
      "description": "stl, 3mf or 3mf-tagged, in any case.",
      "pattern": "^([Ss][Tt][Ll]|3[Mm][Ff]|3[Mm][Ff]-[Tt][Aa][Gg][Gg][Ee][Dd])$",
      "type": "string"
    },
    "MeshObjects": {
      "description": "body (one object per body) or component (one object for each placed component with two or more bodies, with those bodies as its parts). Lower case only.",
      "enum": [
        "body",
        "component"
      ],
      "type": "string"
    },
    "MeshPath": {
      "description": "The file to write: not blank, fewer than 4096 UTF-8 bytes.",
      "maxLength": 4095,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "MeshQualityParam": {
      "description": "standard (a chord tolerance of 2e-4 of each body's size), fine (5e-5) or finest (1e-5), in any case.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Ss][Tt][Aa][Nn][Dd][Aa][Rr][Dd]|[Ff][Ii][Nn][Ee]|[Ff][Ii][Nn][Ee][Ss][Tt])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "allOf": [
    {
      "anyOf": [
        {
          "not": {
            "properties": {
              "format": {
                "enum": [
                  "stl",
                  "Stl",
                  "sTl",
                  "STl",
                  "stL",
                  "StL",
                  "sTL",
                  "STL"
                ]
              }
            },
            "required": [
              "format"
            ]
          }
        },
        {
          "properties": {
            "ascii": {
              "default": null,
              "description": "STL only: true writes ASCII STL instead of binary, whether `format` is `stl` or the\nSTL format comes from `path`. Its type is checked only when `format` is `stl`.\nDefault: false.",
              "type": [
                "boolean",
                "null"
              ]
            }
          }
        }
      ]
    },
    {
      "anyOf": [
        {
          "not": {
            "properties": {
              "slicer": {
                "type": "string"
              }
            },
            "required": [
              "slicer"
            ]
          }
        },
        {
          "properties": {
            "single_instance": {
              "default": null,
              "description": "Read only when `slicer` is given: true opens the file in the window the slicer already has\nopen, for slicers that load files that way (see `file.send_to_slicer`). Default: true.",
              "type": [
                "boolean",
                "null"
              ]
            }
          }
        }
      ]
    }
  ],
  "description": "Save bodies as a mesh file: binary or ASCII STL, 3MF, or 3MF with a face tag on each triangle. The format is `format`, else the extension of `path`, else STL. With `slicer`, the saved file is then sent to that program. Nothing is added to undo.",
  "properties": {
    "ascii": {
      "description": "STL only: true writes ASCII STL instead of binary, whether `format` is `stl` or the\nSTL format comes from `path`. Its type is checked only when `format` is `stl`.\nDefault: false."
    },
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/MeshBodies"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to save, by name. Default: every body."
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
    "format": {
      "anyOf": [
        {
          "$ref": "#/$defs/MeshFormat"
        },
        {
          "type": "null"
        }
      ],
      "description": "The file format, in any case: `stl`, `3mf`, or `3mf-tagged` (3MF with a face tag on each\ntriangle, docs/formats/3mf-face-tags.md). Default: from the extension of `path` (`.3mf`\ngives 3mf), else stl."
    },
    "lay_on_print_faces": {
      "default": null,
      "description": "True saves each body with a print face (`body.print_face`) laid on it, as a slicer export\nlays it: turned so the face points down at Z = 0, its centre of mass over the origin. Each\nbody is laid on its own, so several land on the origin together; a part of a 3MF object\n(`objects: component`) stays as it lies. A file sent to `slicer` is laid on them whatever\nthis says. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "objects": {
      "anyOf": [
        {
          "$ref": "#/$defs/MeshObjects"
        },
        {
          "type": "null"
        }
      ],
      "description": "3MF only: `body` is one object per body; `component` is one object for each placed\ncomponent with two or more bodies, with those bodies as its parts, so a slicer loads them as\none object with parts (other bodies stay objects of their own). `component` is refused for\nother formats. Default: body."
    },
    "path": {
      "$ref": "#/$defs/MeshPath",
      "description": "The file to write: not blank, fewer than 4096 UTF-8 bytes."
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
      "description": "How closely the mesh follows curved faces (STL, OBJ and 3MF), in any case: `standard`, `fine`\nor `finest`, a chord tolerance of 2e-4, 5e-5 or 1e-5 of each body's size. Default: standard."
    },
    "single_instance": {
      "description": "Read only when `slicer` is given: true opens the file in the window the slicer already has\nopen, for slicers that load files that way (see `file.send_to_slicer`). Default: true."
    },
    "slicer": {
      "default": null,
      "description": "A slicer to send the saved file to, after it is written where `path` says, through the\nsame steps as `file.send_to_slicer`: an id or a name from `file.slicers`, the program path\nit lists, or a program the user added under Custom…. A slicer that has to be started first\nis waited for. Kept for scripts; may be deprecated later in favour of `file.send_to_slicer`\nor a Send to App workflow. Default: none.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "path"
  ],
  "title": "SaveMeshParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.save\_mesh\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | Its size in bytes. | minimum: ` 0 `; format: ` "uint" ` |
| ` format ` | ` string ` | Yes | The format written: StlBinary, StlAscii, ThreeMf or ThreeMfTagged. |  |
| ` path ` | ` string ` | Yes | The file written, as given. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` one_window_setting ` | ` string \| null ` | No | Beside \`slicer\`: the name of the slicer's own setting that keeps one window, when the file was to go to a slicer already running but the slicer's settings file says that setting is off, so the slicer opens each file in a window of its own (OrcaSlicer, Bambu Studio; #22558). |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` print_faces ` | ` array ` of (` string `) | No | With \`slicer\` or \`lay\_on\_print\_faces\` only: the bodies that were saved laid on their print face. |  |
| ` skipped ` | ` array ` of (` string `) | No | The bodies left out because they could not be meshed (each also has a line in \`warnings\`). |  |
| ` slicer ` | ` string \| null ` | No | The slicer's name: the file was opened there. |  |
| ` slicer_error ` | ` string \| null ` | No | Why the program would not open the file. The file is saved either way. |  |
| ` slicer_timeout ` | ` string \| null ` | No | The slicer's name: it was started but was not ready within 10 seconds, so the file was not sent. The file is saved. |  |
| ` starting ` | ` string \| null ` | No | The slicer's name: the slicer had to be started first and was not ready (never for \`file.save\_mesh\`, which waits for it). |  |
| ` warnings ` | ` array ` of (` string `) | No | With \`slicer\` or \`lay\_on\_print\_faces\` only: a warning for each body that has a print face but was saved as it lies, and for each face the mesh path left short of its smallest angle or chord tolerance (led by its body's name). |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` print_faces `

- ` Array item ` — ` string `

### Structure: ` skipped `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.save_mesh` returns.",
  "properties": {
    "bytes": {
      "description": "Its size in bytes.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "description": "The format written: StlBinary, StlAscii, ThreeMf or ThreeMfTagged.",
      "type": "string"
    },
    "one_window_setting": {
      "description": "Beside `slicer`: the name of the slicer's own setting that keeps one window, when the\nfile was to go to a slicer already running but the slicer's settings file says that\nsetting is off, so the slicer opens each file in a window of its own (OrcaSlicer, Bambu\nStudio; #22558).",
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
      "description": "The file written, as given.",
      "type": "string"
    },
    "print_faces": {
      "description": "With `slicer` or `lay_on_print_faces` only: the bodies that were saved laid on their print face.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "skipped": {
      "description": "The bodies left out because they could not be meshed (each also has a line in `warnings`).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "slicer": {
      "description": "The slicer's name: the file was opened there.",
      "type": [
        "string",
        "null"
      ]
    },
    "slicer_error": {
      "description": "Why the program would not open the file. The file is saved either way.",
      "type": [
        "string",
        "null"
      ]
    },
    "slicer_timeout": {
      "description": "The slicer's name: it was started but was not ready within 10 seconds, so the file was\nnot sent. The file is saved.",
      "type": [
        "string",
        "null"
      ]
    },
    "starting": {
      "description": "The slicer's name: the slicer had to be started first and was not ready (never for\n`file.save_mesh`, which waits for it).",
      "type": [
        "string",
        "null"
      ]
    },
    "warnings": {
      "description": "With `slicer` or `lay_on_print_faces` only: a warning for each body that has a print face but\nwas saved as it lies, and for each face the mesh path left short of its smallest angle or\nchord tolerance (led by its body's name).",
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
  "title": "SaveMeshResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path; format?: stl|3mf|3mf-tagged (default from the extension, else stl; 3mf-tagged: docs/formats/3mf-face-tags.md); bodies?: [names] (default: all); ascii?: bool (STL); slicer?: id or name from file.slicers, the program path it lists, or a program the user added under Custom… (send the saved file there, through the same steps as file.send_to_slicer: a slicer that has to be started first is waited for; may be deprecated later in favour of file.send_to_slicer or a Send to App workflow, kept for scripts); single_instance?: bool (default true; see file.send_to_slicer); quality?: standard|fine|finest (STL, OBJ and 3MF: how closely the mesh follows curved faces, a chord tolerance of 2e-4, 5e-5 or 1e-5 of each body's size; default standard); objects?: body|component (3MF only: one object per body, the default, or one object for each placed component with two or more bodies, with those bodies as its parts, so a slicer loads them as one object with parts); lay_on_print_faces?: bool (default false: each body with a print face (body.print_face) is saved laid on it; a file sent to `slicer` is laid on them whatever this says)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "mesh_export",
  "id": "file.save_mesh",
  "label": "Save As Mesh",
  "panel": "FILES",
  "params": "path; format?: stl|3mf|3mf-tagged (default from the extension, else stl; 3mf-tagged: docs/formats/3mf-face-tags.md); bodies?: [names] (default: all); ascii?: bool (STL); slicer?: id or name from file.slicers, the program path it lists, or a program the user added under Custom… (send the saved file there, through the same steps as file.send_to_slicer: a slicer that has to be started first is waited for; may be deprecated later in favour of file.send_to_slicer or a Send to App workflow, kept for scripts); single_instance?: bool (default true; see file.send_to_slicer); quality?: standard|fine|finest (STL, OBJ and 3MF: how closely the mesh follows curved faces, a chord tolerance of 2e-4, 5e-5 or 1e-5 of each body's size; default standard); objects?: body|component (3MF only: one object per body, the default, or one object for each placed component with two or more bodies, with those bodies as its parts, so a slicer loads them as one object with parts); lay_on_print_faces?: bool (default false: each body with a print face (body.print_face) is saved laid on it; a file sent to `slicer` is laid on them whatever this says)",
  "ribbon": [
    {
      "group": "Mesh",
      "in_menu": true,
      "label": "Save As Mesh",
      "tab": "Surface"
    },
    {
      "group": "Files",
      "in_menu": true,
      "label": "Save As Mesh",
      "tab": "Insert"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "INSERT"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | output: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
