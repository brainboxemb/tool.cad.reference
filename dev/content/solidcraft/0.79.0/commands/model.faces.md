{
  "referenceBackend": "solidcraft",
  "referenceCategory": "model",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "model.faces",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/model.faces.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/model.faces.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/model.faces.json)

## Input JSON Schema

List a body's edges or faces, with what picks each one.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name. |  |
| ` at ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | A feature, by id or name: list the body as it was right after that feature, from the state the history holds, without moving the history marker. Not past the history marker. Default: the body at the history marker. |  |


### Structure: ` at `

- ` anyOf 1 ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List a body's edges or faces, with what picks each one.",
  "properties": {
    "at": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdOrName"
        },
        {
          "type": "null"
        }
      ],
      "description": "A feature, by id or name: list the body as it was right after that feature, from the\nstate the history holds, without moving the history marker. Not past the history marker.\nDefault: the body at the history marker."
    },
    "body": {
      "description": "The body, by name.",
      "type": "string"
    }
  },
  "required": [
    "body"
  ],
  "title": "BodyListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`model.faces\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` faces ` | ` array ` of ([` ModelFace `](#output-json-schema-type-modelface)) | Yes | Its faces, in the kernel's order. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` faces `

- ` Array item ` — [` ModelFace `](#output-json-schema-type-modelface)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FaceCone

` object `

A conical face's apex, axis and half-angle, in the design's world coordinates.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` apex ` | ` array ` of (` number `) | Yes | The apex, where the cone narrows to a point (mm, world coordinates). It may lie off the face, as a frustum's does. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` axis ` | ` array ` of (` number `) | Yes | The axis direction, a unit vector from the apex into the cone (towards its wide end). Its sign is defined: two cones that open the same way have the same axis. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` half_angle_deg ` | ` number ` | Yes | The half-angle between the axis and the cone's side (degrees, more than 0 and less than 90). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FaceCylinder

` object `

A cylindrical face's axis and radius.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | The axis direction, a unit vector. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes | A point on the axis. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` radius ` | ` number ` | Yes | The radius (mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FaceSphere

` object `

A spherical face's centre and radius, in the design's world coordinates.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | ` array ` of (` number `) | Yes | The sphere's centre (mm, world coordinates). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` radius ` | ` number ` | Yes | The radius (mm, more than 0). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FaceTorus

` object `

A toroidal face's centre, axis and radii, in the design's world coordinates.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | The axis the ring turns about, a unit vector. Its sign is not defined: compare two tori's axes up to sign (\`\|a · b\|\` near 1). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` center ` | ` array ` of (` number `) | Yes | The centre of the ring (mm, world coordinates). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` major ` | ` number ` | Yes | The major radius: from the axis to the centre of the tube (mm, more than 0). | format: ` "double" ` |
| ` minor ` | ` number ` | Yes | The minor radius: the tube's (mm, more than 0). Usually less than \`major\`; a face held as a tube that reaches the axis can have it larger. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ModelFace

` object `

One face of a body.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area ` | ` number ` | Yes | Its area (mm²). | format: ` "double" ` |
| ` centroid ` | ` array ` of (` number `) | Yes | Its centroid, which isn't always on the face. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` exact ` | ` boolean ` | Yes | Whether the name follows the face's exact history; \`false\` when it was worked out from the geometry, which an edit earlier in the timeline can fool. |  |
| ` index ` | ` integer ` | Yes | Its index, which changes when the body is rebuilt differently. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string \| null ` | Yes | Its name: what \`face.delete\`, \`sheet.convert\`'s \`face\`, \`solid.shell\` and others take in place of a point. \`null\` when it has none. |  |
| ` plane_normal ` | ` array \| null ` | Yes | Its outward unit normal if it is planar (measured on its display triangles; see \`surface\_type\`), else \`null\`. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` point ` | ` array \| null ` | Yes | A point on the face that picks it; \`null\` when none was found. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` surface_type ` | [` SurfaceType `](#output-json-schema-type-surfacetype) | Yes | The kind of surface the face lies on, as the kernel recognises it. The analytic kinds carry their data in a field of their own: \`cylinder\` in \`cylinder\`, \`cone\` in \`cone\`, \`sphere\` in \`sphere\`, \`torus\` in \`torus\`; each of these is always present on a face of its kind and absent on every other face. A rounded edge or corner reports the surface it is (a constant round between two planes is a \`cylinder\`, the corner where three equal rounds meet a \`sphere\`, a round along a circular edge a \`torus\`). \`surface\_type\` and \`plane\_normal\` come from different sources: \`plane\_normal\` is measured on the face's display triangles, so a flat face held as a B-spline (\`spline\`) or a flat mesh body (\`other\`; a mesh body is listed as one face) can have one, and a \`plane\` face with no display triangles has \`null\`. To find flat faces, read \`plane\_normal\`; to find what the kernel holds, read \`surface\_type\`. |  |
| ` cone ` | [` FaceCone `](#output-json-schema-type-facecone) \| ` null ` | No | For a conical face: its apex, axis and half-angle. |  |
| ` cylinder ` | [` FaceCylinder `](#output-json-schema-type-facecylinder) \| ` null ` | No | For a cylindrical face: its axis and radius. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` sphere ` | [` FaceSphere `](#output-json-schema-type-facesphere) \| ` null ` | No | For a spherical face (a whole sphere, a part of one, or the corner patch where three equal rounds meet): its centre and radius. |  |
| ` torus ` | [` FaceTorus `](#output-json-schema-type-facetorus) \| ` null ` | No | For a toroidal face (a torus, or a constant round along a circular edge): its centre, axis and radii. |  |


#### Output JSON Schema type SurfaceType

` "plane" ` \| ` "cylinder" ` \| ` "cone" ` \| ` "sphere" ` \| ` "torus" ` \| ` "spline" ` \| ` "other" `

The kind of surface a face lies on.

- ` oneOf 1 ` — ` "plane" `: A face on a plane; \`plane\_normal\` is its outward normal (\`null\` when the face has no display triangles).
- ` oneOf 2 ` — ` "cylinder" `: A face on a cylinder; \`cylinder\` gives its axis and radius.
- ` oneOf 3 ` — ` "cone" `: A face on a cone; \`cone\` gives its apex, axis and half-angle.
- ` oneOf 4 ` — ` "sphere" `: A face on a sphere; \`sphere\` gives its centre and radius.
- ` oneOf 5 ` — ` "torus" `: A face on a torus; \`torus\` gives its centre, axis and radii.
- ` oneOf 6 ` — ` "spline" `: A face the kernel holds as a B-spline or NURBS surface (a loft, a fitted or imported surface) and does not recognise as one of the kinds above; no data of its own. The kernel's label is read, not the face's shape: a flat face held as a B-spline is a \`spline\` (its \`plane\_normal\` says it is flat).
- ` oneOf 7 ` — ` "other" `: Anything else, with no data of its own: a variable or curvature-continuous round or a sweep held by its definition; a face held as a revolved profile, even one whose profile is a line or an arc (such a face, as a STEP file's surface of revolution often is, is not read as a cone, cylinder, sphere or torus); a plane, cylinder, cone, sphere or torus face whose outward side or numbers the kernel could not read; a face of a mesh body.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "FaceCone": {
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
    },
    "FaceCylinder": {
      "description": "A cylindrical face's axis and radius.",
      "properties": {
        "axis": {
          "description": "The axis direction, a unit vector.",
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
        "origin": {
          "description": "A point on the axis.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "radius": {
          "description": "The radius (mm).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "origin",
        "axis",
        "radius"
      ],
      "type": "object"
    },
    "FaceSphere": {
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
    },
    "FaceTorus": {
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
    },
    "ModelFace": {
      "description": "One face of a body.",
      "properties": {
        "area": {
          "description": "Its area (mm²).",
          "format": "double",
          "type": "number"
        },
        "centroid": {
          "description": "Its centroid, which isn't always on the face.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "cone": {
          "anyOf": [
            {
              "$ref": "#/$defs/FaceCone"
            },
            {
              "type": "null"
            }
          ],
          "description": "For a conical face: its apex, axis and half-angle."
        },
        "cylinder": {
          "anyOf": [
            {
              "$ref": "#/$defs/FaceCylinder"
            },
            {
              "type": "null"
            }
          ],
          "description": "For a cylindrical face: its axis and radius."
        },
        "exact": {
          "description": "Whether the name follows the face's exact history; `false` when it was worked out from\nthe geometry, which an edit earlier in the timeline can fool.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "Its index, which changes when the body is rebuilt differently.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name: what `face.delete`, `sheet.convert`'s `face`, `solid.shell` and others take in\nplace of a point. `null` when it has none.",
          "type": [
            "string",
            "null"
          ]
        },
        "plane_normal": {
          "description": "Its outward unit normal if it is planar (measured on its display triangles; see\n`surface_type`), else `null`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "point": {
          "description": "A point on the face that picks it; `null` when none was found.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "sphere": {
          "anyOf": [
            {
              "$ref": "#/$defs/FaceSphere"
            },
            {
              "type": "null"
            }
          ],
          "description": "For a spherical face (a whole sphere, a part of one, or the corner patch where three\nequal rounds meet): its centre and radius."
        },
        "surface_type": {
          "$ref": "#/$defs/SurfaceType",
          "description": "The kind of surface the face lies on, as the kernel recognises it. The analytic kinds\ncarry their data in a field of their own: `cylinder` in `cylinder`, `cone` in `cone`,\n`sphere` in `sphere`, `torus` in `torus`; each of these is always present on a face of\nits kind and absent on every other face. A rounded edge or corner reports the surface it\nis (a constant round between two planes is a `cylinder`, the corner where three equal\nrounds meet a `sphere`, a round along a circular edge a `torus`). `surface_type` and\n`plane_normal` come from different sources: `plane_normal` is measured on the face's\ndisplay triangles, so a flat face held as a B-spline (`spline`) or a flat mesh body\n(`other`; a mesh body is listed as one face) can have one, and a `plane` face with no\ndisplay triangles has `null`.\nTo find flat faces, read `plane_normal`; to find what the kernel holds, read\n`surface_type`."
        },
        "torus": {
          "anyOf": [
            {
              "$ref": "#/$defs/FaceTorus"
            },
            {
              "type": "null"
            }
          ],
          "description": "For a toroidal face (a torus, or a constant round along a circular edge): its centre,\naxis and radii."
        }
      },
      "required": [
        "index",
        "name",
        "exact",
        "area",
        "centroid",
        "plane_normal",
        "point",
        "surface_type"
      ],
      "type": "object"
    },
    "SurfaceType": {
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
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `model.faces` returns.",
  "properties": {
    "body": {
      "description": "The body's name.",
      "type": "string"
    },
    "faces": {
      "description": "Its faces, in the kernel's order.",
      "items": {
        "$ref": "#/$defs/ModelFace"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "body",
    "faces"
  ],
  "title": "ModelFaces",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: name, at?: feature id|name (as model.edges' at) → per face: index, name (what face.delete, sheet.convert `face`, solid.shell … take in place of a point), exact, area, centroid (not always on the face), plane_normal, point (a point on the face that picks it), cylinder? ({origin, axis, radius} of a cylindrical face), surface_type (plane|cylinder|cone|sphere|torus|spline|other), cone? ({apex, axis, half_angle_deg}), sphere? ({center, radius}), torus? ({center, axis, major, minor})
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "model.faces",
  "label": "List Faces",
  "panel": "",
  "params": "body: name, at?: feature id|name (as model.edges' at) → per face: index, name (what face.delete, sheet.convert `face`, solid.shell … take in place of a point), exact, area, centroid (not always on the face), plane_normal, point (a point on the face that picks it), cylinder? ({origin, axis, radius} of a cylindrical face), surface_type (plane|cylinder|cone|sphere|torus|spline|other), cone? ({apex, axis, half_angle_deg}), sphere? ({center, radius}), torus? ({center, axis, major, minor})",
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | output: modified |
| 0.45.0 | metadata changed | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
