{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "file.export_obj — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-file.export_obj.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export_obj.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/CurvedFacesParam ` | See value pair 1 | See value pair 1 |
| ` /$defs/FlatFacesParam/oneOf ` | See value pair 2 | See value pair 2 |
| ` /properties/curved_faces ` | See value pair 3 | See value pair 3 |
| ` /properties/visible_only ` | **Not present** | `` {"default": null, "description": "True writes only the bodies the view shows, leaving hidden bodies out. Refused with a\nnon-empty `bodies`, and when no body is visible. Default: false, every body.", "type": ["boolean", "null"]} `` |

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

#### Value pair 3: ` /properties/curved_faces `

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
  "description": "How the curved faces are meshed: shaped (refined to the chord, then shaped to a smallest\nangle of 25 degrees) or chord (refined to the chord alone; far fewer triangles on narrow\nor long faces, within the chord asked). Default: shaped."
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/PmiWritten/properties/not_written/description ` | ` "Each datum, frame or dimension not written, with why." ` | ` "Each datum, frame or dimension not written, with why, and one line with how many notes\nwere left out (notes are not written to STEP)." ` |
| ` /properties/ap242_edition ` | **Not present** | `` {"description": "STEP with `ap242_edition`: the edition the file declares.", "format": "uint8", "maximum": 255, "minimum": 0, "type": ["integer", "null"]} `` |
| ` /properties/modelled_threads ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /properties/modelled_threads `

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

Native metadata comparison only; runtime compatibility is not verified.
