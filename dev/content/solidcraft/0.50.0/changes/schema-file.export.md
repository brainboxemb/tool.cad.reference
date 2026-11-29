{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "file.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-file.export.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/file.export.md)

[Current command](../commands/file.export.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/bodies/description ` | ` "The bodies to export, by name. Default: every body. Design JSON and URDF export the\ncomplete design, so they refuse a list." ` | ` "The bodies to export, by name. Default: every body. Design JSON, URDF and MJCF export the\ncomplete design, so they refuse a list." ` |
| ` /properties/chord ` | See value pair 3 | See value pair 3 |
| ` /properties/format/description ` | See value pair 4 | See value pair 4 |
| ` /properties/quality/description ` | ` "How closely the mesh follows curved faces (STL, OBJ, 3MF, GLB, OpenUSD and Rhino). Default: standard. Not read\nfor URDF." ` | ` "How closely the mesh follows curved faces (STL, OBJ, 3MF, GLB, OpenUSD, Rhino, URDF and\nSDF). Default: standard." ` |

#### Value pair 1: ` /description `

**0.49.0**

```json
"Export bodies, or the whole design, to a file. `format` names the format; without it the\npath's extension does. STL, OBJ and 3MF take `quality` (and 3MF `objects`); URDF takes\n`mesh_prefix`, `effort`, `velocity`, `mimic`, `place_meshes` and `images` and exports the whole\nassembly; SDF takes `name`, `static`, `model_uris` and `quality` and writes a model folder;\ndesign JSON the complete document."
```

**0.50.0**

```json
"Export bodies, or the whole design, to a file. `format` names the format; without it the\npath's extension does. STL, OBJ and 3MF take `quality` or `chord` (and 3MF `objects`); URDF takes\n`mesh_prefix`, `effort`, `velocity`, `mimic`, `place_meshes`, `images`, `quality` and `chord` and, as MJCF does, exports the whole\nassembly; SDF takes `name`, `static`, `model_uris`, `quality` and `chord` and writes a model folder;\ndesign JSON the complete document."
```

#### Value pair 3: ` /properties/chord `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "default": null,
  "description": "Instead of `quality`, for the same formats: one chord tolerance for every body, in mm,\nfrom 0.001 to 1000. Refused with `quality`. Default: none, `quality` decides.",
  "maximum": 1000.0,
  "minimum": 0.001,
  "type": [
    "number",
    "null"
  ]
}
```

#### Value pair 4: ` /properties/format/description `

**0.49.0**

```json
"The format: stl, stla, obj, step, 3mf, 3mf-tagged, glb, usd, 3dm, urdf, sdf or json, or a\nfile name whose extension names it, or an installed exporter plugin as `plugin_id.entry`\n(`plugin.list`'s `exporters`). Default: from the path's extension; an extension SolidCraft\ndoes not write goes to the exporter plugin that claims it."
```

**0.50.0**

```json
"The format: stl, stla, obj, step, 3mf, 3mf-tagged, glb, usd, 3dm, urdf, mjcf, sdf or json,\nor a file name whose extension names it (a `.xml` path alone is not MJCF), or an installed\nexporter plugin as `plugin_id.entry` (`plugin.list`'s `exporters`). Default: from the path's\nextension; an extension SolidCraft does not write goes to the exporter plugin that claims it."
```

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/MjcfExportResult ` | See value pair 1 | See value pair 1 |
| ` /anyOf ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/MjcfExportResult `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "description": "What `file.export_mjcf` returns.",
  "properties": {
    "bodies": {
      "description": "How many bodies (not counting the world), joints and equality constraints the model has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "equalities": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "files": {
      "description": "Every file written, the meshes first and the `.xml` last.",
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
      "description": "Always Mjcf.",
      "type": "string"
    },
    "joints": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The `.xml` file written.",
      "type": "string"
    },
    "warnings": {
      "description": "What the export could not carry over as it is in the design.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "path",
    "format",
    "files",
    "bodies",
    "joints",
    "equalities",
    "warnings"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /anyOf `

**0.49.0**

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

**0.50.0**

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
    "$ref": "#/$defs/MjcfExportResult",
    "description": "MJCF."
  },
  {
    "$ref": "#/$defs/SdfExportResult",
    "description": "A Gazebo model folder (SDF)."
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
