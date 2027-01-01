{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.export_stl",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.export_stl.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.export_stl.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.export_stl.json)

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
| ` ap242_edition ` | [` StepEditionParam `](#output-json-schema-type-stepeditionparam) \| ` null ` | No | STEP with \`ap242\_edition\`: the edition the file declares. |  |
| ` files ` | ` array ` of (` string `) | No | OBJ only: every file written, the material library first and the mesh file last. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` joint_settings ` | [` JointSettingsReport `](#output-json-schema-type-jointsettingsreport) \| ` null ` | No | \`file.export\` of OpenUSD with \`physics: true\`, when it writes the physics: the saved settings of the joints and where the file holds each. |  |
| ` modelled_threads ` | ` integer \| null ` | No | \`file.export\` with \`model\_threads\`: how many thread features were modelled in the copy the file is written from, those on bodies \`bodies\` leaves out included (a thread does not always record its body). | minimum: ` 0 `; format: ` "uint" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` pmi ` | [` PmiWritten `](#output-json-schema-type-pmiwritten) \| ` null ` | No | STEP with \`pmi: true\`: the semantic PMI written and what was not. |  |
| ` print_faces ` | ` array ` of (` string `) | No | With \`lay\_on\_print\_faces\` only: the bodies that were written laid on their print face. |  |
| ` skipped ` | ` array ` of (` string `) | No | Bodies that could not be meshed and were skipped in the export (#18780). |  |
| ` stamp ` | [` StampReport `](#output-json-schema-type-stampreport) \| ` null ` | No | STEP with \`stamp: true\`: the provenance stamp its header carries. |  |
| ` warnings ` | ` array ` of (` string `) | No | STL, OBJ and 3MF: a warning for each face the mesh path left short of its smallest angle or chord tolerance (and each edge whose sampling stopped off it), led by its body's name. With \`lay\_on\_print\_faces\`, also one for each body that has a print face but was written as it lies. |  |


### Structure: ` ap242_edition `

- ` anyOf 1 ` — [` StepEditionParam `](#output-json-schema-type-stepeditionparam)
- ` anyOf 2 ` — ` null `

### Structure: ` files `

- ` Array item ` — ` string `

### Structure: ` joint_settings `

- ` anyOf 1 ` — [` JointSettingsReport `](#output-json-schema-type-jointsettingsreport)
- ` anyOf 2 ` — ` null `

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

#### Output JSON Schema type AttributeReport

` object `

An OpenUSD attribute that holds a setting.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` found ` | ` number \| null ` | No | With \`read\_back\`: the value found, in the setting's \`unit\`. | format: ` "double" ` |
| ` read_back ` | [` ReadState `](#output-json-schema-type-readstate) \| ` null ` | No | With \`read\_back\`: whether the file read again holds the value. |  |


#### Output JSON Schema type FileState

` "written" ` \| ` "read_back" `

How far an exported file was checked.

- ` oneOf 1 ` — ` "written" `: Written, not read again.
- ` oneOf 2 ` — ` "read_back" `: Written and read again (\`read\_back: true\`): each attribute says what was found.

#### Output JSON Schema type JointReadBack

` object `

A joint found in a file read again.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sides ` | [` SidesRead `](#output-json-schema-type-sidesread) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` parts ` | ` array ` of (` string `) | No | The parts it joins (\`physics:body0\`, then \`physics:body1\`; empty for the world). |  |
| ` positive ` | [` PositiveMotion `](#output-json-schema-type-positivemotion) \| ` null ` | No | What a growing value moves in the file, where the design says the same of its one value. |  |
| ` prim ` | ` string \| null ` | No | Its prim; none when the file does not hold the joint. |  |


#### Output JSON Schema type JointReport

` object `

A read-only breakdown of one joint.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` child ` | [` SideReport `](#output-json-schema-type-sidereport) | Yes | Side B: a positive value moves it against the parent. |  |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` parent ` | [` SideReport `](#output-json-schema-type-sidereport) | Yes | Side A. |  |
| ` state ` | [` JointState `](#output-json-schema-type-jointstate) | Yes |  |  |
| ` type ` | ` string ` | Yes | revolute, slider, cylindrical, … |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` read_back ` | [` JointReadBack `](#output-json-schema-type-jointreadback) \| ` null ` | No | With \`read\_back\`: the joint as the file holds it. |  |
| ` reason ` | ` string \| null ` | No | Why it is left out. |  |
| ` values ` | ` array ` of ([` ValueReport `](#output-json-schema-type-valuereport)) | No | Its values, one for each degree of freedom; none for a rigid joint. |  |


#### Output JSON Schema type JointSettingsReport

` object `

Every joint of the assembly with its saved settings, value by value. Read-only: it changes neither the run nor the file.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` collision ` | [` SettingRole `](#output-json-schema-type-settingrole) | Yes | What the bodies' collision shapes (\`body.collision\`) do. |  |
| ` joints ` | ` array ` of ([` JointReport `](#output-json-schema-type-jointreport)) | Yes |  |  |
| ` of ` | [` SettingsOf `](#output-json-schema-type-settingsof) | Yes |  |  |
| ` file ` | [` FileState `](#output-json-schema-type-filestate) \| ` null ` | No | An export: whether the file was read again. \`written\` says only that the file holds the values, not what a simulator does with them. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointState

` string `

Whether a joint is part of the run or the file. enum: ` ["simulated", "written", "left_out"] `


#### Output JSON Schema type MotionSense

` "turns_right_handed" ` \| ` "slides_along" `

How a joint value moves.

- ` oneOf 1 ` — ` "turns_right_handed" `: Turns right-handed about the axis.
- ` oneOf 2 ` — ` "slides_along" `: Slides along the axis.

#### Output JSON Schema type MovingSide

` "child" ` \| ` "parent" ` \| ` "child_against_parent" `

The side of a joint that moves as its value grows.

- ` oneOf 1 ` — ` "child" `: The child: the parent is fixed.
- ` oneOf 2 ` — ` "parent" `: The parent: the child is fixed.
- ` oneOf 3 ` — ` "child_against_parent" `: The child against the parent: neither is fixed.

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


#### Output JSON Schema type PositiveMotion

` object `

What moves in the world as a joint value grows. Two joints that differ only in which side is the parent have opposite axes and opposite values for one motion.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | The axis, a world unit vector. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` moves ` | [` MovingSide `](#output-json-schema-type-movingside) | Yes |  |  |
| ` origin ` | ` array ` of (` number `) | Yes | The joint's origin on its parent, world mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` sense ` | [` MotionSense `](#output-json-schema-type-motionsense) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ReadState

` "same" ` \| ` "different" ` \| ` "missing" `

What reading a file again found of a value.

- ` oneOf 1 ` — ` "same" `: The same number, to the file's single precision.
- ` oneOf 2 ` — ` "different" `: Another number.
- ` oneOf 3 ` — ` "missing" `: None.

#### Output JSON Schema type SettingName

` string `

A saved number of a joint value. enum: ` ["damping", "friction", "armature", "effort_limit", "speed_limit", "drive_stiffness", "drive_damping", "drive_target", "lower_limit", "upper_limit"] `


#### Output JSON Schema type SettingReport

` object `

One setting of a joint value.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` role ` | [` SettingRole `](#output-json-schema-type-settingrole) | Yes |  |  |
| ` setting ` | [` SettingName `](#output-json-schema-type-settingname) | Yes |  |  |
| ` source ` | [` SettingSource `](#output-json-schema-type-settingsource) | Yes |  |  |
| ` unit ` | ` string ` | Yes | Of \`saved\`, \`effective\` and the values read back. |  |
| ` attributes ` | ` array ` of ([` AttributeReport `](#output-json-schema-type-attributereport)) | No | The OpenUSD attributes that hold it. OpenUSD states angles in degrees, so the numbers in the file differ from \`effective\`. |  |
| ` effective ` | ` number \| null ` | No | The number that acted in the run or that the file holds; none when the setting did nothing there. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No |  |  |
| ` saved ` | ` number \| null ` | No | The number the design saves; none when it was worked out. | format: ` "double" ` |


#### Output JSON Schema type SettingRole

` "applied" ` \| ` "warning_only" ` \| ` "export_only" ` \| ` "written" ` \| ` "not_used" ` \| ` "left_out" ` \| ` "unsupported" `

What became of a setting.

- ` oneOf 1 ` — ` "applied" `: The run used it: \`effective\` acted on the motion.
- ` oneOf 2 ` — ` "warning_only" `: The run did not use it, and only warns about it.
- ` oneOf 3 ` — ` "export_only" `: The run did not use it; an OpenUSD physics export of the joint writes it.
- ` oneOf 4 ` — ` "written" `: The file holds it. This does not say that a simulator uses it.
- ` oneOf 5 ` — ` "not_used" `: Neither the run nor an OpenUSD physics export takes it.
- ` oneOf 6 ` — ` "left_out" `: The file does not hold it.
- ` oneOf 7 ` — ` "unsupported" `: The saved number is out of the range a joint can hold, so it is ignored.

#### Output JSON Schema type SettingSource

` "joint_dynamics" ` \| ` "joint_limits" ` \| ` "motion_link" `

Where the effective value comes from.

- ` oneOf 1 ` — ` "joint_dynamics" `: Saved with \`joint.dynamics\`.
- ` oneOf 2 ` — ` "joint_limits" `: Saved with \`joint.limits\`.
- ` oneOf 3 ` — ` "motion_link" `: The range of the joint that drives it, through a motion link: the joint saves none.

#### Output JSON Schema type SettingsOf

` "run" ` \| ` "openusd_export" `

What the settings were worked out for.

- ` oneOf 1 ` — ` "run" `: A \`motion.simulate\` run.
- ` oneOf 2 ` — ` "openusd_export" `: An OpenUSD file with physics.

#### Output JSON Schema type SideReport

` object `

One side of a joint.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` collision_shapes ` | ` object ` | Yes | How many bodies of its component have each collision shape (auto, mesh, box, …). |  |
| ` fixed ` | ` boolean ` | Yes | Whether it stays put: grounded, or tied to something that is. |  |
| ` merged_count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` occurrence ` | ` integer ` | Yes | 0 for the design itself. | minimum: ` 0 `; format: ` "uint64" ` |
| ` path ` | ` string ` | Yes | The occurrence names from the top of the assembly down (\`/\` between); empty for the design itself. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` merged_with ` | ` array ` of (` string `) | No | Other occurrences that are one body with it (at most 16; \`merged\_count\` counts them all). An export writes each placement as a body of its own. |  |


#### Output JSON Schema type SidesRead

` string ` \| ` "same" ` \| ` "swapped" ` \| ` "different" `

How the two sides of a joint read from a file compare with the design's.

- ` oneOf 1 ` — ` string `: enum: ` ["missing"] `
- ` oneOf 2 ` — ` "same" `: The same parent and child, their frames in the same places.
- ` oneOf 3 ` — ` "swapped" `: Parent and child changed places: the values count the other way.
- ` oneOf 4 ` — ` "different" `: Other parts, or frames in other places.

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


#### Output JSON Schema type StepEditionParam

` integer `

1 (ISO 10303-242:2014, the default), 2 (2020), 3 (2022) or 4 (2025); enum: ` [1, 2, 3, 4] `


#### Output JSON Schema type ValueInput

` "imposed_motion" ` \| ` "motor" ` \| ` "joint_spring" ` \| ` "motion_link" ` \| ` "position_drive" `

What acts on a joint value beside gravity and contact with its limits.

- ` oneOf 1 ` — ` "imposed_motion" `: A drive of the run: the value follows a profile whatever effort that takes.
- ` oneOf 2 ` — ` "motor" `: A motor of the run: a given effort, and the motion that follows from it.
- ` oneOf 3 ` — ` "joint_spring" `: A joint spring of the run.
- ` oneOf 4 ` — ` "motion_link" `: A motion link that this value follows.
- ` oneOf 5 ` — ` "position_drive" `: The saved position drive, written in the file.

#### Output JSON Schema type ValueReport

` object `

One value (degree of freedom) of a joint.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes | angle, distance, … |  |
| ` unit ` | ` string ` | Yes | deg or mm. |  |
| ` value ` | ` number ` | Yes | Where it stands (deg or mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` inputs ` | ` array ` of ([` ValueInput `](#output-json-schema-type-valueinput)) | No | What drives it. |  |
| ` not_saved ` | ` array ` of ([` SettingName `](#output-json-schema-type-settingname)) | No | The settings it saves nothing for. |  |
| ` positive ` | [` PositiveMotion `](#output-json-schema-type-positivemotion) \| ` null ` | No | What a growing value moves; none where neither side can move or the value has no axis of its own (a ball joint's). |  |
| ` settings ` | ` array ` of ([` SettingReport `](#output-json-schema-type-settingreport)) | No | The settings it saves, and those worked out for it. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "AttributeReport": {
      "description": "An OpenUSD attribute that holds a setting.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "found": {
          "description": "With `read_back`: the value found, in the setting's `unit`.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "name": {
          "type": "string"
        },
        "read_back": {
          "anyOf": [
            {
              "$ref": "#/$defs/ReadState"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `read_back`: whether the file read again holds the value."
        }
      },
      "required": [
        "name"
      ],
      "type": "object"
    },
    "FileState": {
      "description": "How far an exported file was checked.",
      "oneOf": [
        {
          "const": "written",
          "description": "Written, not read again.",
          "type": "string"
        },
        {
          "const": "read_back",
          "description": "Written and read again (`read_back: true`): each attribute says what was found.",
          "type": "string"
        }
      ]
    },
    "JointReadBack": {
      "description": "A joint found in a file read again.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "parts": {
          "description": "The parts it joins (`physics:body0`, then `physics:body1`; empty for the world).",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "positive": {
          "anyOf": [
            {
              "$ref": "#/$defs/PositiveMotion"
            },
            {
              "type": "null"
            }
          ],
          "description": "What a growing value moves in the file, where the design says the same of its one value."
        },
        "prim": {
          "description": "Its prim; none when the file does not hold the joint.",
          "type": [
            "string",
            "null"
          ]
        },
        "sides": {
          "$ref": "#/$defs/SidesRead"
        }
      },
      "required": [
        "sides"
      ],
      "type": "object"
    },
    "JointReport": {
      "description": "A read-only breakdown of one joint.",
      "properties": {
        "child": {
          "$ref": "#/$defs/SideReport",
          "description": "Side B: a positive value moves it against the parent."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "parent": {
          "$ref": "#/$defs/SideReport",
          "description": "Side A."
        },
        "read_back": {
          "anyOf": [
            {
              "$ref": "#/$defs/JointReadBack"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `read_back`: the joint as the file holds it."
        },
        "reason": {
          "description": "Why it is left out.",
          "type": [
            "string",
            "null"
          ]
        },
        "state": {
          "$ref": "#/$defs/JointState"
        },
        "type": {
          "description": "revolute, slider, cylindrical, …",
          "type": "string"
        },
        "values": {
          "description": "Its values, one for each degree of freedom; none for a rigid joint.",
          "items": {
            "$ref": "#/$defs/ValueReport"
          },
          "type": "array"
        }
      },
      "required": [
        "joint",
        "name",
        "type",
        "state",
        "parent",
        "child"
      ],
      "type": "object"
    },
    "JointSettingsReport": {
      "description": "Every joint of the assembly with its saved settings, value by value. Read-only: it changes\nneither the run nor the file.",
      "properties": {
        "collision": {
          "$ref": "#/$defs/SettingRole",
          "description": "What the bodies' collision shapes (`body.collision`) do."
        },
        "file": {
          "anyOf": [
            {
              "$ref": "#/$defs/FileState"
            },
            {
              "type": "null"
            }
          ],
          "description": "An export: whether the file was read again. `written` says only that the file holds the\nvalues, not what a simulator does with them."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joints": {
          "items": {
            "$ref": "#/$defs/JointReport"
          },
          "type": "array"
        },
        "of": {
          "$ref": "#/$defs/SettingsOf"
        }
      },
      "required": [
        "of",
        "collision",
        "joints"
      ],
      "type": "object"
    },
    "JointState": {
      "description": "Whether a joint is part of the run or the file.",
      "enum": [
        "simulated",
        "written",
        "left_out"
      ],
      "type": "string"
    },
    "MotionSense": {
      "description": "How a joint value moves.",
      "oneOf": [
        {
          "const": "turns_right_handed",
          "description": "Turns right-handed about the axis.",
          "type": "string"
        },
        {
          "const": "slides_along",
          "description": "Slides along the axis.",
          "type": "string"
        }
      ]
    },
    "MovingSide": {
      "description": "The side of a joint that moves as its value grows.",
      "oneOf": [
        {
          "const": "child",
          "description": "The child: the parent is fixed.",
          "type": "string"
        },
        {
          "const": "parent",
          "description": "The parent: the child is fixed.",
          "type": "string"
        },
        {
          "const": "child_against_parent",
          "description": "The child against the parent: neither is fixed.",
          "type": "string"
        }
      ]
    },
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
    "PositiveMotion": {
      "description": "What moves in the world as a joint value grows. Two joints that differ only in which side is\nthe parent have opposite axes and opposite values for one motion.",
      "properties": {
        "axis": {
          "description": "The axis, a world unit vector.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "moves": {
          "$ref": "#/$defs/MovingSide"
        },
        "origin": {
          "description": "The joint's origin on its parent, world mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "sense": {
          "$ref": "#/$defs/MotionSense"
        }
      },
      "required": [
        "moves",
        "sense",
        "axis",
        "origin"
      ],
      "type": "object"
    },
    "ReadState": {
      "description": "What reading a file again found of a value.",
      "oneOf": [
        {
          "const": "same",
          "description": "The same number, to the file's single precision.",
          "type": "string"
        },
        {
          "const": "different",
          "description": "Another number.",
          "type": "string"
        },
        {
          "const": "missing",
          "description": "None.",
          "type": "string"
        }
      ]
    },
    "SettingName": {
      "description": "A saved number of a joint value.",
      "enum": [
        "damping",
        "friction",
        "armature",
        "effort_limit",
        "speed_limit",
        "drive_stiffness",
        "drive_damping",
        "drive_target",
        "lower_limit",
        "upper_limit"
      ],
      "type": "string"
    },
    "SettingReport": {
      "description": "One setting of a joint value.",
      "properties": {
        "attributes": {
          "description": "The OpenUSD attributes that hold it. OpenUSD states angles in degrees, so the numbers in\nthe file differ from `effective`.",
          "items": {
            "$ref": "#/$defs/AttributeReport"
          },
          "type": "array"
        },
        "effective": {
          "description": "The number that acted in the run or that the file holds; none when the setting did\nnothing there.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "note": {
          "type": [
            "string",
            "null"
          ]
        },
        "role": {
          "$ref": "#/$defs/SettingRole"
        },
        "saved": {
          "description": "The number the design saves; none when it was worked out.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "setting": {
          "$ref": "#/$defs/SettingName"
        },
        "source": {
          "$ref": "#/$defs/SettingSource"
        },
        "unit": {
          "description": "Of `saved`, `effective` and the values read back.",
          "type": "string"
        }
      },
      "required": [
        "setting",
        "unit",
        "source",
        "role"
      ],
      "type": "object"
    },
    "SettingRole": {
      "description": "What became of a setting.",
      "oneOf": [
        {
          "const": "applied",
          "description": "The run used it: `effective` acted on the motion.",
          "type": "string"
        },
        {
          "const": "warning_only",
          "description": "The run did not use it, and only warns about it.",
          "type": "string"
        },
        {
          "const": "export_only",
          "description": "The run did not use it; an OpenUSD physics export of the joint writes it.",
          "type": "string"
        },
        {
          "const": "written",
          "description": "The file holds it. This does not say that a simulator uses it.",
          "type": "string"
        },
        {
          "const": "not_used",
          "description": "Neither the run nor an OpenUSD physics export takes it.",
          "type": "string"
        },
        {
          "const": "left_out",
          "description": "The file does not hold it.",
          "type": "string"
        },
        {
          "const": "unsupported",
          "description": "The saved number is out of the range a joint can hold, so it is ignored.",
          "type": "string"
        }
      ]
    },
    "SettingSource": {
      "description": "Where the effective value comes from.",
      "oneOf": [
        {
          "const": "joint_dynamics",
          "description": "Saved with `joint.dynamics`.",
          "type": "string"
        },
        {
          "const": "joint_limits",
          "description": "Saved with `joint.limits`.",
          "type": "string"
        },
        {
          "const": "motion_link",
          "description": "The range of the joint that drives it, through a motion link: the joint saves none.",
          "type": "string"
        }
      ]
    },
    "SettingsOf": {
      "description": "What the settings were worked out for.",
      "oneOf": [
        {
          "const": "run",
          "description": "A `motion.simulate` run.",
          "type": "string"
        },
        {
          "const": "openusd_export",
          "description": "An OpenUSD file with physics.",
          "type": "string"
        }
      ]
    },
    "SideReport": {
      "description": "One side of a joint.",
      "properties": {
        "collision_shapes": {
          "additionalProperties": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "description": "How many bodies of its component have each collision shape (auto, mesh, box, …).",
          "type": "object"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fixed": {
          "description": "Whether it stays put: grounded, or tied to something that is.",
          "type": "boolean"
        },
        "merged_count": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "merged_with": {
          "description": "Other occurrences that are one body with it (at most 16; `merged_count` counts them all).\nAn export writes each placement as a body of its own.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "occurrence": {
          "description": "0 for the design itself.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "path": {
          "description": "The occurrence names from the top of the assembly down (`/` between); empty for the design\nitself.",
          "type": "string"
        }
      },
      "required": [
        "occurrence",
        "path",
        "fixed",
        "merged_count",
        "collision_shapes"
      ],
      "type": "object"
    },
    "SidesRead": {
      "description": "How the two sides of a joint read from a file compare with the design's.",
      "oneOf": [
        {
          "enum": [
            "missing"
          ],
          "type": "string"
        },
        {
          "const": "same",
          "description": "The same parent and child, their frames in the same places.",
          "type": "string"
        },
        {
          "const": "swapped",
          "description": "Parent and child changed places: the values count the other way.",
          "type": "string"
        },
        {
          "const": "different",
          "description": "Other parts, or frames in other places.",
          "type": "string"
        }
      ]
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
    },
    "StepEditionParam": {
      "description": "1 (ISO 10303-242:2014, the default), 2 (2020), 3 (2022) or 4 (2025)",
      "enum": [
        1,
        2,
        3,
        4
      ],
      "type": "integer"
    },
    "ValueInput": {
      "description": "What acts on a joint value beside gravity and contact with its limits.",
      "oneOf": [
        {
          "const": "imposed_motion",
          "description": "A drive of the run: the value follows a profile whatever effort that takes.",
          "type": "string"
        },
        {
          "const": "motor",
          "description": "A motor of the run: a given effort, and the motion that follows from it.",
          "type": "string"
        },
        {
          "const": "joint_spring",
          "description": "A joint spring of the run.",
          "type": "string"
        },
        {
          "const": "motion_link",
          "description": "A motion link that this value follows.",
          "type": "string"
        },
        {
          "const": "position_drive",
          "description": "The saved position drive, written in the file.",
          "type": "string"
        }
      ]
    },
    "ValueReport": {
      "description": "One value (degree of freedom) of a joint.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "inputs": {
          "description": "What drives it.",
          "items": {
            "$ref": "#/$defs/ValueInput"
          },
          "type": "array"
        },
        "name": {
          "description": "angle, distance, …",
          "type": "string"
        },
        "not_saved": {
          "description": "The settings it saves nothing for.",
          "items": {
            "$ref": "#/$defs/SettingName"
          },
          "type": "array"
        },
        "positive": {
          "anyOf": [
            {
              "$ref": "#/$defs/PositiveMotion"
            },
            {
              "type": "null"
            }
          ],
          "description": "What a growing value moves; none where neither side can move or the value has no axis of\nits own (a ball joint's)."
        },
        "settings": {
          "description": "The settings it saves, and those worked out for it.",
          "items": {
            "$ref": "#/$defs/SettingReport"
          },
          "type": "array"
        },
        "unit": {
          "description": "deg or mm.",
          "type": "string"
        },
        "value": {
          "description": "Where it stands (deg or mm).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "index",
        "name",
        "value",
        "unit"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.export_step`, `file.export_stl`, `file.export_3mf` and `file.export_obj` return.",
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
      "description": "STEP with `ap242_edition`: the edition the file declares."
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
    "joint_settings": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointSettingsReport"
        },
        {
          "type": "null"
        }
      ],
      "description": "`file.export` of OpenUSD with `physics: true`, when it writes the physics: the saved settings\nof the joints and where the file holds each."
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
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
