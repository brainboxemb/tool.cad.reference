{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "file.export_sdf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-file.export_sdf.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export_sdf.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/MeshUrisParam ` | See value pair 1 | See value pair 1 |
| ` /properties/mesh_uris ` | See value pair 2 | See value pair 2 |
| ` /properties/model_uris/description ` | `` "True names each file as `model://<name>/meshes/<file>` (or `textures/`); false relative to\n`model.sdf`. Default: false." `` | `` "Older: true is `mesh_uris: model`, false `relative`; refused when it says otherwise than a\ngiven `mesh_uris`. Default: false." `` |
| ` /properties/simple_collisions ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /$defs/MeshUrisParam `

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

#### Value pair 2: ` /properties/mesh_uris `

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
  "description": "How `model.sdf` names its meshes and images: `relative` to itself; `model`, as\n`model://<folder>/meshes/<file>` (or `textures/`), which Gazebo finds through its resource\npath; `file`, as `file://` and the model folder's full path, which RViz reads; `both`,\n`model.sdf` with `model://` and `model_file_uris.sdf` beside it with `file://`. Default:\nrelative."
}
```

#### Value pair 4: ` /properties/simple_collisions `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "With `kinematics`: each closed body whose collision shape is Automatic collides as the\nbox, cylinder or sphere of least volume round it, fitted along its principal axes or its\ncomponent's axes, which a simulator computes much faster than a mesh. A body given a shape\nkeeps it. Default: false, each closed body collides as its mesh.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/modelled_threads ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/modelled_threads `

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
