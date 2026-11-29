{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "file.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-file.export.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/file.export.md)

[Current command](../commands/file.export.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/ExportWriter ` | See value pair 1 | See value pair 1 |
| ` /$defs/SolidsParam ` | See value pair 2 | See value pair 2 |
| ` /$defs/UsdPurpose ` | See value pair 3 | See value pair 3 |
| ` /properties/exact_brep ` | **Not present** | `` {"default": null, "description": "OpenUSD only: write each body's exact shape (B-rep) beside its mesh. Default: from\n`purpose` (true for interchange, false for distribution).", "type": ["boolean", "null"]} `` |
| ` /properties/format/description ` | See value pair 5 | See value pair 5 |
| ` /properties/hierarchy ` | See value pair 6 | See value pair 6 |
| ` /properties/images/description ` | ` "URDF only: also write each picture shown on the model as a textured visual. Default: false." ` | `` "URDF and OpenUSD only: also write each picture shown on the model as a textured visual\n(OpenUSD: in a `.usdz` package). Default: false." `` |
| ` /properties/options ` | **Not present** | ` {"additionalProperties": true, "default": null, "description": "An exporter plugin's options, as its slot declares them. Refused for SolidCraft's own\nformats. Default: the slot's defaults.", "type": ["object", "null"]} ` |
| ` /properties/physics ` | **Not present** | ` {"default": null, "description": "OpenUSD only: also write the joints, the grounded placements and each component's mass as\nOpenUSD physics, for a simulator. Default: false.", "type": ["boolean", "null"]} ` |
| ` /properties/purpose ` | See value pair 10 | See value pair 10 |
| ` /properties/quality/description ` | ` "How closely the mesh follows curved faces (STL, OBJ, 3MF and GLB). Default: standard. Not read\nfor URDF." ` | ` "How closely the mesh follows curved faces (STL, OBJ, 3MF, GLB, OpenUSD and Rhino). Default: standard. Not read\nfor URDF." ` |
| ` /properties/render_setup ` | **Not present** | `` {"default": null, "description": "OpenUSD only: the saved render setup whose image textures a `.usdz` package holds.\nDefault: none, each body written with its look.", "type": ["string", "null"]} `` |
| ` /properties/solids ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/SolidsParam"}, {"type": "null"}], "description": "ASCII STL (`stla`) only: `face` writes one named solid for each B-rep face, as\n`file.export_stl` has it; refused for the other formats. Default: body."} `` |
| ` /properties/writer ` | See value pair 14 | See value pair 14 |

#### Value pair 1: ` /$defs/ExportWriter `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "Which program writes a STEP or IGES file.",
  "oneOf": [
    {
      "const": "solidcraft",
      "description": "SolidCraft's own STEP and IGES writers (the default).",
      "type": "string"
    },
    {
      "const": "cadmpeg",
      "description": "cadmpeg's, from the design written into its neutral model.",
      "type": "string"
    }
  ]
}
```

#### Value pair 2: ` /$defs/SolidsParam `

**0.45.0**

Not present.

**0.48.1**

```json
{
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
}
```

#### Value pair 3: ` /$defs/UsdPurpose `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "What an OpenUSD file is for: the defaults of what it holds.",
  "oneOf": [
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
}
```

#### Value pair 5: ` /properties/format/description `

**0.45.0**

```json
"The format: stl, stla, obj, step, 3mf, 3mf-tagged, glb, urdf, sdf or json, or a file name\nwhose extension names it. Default: from the path's extension."
```

**0.48.1**

```json
"The format: stl, stla, obj, step, 3mf, 3mf-tagged, glb, usd, 3dm, urdf, sdf or json, or a\nfile name whose extension names it, or an installed exporter plugin as `plugin_id.entry`\n(`plugin.list`'s `exporters`). Default: from the path's extension; an extension SolidCraft\ndoes not write goes to the exporter plugin that claims it."
```

#### Value pair 6: ` /properties/hierarchy `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "default": null,
  "description": "GLB only: true writes each component occurrence as a node named after it, holding its\npart's bodies in the part's frame, so a viewer can move each part on its own; false writes\nevery body directly under the root in world coordinates, named as the model names it (as\nSolidCraft 0.40 did). Default: true. Not read for the other formats.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 10: ` /properties/purpose `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/UsdPurpose"
    },
    {
      "type": "null"
    }
  ],
  "description": "OpenUSD only: what the file is for. `interchange` (for another CAD program: each body's\nexact shape beside its mesh) or `distribution` (for a viewer or a game engine: meshes only,\nwith the pictures shown on the model). `exact_brep` and `images` override it. Default:\ninterchange."
}
```

#### Value pair 14: ` /properties/writer `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/ExportWriter"
    },
    {
      "type": "null"
    }
  ],
  "description": "STEP and IGES only: which program writes the file. Default: solidcraft, SolidCraft's own\nwriters; cadmpeg writes it from the design through cadmpeg's neutral model (STEP AP242 with\nthe components, IGES 5.3 with each body where the design shows it), with warnings for what\nit leaves out. Refused for the other formats."
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/ExportResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ExportResult/properties/format/description ` | `` "The format written: Step, StlBinary, ThreeMf or Obj (and for `file.export` and\n`file.save_mesh` also StlAscii or ThreeMfTagged, and for `file.export` also Design and Glb)." `` | `` "The format written: Step, StlBinary, ThreeMf or Obj (and for `file.export` and\n`file.save_mesh` also StlAscii or ThreeMfTagged, and for `file.export` also Design, Glb, Usd\nand Rhino)." `` |
| ` /$defs/ExportedFile ` | See value pair 3 | See value pair 3 |
| ` /$defs/SdfExportResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/UrdfExportResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /anyOf ` | See value pair 6 | See value pair 6 |

#### Value pair 3: ` /$defs/ExportedFile `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "What an exporter plugin wrote: `file.export` with a format an exporter plugin writes.",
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
      "description": "The exporter that wrote it, as `plugin_id.entry`.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The file written.",
      "type": "string"
    },
    "plugin": {
      "description": "That exporter plugin's name.",
      "type": "string"
    },
    "warnings": {
      "description": "The slot asks for the design's plugin data, which no export passes yet: a note saying so.",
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
    "plugin"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /anyOf `

**0.45.0**

```json
[
  {
    "$ref": "#/$defs/ExportResult",
    "description": "STL, OBJ, STEP, 3MF, GLB or design JSON."
  },
  {
    "$ref": "#/$defs/UrdfExportResult",
    "description": "URDF."
  },
  {
    "$ref": "#/$defs/SdfExportResult",
    "description": "A Gazebo model folder (SDF)."
  }
]
```

**0.48.1**

```json
[
  {
    "$ref": "#/$defs/ExportResult",
    "description": "STL, OBJ, STEP, 3MF, GLB or design JSON."
  },
  {
    "$ref": "#/$defs/UrdfExportResult",
    "description": "URDF."
  },
  {
    "$ref": "#/$defs/ExportedFile",
    "description": "A format an exporter plugin writes."
  },
  {
    "$ref": "#/$defs/SdfExportResult",
    "description": "A Gazebo model folder (SDF)."
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
