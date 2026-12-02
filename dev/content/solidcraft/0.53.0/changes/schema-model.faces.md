{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "model.faces — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-model.faces.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/model.faces.md)

[Current command](../commands/model.faces.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/FaceCone ` | See value pair 1 | See value pair 1 |
| ` /$defs/FaceSphere ` | See value pair 2 | See value pair 2 |
| ` /$defs/FaceTorus ` | See value pair 3 | See value pair 3 |
| ` /$defs/ModelFace/properties/cone ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FaceCone"}, {"type": "null"}], "description": "For a conical face: its apex, axis and half-angle."} ` |
| ` /$defs/ModelFace/properties/plane_normal/description ` | `` "Its outward unit normal if it is planar, else `null`." `` | `` "Its outward unit normal if it is planar (measured on its display triangles; see\n`surface_type`), else `null`." `` |
| ` /$defs/ModelFace/properties/sphere ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FaceSphere"}, {"type": "null"}], "description": "For a spherical face (a whole sphere, a part of one, or the corner patch where three\nequal rounds meet): its centre and radius."} ` |
| ` /$defs/ModelFace/properties/surface_type ` | See value pair 7 | See value pair 7 |
| ` /$defs/ModelFace/properties/torus ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FaceTorus"}, {"type": "null"}], "description": "For a toroidal face (a torus, or a constant round along a circular edge): its centre,\naxis and radii."} ` |
| ` /$defs/ModelFace/required ` | ` ["index", "name", "exact", "area", "centroid", "plane_normal", "point"] ` | ` ["index", "name", "exact", "area", "centroid", "plane_normal", "point", "surface_type"] ` |
| ` /$defs/SurfaceType ` | See value pair 10 | See value pair 10 |

#### Value pair 1: ` /$defs/FaceCone `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "A conical face's apex, axis and half-angle, in the design's world coordinates.",
  "properties": {
    "apex": {
      "description": "The apex, where the cone narrows to a point (mm, world coordinates). It may lie off the\nface, as a frustum's does.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "axis": {
      "description": "The axis direction, a unit vector from the apex into the cone (towards its wide end).\nIts sign is defined: two cones that open the same way have the same axis.",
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
    "half_angle_deg": {
      "description": "The half-angle between the axis and the cone's side (degrees, more than 0 and less\nthan 90).",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "apex",
    "axis",
    "half_angle_deg"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/FaceSphere `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "A spherical face's centre and radius, in the design's world coordinates.",
  "properties": {
    "center": {
      "description": "The sphere's centre (mm, world coordinates).",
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
    "radius": {
      "description": "The radius (mm, more than 0).",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "center",
    "radius"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/FaceTorus `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "A toroidal face's centre, axis and radii, in the design's world coordinates.",
  "properties": {
    "axis": {
      "description": "The axis the ring turns about, a unit vector. Its sign is not defined: compare two\ntori's axes up to sign (`|a · b|` near 1).",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "center": {
      "description": "The centre of the ring (mm, world coordinates).",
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
    "major": {
      "description": "The major radius: from the axis to the centre of the tube (mm, more than 0).",
      "format": "double",
      "type": "number"
    },
    "minor": {
      "description": "The minor radius: the tube's (mm, more than 0). Usually less than `major`; a face held\nas a tube that reaches the axis can have it larger.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "center",
    "axis",
    "major",
    "minor"
  ],
  "type": "object"
}
```

#### Value pair 7: ` /$defs/ModelFace/properties/surface_type `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "$ref": "#/$defs/SurfaceType",
  "description": "The kind of surface the face lies on, as the kernel recognises it. The analytic kinds\ncarry their data in a field of their own: `cylinder` in `cylinder`, `cone` in `cone`,\n`sphere` in `sphere`, `torus` in `torus`; each of these is always present on a face of\nits kind and absent on every other face. A rounded edge or corner reports the surface it\nis (a constant round between two planes is a `cylinder`, the corner where three equal\nrounds meet a `sphere`, a round along a circular edge a `torus`). `surface_type` and\n`plane_normal` come from different sources: `plane_normal` is measured on the face's\ndisplay triangles, so a flat face held as a B-spline (`spline`) or a flat mesh body\n(`other`; a mesh body is listed as one face) can have one, and a `plane` face with no\ndisplay triangles has `null`.\nTo find flat faces, read `plane_normal`; to find what the kernel holds, read\n`surface_type`."
}
```

#### Value pair 10: ` /$defs/SurfaceType `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "The kind of surface a face lies on.",
  "oneOf": [
    {
      "const": "plane",
      "description": "A face on a plane; `plane_normal` is its outward normal (`null` when the face has no\ndisplay triangles).",
      "type": "string"
    },
    {
      "const": "cylinder",
      "description": "A face on a cylinder; `cylinder` gives its axis and radius.",
      "type": "string"
    },
    {
      "const": "cone",
      "description": "A face on a cone; `cone` gives its apex, axis and half-angle.",
      "type": "string"
    },
    {
      "const": "sphere",
      "description": "A face on a sphere; `sphere` gives its centre and radius.",
      "type": "string"
    },
    {
      "const": "torus",
      "description": "A face on a torus; `torus` gives its centre, axis and radii.",
      "type": "string"
    },
    {
      "const": "spline",
      "description": "A face the kernel holds as a B-spline or NURBS surface (a loft, a fitted or imported\nsurface) and does not recognise as one of the kinds above; no data of its own. The\nkernel's label is read, not the face's shape: a flat face held as a B-spline is a\n`spline` (its `plane_normal` says it is flat).",
      "type": "string"
    },
    {
      "const": "other",
      "description": "Anything else, with no data of its own: a variable or curvature-continuous round or a\nsweep held by its definition; a face held as a revolved profile, even one whose profile\nis a line or an arc (such a face, as a STEP file's surface of revolution often is, is\nnot read as a cone, cylinder, sphere or torus); a plane, cylinder, cone, sphere or torus\nface whose outward side or numbers the kernel could not read; a face of a mesh body.",
      "type": "string"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
