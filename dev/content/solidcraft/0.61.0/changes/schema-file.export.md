{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "file.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-file.export.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/FlatFacesParam ` | See value pair 1 | See value pair 1 |
| ` /properties/flat_faces ` | See value pair 2 | See value pair 2 |
| ` /properties/gravity ` | **Not present** | `` {"default": null, "description": "SDF only: false writes `<gravity>false</gravity>` on every link. Default: true.", "type": ["boolean", "null"]} `` |

#### Value pair 1: ` /$defs/FlatFacesParam `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "How a mesh export meshes the faces that lie on a plane (#24520).",
  "oneOf": [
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
}
```

#### Value pair 2: ` /properties/flat_faces `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/FlatFacesParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "STL, 3MF and OBJ only: how the faces on a plane are meshed, shaped (as every curved\nface) or compact (from the face's boundary alone; a box is 12 triangles); refused for the\nother formats. Default: shaped."
}
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/ExportResult/properties/pmi ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/PmiWritten"}, {"type": "null"}], "description": "STEP with `pmi: true`: the semantic PMI written and what was not."} `` |
| ` /$defs/PmiWritten ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/PmiWritten `

**0.57.0**

Not present.

**0.61.0**

```json
{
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
