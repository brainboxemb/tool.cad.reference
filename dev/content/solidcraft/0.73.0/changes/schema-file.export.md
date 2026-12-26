{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "file.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-file.export.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/CurvedFacesParam ` | See value pair 1 | See value pair 1 |
| ` /$defs/FlatFacesParam/oneOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/MeshUrisParam ` | See value pair 3 | See value pair 3 |
| ` /$defs/UsdPurpose/oneOf ` | See value pair 4 | See value pair 4 |
| ` /description ` | See value pair 5 | See value pair 5 |
| ` /properties/curved_faces ` | See value pair 6 | See value pair 6 |
| ` /properties/format/description ` | See value pair 7 | See value pair 7 |
| ` /properties/instance_suffix ` | See value pair 8 | See value pair 8 |
| ` /properties/mesh_uris ` | See value pair 9 | See value pair 9 |
| ` /properties/model_threads ` | See value pair 10 | See value pair 10 |
| ` /properties/model_uris/description ` | `` "SDF only: true names each file as `model://<name>/<file>`. Default: false." `` | `` "SDF only, older: true is `mesh_uris: model`, false `relative`; refused when it says\notherwise than a given `mesh_uris`. Default: false." `` |
| ` /properties/purpose/description ` | See value pair 12 | See value pair 12 |
| ` /properties/simple_collisions ` | **Not present** | `` {"default": null, "description": "SDF with `kinematics` only: each closed body whose collision shape is Automatic collides as\nthe box, cylinder or sphere that fits it best. Default: false, as its mesh.", "type": ["boolean", "null"]} `` |
| ` /properties/tendons ` | See value pair 14 | See value pair 14 |
| ` /properties/visible_only ` | See value pair 15 | See value pair 15 |

#### Value pair 1: ` /$defs/CurvedFacesParam `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
}
```

#### Value pair 2: ` /$defs/FlatFacesParam/oneOf `

**0.61.0**

```json
[
  {
    "const": "shaped",
    "description": "As every curved face: points a set side apart, shaped to a smallest angle of 25 degrees.",
    "type": "string"
  },
  {
    "const": "compact",
    "description": "From the face's boundary alone, as few triangles as it allows: a box is 12. Curved faces\nare meshed as with `shaped`, and the mesh stays closed.",
    "type": "string"
  }
]
```

**0.73.0**

```json
[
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
```

#### Value pair 3: ` /$defs/MeshUrisParam `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "How an SDF model names its meshes and images (`mesh_uris`).",
  "oneOf": [
    {
      "const": "relative",
      "description": "Relative to `model.sdf`: `meshes/part.stl`.",
      "type": "string"
    },
    {
      "const": "model",
      "description": "`model://<folder>/meshes/part.stl`, which Gazebo finds through its resource path.",
      "type": "string"
    },
    {
      "const": "file",
      "description": "`file://` and the model folder's full path, which RViz reads.",
      "type": "string"
    },
    {
      "const": "both",
      "description": "`model.sdf` with `model://`, and `model_file_uris.sdf` beside it with `file://`.",
      "type": "string"
    }
  ]
}
```

#### Value pair 4: ` /$defs/UsdPurpose/oneOf `

**0.61.0**

```json
[
  {
    "const": "interchange",
    "description": "For another CAD program: each body's exact shape beside its mesh (the default).",
    "type": "string"
  },
  {
    "const": "distribution",
    "description": "For a viewer, a game engine or a store: meshes only, with the pictures shown on the model.",
    "type": "string"
  }
]
```

**0.73.0**

```json
[
  {
    "const": "interchange",
    "description": "For another CAD program: each body's exact shape beside its mesh (the default).",
    "type": "string"
  },
  {
    "const": "distribution",
    "description": "For a viewer (an iPhone's AR Quick Look among them), a game engine or a store: meshes only,\nwith the pictures shown on the model, and Y up (Z up when `physics` is written).",
    "type": "string"
  }
]
```

#### Value pair 5: ` /description `

**0.61.0**

```json
"Export bodies, or the whole design, to a file. `format` names the format; without it the\npath's extension does. STL, OBJ and 3MF take `quality` or `chord` (and 3MF `objects`); URDF takes\n`mesh_prefix`, `effort`, `velocity`, `mimic`, `place_meshes`, `images`, `quality` and `chord` and, as MJCF does, exports the whole\nassembly; SDF takes `name`, `static`, `model_uris`, `quality` and `chord` and writes a model folder;\nURDF, MJCF and SDF also take `expand_linked` (the linked designs' own links and joints) and\n`pose` (`current` or `reference`), and SDF `kinematics` (every link and joint instead of one\nlink); with any of them the reply carries `report`; design JSON the complete document."
```

**0.73.0**

```json
"Export bodies, or the whole design, to a file. `format` names the format; without it the\npath's extension does. STL, OBJ and 3MF take `quality` or `chord` (and 3MF `objects`); URDF takes\n`mesh_prefix`, `effort`, `velocity`, `mimic`, `place_meshes`, `images`, `quality` and `chord` and, as MJCF does, exports the whole\nassembly; SDF takes `name`, `static`, `gravity`, `mesh_uris`, `model_uris`, `simple_collisions`, `quality` and `chord` and writes a model folder;\nURDF, MJCF and SDF also take `expand_linked` (the linked designs' own links and joints) and\n`pose` (`current` or `reference`), and SDF `kinematics` (every link and joint instead of one\nlink); with any of them the reply carries `report`; design JSON the complete document."
```

#### Value pair 6: ` /properties/curved_faces `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/CurvedFacesParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "STL, 3MF and OBJ only: how the curved faces are meshed, shaped (refined to the chord,\nthen shaped to a smallest angle of 25 degrees) or chord (refined to the chord alone; far\nfewer triangles on narrow or long faces); refused for the other formats. Default: shaped."
}
```

#### Value pair 7: ` /properties/format/description `

**0.61.0**

```json
"The format: stl, stla, obj, step, 3mf, 3mf-tagged, glb, usd, 3dm, urdf, mjcf, sdf or json,\nor a file name whose extension names it (a `.xml` path alone is not MJCF), or an installed\nexporter plugin as `plugin_id.entry` (`plugin.list`'s `exporters`). Default: from the path's\nextension; an extension SolidCraft does not write goes to the exporter plugin that claims it."
```

**0.73.0**

```json
"The format: stl, stla, obj, osd, step, 3mf, 3mf-tagged, glb, usd, 3dm, urdf, mjcf, sdf or json,\nor a file name whose extension names it (a `.xml` path alone is not MJCF), or an installed\nexporter plugin as `plugin_id.entry` (`plugin.list`'s `exporters`). Default: from the path's\nextension; an extension SolidCraft does not write goes to the exporter plugin that claims it."
```

#### Value pair 8: ` /properties/instance_suffix `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "STEP assembly only: true, the default, keeps the `:1`, `:2`, ... occurrence index suffix on\nexported occurrence names; false strips the trailing `:n` suffix to preserve clean base\nnames (#31153). Not read for the other formats.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 9: ` /properties/mesh_uris `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/MeshUrisParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "SDF only: how `model.sdf` names its meshes and images, `relative`, `model` (`model://`),\n`file` (`file://` and the model folder's full path) or `both` (`model.sdf` with `model://`\nand `model_file_uris.sdf` with `file://`). Default: relative."
}
```

#### Value pair 10: ` /properties/model_threads `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "type": "null"
    },
    {
      "enum": [
        "none",
        "all"
      ]
    },
    {
      "items": {
        "minLength": 1,
        "type": "string"
      },
      "type": "array"
    }
  ],
  "description": "The cosmetic threads to write as modelled threads in the file only (#24613): `none`, `all`,\nor a list of thread and hole feature names. The design keeps them cosmetic; a thread that\ncannot be modelled stays cosmetic in the file, with a warning. Refused for design JSON,\nwhich writes the design as it is. Default: none."
}
```

#### Value pair 12: ` /properties/purpose/description `

**0.61.0**

```json
"OpenUSD only: what the file is for. `interchange` (for another CAD program: each body's\nexact shape beside its mesh) or `distribution` (for a viewer or a game engine: meshes only,\nwith the pictures shown on the model). `exact_brep` and `images` override it. Default:\ninterchange."
```

**0.73.0**

```json
"OpenUSD only: what the file is for. `interchange` (for another CAD program: each body's\nexact shape beside its mesh, Z up) or `distribution` (for a viewer, such as AR Quick Look on\nan iPhone, or a game engine: meshes only, with the pictures shown on the model, a grey\nmaterial on each body with no colour, Y up unless `physics` is written). `exact_brep` and\n`images` override what it holds. Default: interchange."
```

#### Value pair 14: ` /properties/tendons `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "type": "null"
    },
    {
      "type": "boolean"
    },
    {
      "items": {
        "minLength": 1,
        "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    }
  ],
  "default": null,
  "description": "MJCF only: the cable routes written as spatial tendons through a site at each anchor: true\nfor every route, or a list of route names. Default: none."
}
```

#### Value pair 15: ` /properties/visible_only `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "True writes only the bodies the view shows, leaving hidden bodies out; when a body is\nhidden, a design with components is written flat, as with `bodies`. Refused with a\nnon-empty `bodies`, when no body is visible, for an exporter plugin, and for design JSON,\nURDF, MJCF and SDF. Default: false, every body.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ExportResult/properties/ap242_edition ` | **Not present** | `` {"description": "STEP with `ap242_edition`: the edition the file declares.", "format": "uint8", "maximum": 255, "minimum": 0, "type": ["integer", "null"]} `` |
| ` /$defs/ExportResult/properties/modelled_threads ` | See value pair 2 | See value pair 2 |
| ` /$defs/ExportedFile/properties/modelled_threads ` | **Not present** | `` {"description": "`file.export` with `model_threads`: how many thread features were modelled in the copy the\nexporter wrote from (#24613).", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /$defs/MjcfExportResult/properties/modelled_threads ` | See value pair 4 | See value pair 4 |
| ` /$defs/PmiWritten/properties/not_written/description ` | ` "Each datum, frame or dimension not written, with why." ` | ` "Each datum, frame or dimension not written, with why, and one line with how many notes\nwere left out (notes are not written to STEP)." ` |
| ` /$defs/SdfExportResult/properties/modelled_threads ` | See value pair 6 | See value pair 6 |
| ` /$defs/UrdfExportResult/properties/modelled_threads ` | See value pair 7 | See value pair 7 |

#### Value pair 2: ` /$defs/ExportResult/properties/modelled_threads `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "`file.export` with `model_threads`: how many thread features were modelled in the copy the\nfile is written from, those on bodies `bodies` leaves out included (a thread does not always\nrecord its body).",
  "format": "uint",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

#### Value pair 4: ` /$defs/MjcfExportResult/properties/modelled_threads `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "`file.export` with `model_threads`: how many thread features were modelled in the copy the\nfiles are written from (the same count as the other formats' replies).",
  "format": "uint",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

#### Value pair 6: ` /$defs/SdfExportResult/properties/modelled_threads `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "`file.export` with `model_threads`: how many thread features were modelled in the copy the\nfiles are written from (the same count as the other formats' replies).",
  "format": "uint",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

#### Value pair 7: ` /$defs/UrdfExportResult/properties/modelled_threads `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "`file.export` with `model_threads`: how many thread features were modelled in the copy the\nfiles are written from (the same count as the other formats' replies).",
  "format": "uint",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
