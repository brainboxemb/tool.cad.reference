{
  "referenceBackend": "solidcraft",
  "referenceCategory": "occurrence",
  "referenceKind": "command",
  "referenceVersion": "0.74.0",
  "title": "occurrence.properties",
  "type": "reference",
  "url": "/solidcraft/0.74.0/commands/occurrence.properties.html"
}

[Registry JSON](../../../../solidcraft/0.74.0/commands/occurrence.properties.json) · [Exact engine.describe JSON](../../../../solidcraft/0.74.0/describe/occurrence.properties.json)

## Input JSON Schema

Measure an occurrence where its placement puts it, in world coordinates, with what is inside it unless \`descendants\` is false: material-aware mass and centre of mass, and volume, density and inertia for closed, consistently oriented bodies, with totals and principal moments. Pending moves are included. The design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | [` OccurrenceRef `](#input-json-schema-type-occurrenceref) | Yes | The occurrence, by id or name. |  |
| ` about ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | A point in mm, also given the total inertia about it (\`total.inertia\_about\`). |  |
| ` descendants ` | ` boolean ` | No | Include the placements inside it. Default: \`true\`. |  |
| ` path ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) | No | The occurrence's exact placement, as occurrence ids from the top of the design (1 to 64), ending in \`occurrence\`. Needed when it is nested under several instances. |  |
| ` with ` | ` array \| null ` | No | Other placements measured together with this one (at most 256), each as occurrence ids from the top of the design: \`bodies\` and \`total\` then cover them all, and \`placements\` has a row for each. A placement inside another of them is refused. |  |


### Structure: ` about `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` with `

- ` Array item ` — [` OccurrencePath `](#input-json-schema-type-occurrencepath)

### Referenced types

#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type OccurrenceRef

` number \| string `

An occurrence's id (a number) or its name.


#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "OccurrencePath": {
      "description": "An exact placement path: 1 to 64 occurrence ids from the root down.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    },
    "OccurrenceRef": {
      "description": "An occurrence's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Measure an occurrence where its placement puts it, in world coordinates, with what is inside\nit unless `descendants` is false: material-aware mass and centre of mass, and volume, density\nand inertia for closed, consistently oriented bodies, with totals and principal moments.\nPending moves are included. The design is not changed.",
  "properties": {
    "about": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point in mm, also given the total inertia about it (`total.inertia_about`)."
    },
    "descendants": {
      "description": "Include the placements inside it. Default: `true`.",
      "type": "boolean"
    },
    "occurrence": {
      "$ref": "#/$defs/OccurrenceRef",
      "description": "The occurrence, by id or name."
    },
    "path": {
      "$ref": "#/$defs/OccurrencePath",
      "description": "The occurrence's exact placement, as occurrence ids from the top of the design (1 to 64),\nending in `occurrence`. Needed when it is nested under several instances."
    },
    "with": {
      "description": "Other placements measured together with this one (at most 256), each as occurrence ids\nfrom the top of the design: `bodies` and `total` then cover them all, and `placements`\nhas a row for each. A placement inside another of them is refused.",
      "items": {
        "$ref": "#/$defs/OccurrencePath"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "required": [
    "occurrence"
  ],
  "title": "OccurrencePropertiesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`occurrence.properties\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of ([` BodyProperties `](#output-json-schema-type-bodyproperties)) | Yes | The bodies measured. A body that could not be measured (a degenerate or zero-volume body: "nonpositive mass or volume") is not listed: \`unmeasured\_bodies\` and \`warnings\` name it. |  |
| ` body_count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` coordinate_frame ` | ` string ` | Yes | Always \`world\`. |  |
| ` descendants ` | ` boolean ` | Yes | Whether what is inside the placement is included. |  |
| ` name ` | ` string \| null ` | Yes | Its name. |  |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` path ` | ` array ` of (` integer `) | Yes | The placement measured, as occurrence ids from the top; empty for the design. |  |
| ` placement_count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` total ` | [` TotalProperties `](#output-json-schema-type-totalproperties) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` placement ` | [` OccurrencePlacement `](#output-json-schema-type-occurrenceplacement) \| ` null ` | No | Where it sits, in its parent and in the world, pending moves included. |  |
| ` placements ` | ` array ` of ([` PlacementRow `](#output-json-schema-type-placementrow)) | No | With \`with\`: one row per placement measured, this one first. Left out otherwise. |  |
| ` unmeasured_bodies ` | ` array ` of (` string `) | No | The bodies left out of every figure because the kernel could not measure them (not counted in \`total.open\_bodies\_skipped\`). Omitted when there are none. |  |
| ` warnings ` | ` array ` of (` string `) | No | What was left out and why, one line per body that could not be measured. Omitted when every body measured. |  |


### Structure: ` bodies `

- ` Array item ` — [` BodyProperties `](#output-json-schema-type-bodyproperties)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` path `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` placement `

- ` anyOf 1 ` — [` OccurrencePlacement `](#output-json-schema-type-occurrenceplacement)
- ` anyOf 2 ` — ` null `

### Structure: ` placements `

- ` Array item ` — [` PlacementRow `](#output-json-schema-type-placementrow)

### Structure: ` unmeasured_bodies `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type BodyProperties

` object `

One body's measurements at one placement. Volume, density, mass, centre of mass and inertia are null for a body that is not closed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` bbox ` | [` BoundingBox `](#output-json-schema-type-boundingbox) | Yes |  |  |
| ` center_of_mass ` | ` array \| null ` | Yes | Its centre of mass, in world coordinates (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` closed ` | ` boolean ` | Yes | Whether it is closed and consistently oriented. |  |
| ` component ` | ` integer ` | Yes | The component it belongs to, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` density_g_cm3 ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` inertia_g_mm2 ` | ` array \| null ` | Yes | The inertia tensor about its centre of mass, in world axes (g·mm²). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` mass_g ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` material ` | ` string ` | Yes | Its material's name. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` path ` | ` array ` of (` integer `) | Yes | The placement it is measured at, as occurrence ids from the top. |  |
| ` volume_mm3 ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BoundingBox

` object `

A body's box, in world coordinates (mm).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InertiaAbout

` object `

The inertia about the point \`about\` asked for.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` inertia_g_mm2 ` | ` array \| null ` | Yes | The total inertia tensor about it (g·mm²); null when it is not known. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` point ` | ` array ` of (` number `) | Yes | The point, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OccurrencePlacement

` object `

Where an occurrence sits: in its parent component and in the world.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` in_parent ` | [` PlacementPose `](#output-json-schema-type-placementpose) | Yes | Its own placement, in the component it is placed in. |  |
| ` world ` | [` PlacementPose `](#output-json-schema-type-placementpose) | Yes | Its placement in the world: every placement above it applied. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PlacementPose

` object `

Where an occurrence sits in one frame, in the forms \`occurrence.move\` takes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_deg ` | ` number ` | Yes | The turn about \`axis\`, in degrees, from 0 to 180. | format: ` "double" ` |
| ` axis ` | ` array ` of (` number `) | Yes | The unit axis of its turn from the frame's axes. No turn: +Z. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` matrix ` | ` array ` of (` array ` of (` number `)) | Yes | The same placement as three rows of four: the rotation, with the translation in the last column of each row. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` position ` | ` array ` of (` number `) | Yes | Its origin, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PlacementRow

` object `

One of the placements \`occurrence.properties\` measured together (\`with\`): what its bodies add to the totals.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number ` | Yes | The area of all its bodies (mm²). | format: ` "double" ` |
| ` body_count ` | ` integer ` | Yes | How many bodies were measured under it. | minimum: ` 0 `; format: ` "uint" ` |
| ` mass_g ` | ` number ` | Yes | The mass of its closed bodies (g). | format: ` "double" ` |
| ` name ` | ` string \| null ` | Yes | Its name. |  |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` path ` | ` array ` of (` integer `) | Yes | Its placement, as occurrence ids from the top. |  |
| ` volume_mm3 ` | ` number ` | Yes | The volume of its closed bodies (mm³). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TotalProperties

` object `

The totals of a physical-properties measurement, over the closed bodies unless said.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number ` | Yes | The area of all bodies, closed or not. | format: ` "double" ` |
| ` bbox ` | [` BoundingBox `](#output-json-schema-type-boundingbox) \| ` null ` | Yes | The box around all bodies; null when there are none. |  |
| ` center_of_mass ` | ` array \| null ` | Yes | The centre of mass (mm); null when the mass is zero. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` edges ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` faces ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` first_moment_g_mm ` | ` array ` of (` number `) | Yes | Mass times centre of mass (g·mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` inertia_g_mm2 ` | ` array \| null ` | Yes | The inertia tensor about the centre of mass, in world axes (g·mm²); null when it is not known. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` mass_g ` | ` number ` | Yes |  | format: ` "double" ` |
| ` open_bodies_skipped ` | ` integer ` | Yes | How many open bodies are left out of the volume and mass totals. | minimum: ` 0 `; format: ` "uint" ` |
| ` principal_axes ` | ` array \| null ` | Yes | The principal axes: unit vectors, right-handed. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` principal_moments_g_mm2 ` | ` array \| null ` | Yes | The principal moments, smallest first (g·mm²). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` vertices ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` volume_mm3 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` inertia_about ` | [` InertiaAbout `](#output-json-schema-type-inertiaabout) \| ` null ` | No | With \`about\`: the inertia about that point. |  |
| ` inertia_omitted_bodies ` | ` array ` of (` string `) | No | The closed bodies whose inertia is unknown; omitted when there are none. |  |
| ` partial_inertia_g_mm2 ` | ` array \| null ` | No | Present only when \`inertia\_g\_mm2\` is null because some closed bodies' meshes do not close (\`inertia\_omitted\_bodies\` names them): the tensor of the closed bodies whose inertia is known, in world axes (g·mm²), about the same point as \`inertia\_g\_mm2\` would be (the centre of mass of ALL the closed bodies, the omitted ones included). The full tensor is this one plus the omitted bodies' own terms about that point. Never a substitute for the inertia. | minItems: ` 3 `; maxItems: ` 3 ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BodyProperties": {
      "description": "One body's measurements at one placement. Volume, density, mass, centre of mass and inertia\nare null for a body that is not closed.",
      "properties": {
        "area_mm2": {
          "format": "double",
          "type": "number"
        },
        "bbox": {
          "$ref": "#/$defs/BoundingBox"
        },
        "center_of_mass": {
          "description": "Its centre of mass, in world coordinates (mm).",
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
        "closed": {
          "description": "Whether it is closed and consistently oriented.",
          "type": "boolean"
        },
        "component": {
          "description": "The component it belongs to, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "density_g_cm3": {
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
        "inertia_g_mm2": {
          "description": "The inertia tensor about its centre of mass, in world axes (g·mm²).",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "mass_g": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "material": {
          "description": "Its material's name.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "path": {
          "description": "The placement it is measured at, as occurrence ids from the top.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "volume_mm3": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "name",
        "component",
        "path",
        "material",
        "closed",
        "density_g_cm3",
        "mass_g",
        "volume_mm3",
        "area_mm2",
        "center_of_mass",
        "inertia_g_mm2",
        "bbox"
      ],
      "type": "object"
    },
    "BoundingBox": {
      "description": "A body's box, in world coordinates (mm).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "min": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "min",
        "max"
      ],
      "type": "object"
    },
    "InertiaAbout": {
      "description": "The inertia about the point `about` asked for.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "inertia_g_mm2": {
          "description": "The total inertia tensor about it (g·mm²); null when it is not known.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "point": {
          "description": "The point, in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "point",
        "inertia_g_mm2"
      ],
      "type": "object"
    },
    "OccurrencePlacement": {
      "description": "Where an occurrence sits: in its parent component and in the world.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "in_parent": {
          "$ref": "#/$defs/PlacementPose",
          "description": "Its own placement, in the component it is placed in."
        },
        "world": {
          "$ref": "#/$defs/PlacementPose",
          "description": "Its placement in the world: every placement above it applied."
        }
      },
      "required": [
        "in_parent",
        "world"
      ],
      "type": "object"
    },
    "PlacementPose": {
      "description": "Where an occurrence sits in one frame, in the forms `occurrence.move` takes.",
      "properties": {
        "angle_deg": {
          "description": "The turn about `axis`, in degrees, from 0 to 180.",
          "format": "double",
          "type": "number"
        },
        "axis": {
          "description": "The unit axis of its turn from the frame's axes. No turn: +Z.",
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
        "matrix": {
          "description": "The same placement as three rows of four: the rotation, with the translation in the last\ncolumn of each row.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 4,
            "minItems": 4,
            "type": "array"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "position": {
          "description": "Its origin, in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "position",
        "axis",
        "angle_deg",
        "matrix"
      ],
      "type": "object"
    },
    "PlacementRow": {
      "description": "One of the placements `occurrence.properties` measured together (`with`): what its bodies\nadd to the totals.",
      "properties": {
        "area_mm2": {
          "description": "The area of all its bodies (mm²).",
          "format": "double",
          "type": "number"
        },
        "body_count": {
          "description": "How many bodies were measured under it.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "mass_g": {
          "description": "The mass of its closed bodies (g).",
          "format": "double",
          "type": "number"
        },
        "name": {
          "description": "Its name.",
          "type": [
            "string",
            "null"
          ]
        },
        "occurrence": {
          "description": "The occurrence, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "path": {
          "description": "Its placement, as occurrence ids from the top.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "volume_mm3": {
          "description": "The volume of its closed bodies (mm³).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "occurrence",
        "path",
        "name",
        "body_count",
        "mass_g",
        "volume_mm3",
        "area_mm2"
      ],
      "type": "object"
    },
    "TotalProperties": {
      "description": "The totals of a physical-properties measurement, over the closed bodies unless said.",
      "properties": {
        "area_mm2": {
          "description": "The area of all bodies, closed or not.",
          "format": "double",
          "type": "number"
        },
        "bbox": {
          "anyOf": [
            {
              "$ref": "#/$defs/BoundingBox"
            },
            {
              "type": "null"
            }
          ],
          "description": "The box around all bodies; null when there are none."
        },
        "center_of_mass": {
          "description": "The centre of mass (mm); null when the mass is zero.",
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
        "edges": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "faces": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "first_moment_g_mm": {
          "description": "Mass times centre of mass (g·mm).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "inertia_about": {
          "anyOf": [
            {
              "$ref": "#/$defs/InertiaAbout"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `about`: the inertia about that point."
        },
        "inertia_g_mm2": {
          "description": "The inertia tensor about the centre of mass, in world axes (g·mm²); null when it is not known.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "inertia_omitted_bodies": {
          "description": "The closed bodies whose inertia is unknown; omitted when there are none.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "mass_g": {
          "format": "double",
          "type": "number"
        },
        "open_bodies_skipped": {
          "description": "How many open bodies are left out of the volume and mass totals.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "partial_inertia_g_mm2": {
          "description": "Present only when `inertia_g_mm2` is null because some closed bodies' meshes do not close\n(`inertia_omitted_bodies` names them): the tensor of the closed bodies whose inertia is\nknown, in world axes (g·mm²), about the same point as `inertia_g_mm2` would be (the centre\nof mass of ALL the closed bodies, the omitted ones included). The full tensor is this one\nplus the omitted bodies' own terms about that point. Never a substitute for the inertia.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "principal_axes": {
          "description": "The principal axes: unit vectors, right-handed.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "principal_moments_g_mm2": {
          "description": "The principal moments, smallest first (g·mm²).",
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
        "vertices": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "volume_mm3": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "open_bodies_skipped",
        "volume_mm3",
        "area_mm2",
        "mass_g",
        "center_of_mass",
        "first_moment_g_mm",
        "inertia_g_mm2",
        "principal_moments_g_mm2",
        "principal_axes",
        "bbox",
        "faces",
        "edges",
        "vertices"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `occurrence.properties` returns.",
  "properties": {
    "bodies": {
      "description": "The bodies measured. A body that could not be measured (a degenerate or zero-volume\nbody: \"nonpositive mass or volume\") is not listed: `unmeasured_bodies` and `warnings`\nname it.",
      "items": {
        "$ref": "#/$defs/BodyProperties"
      },
      "type": "array"
    },
    "body_count": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "coordinate_frame": {
      "description": "Always `world`.",
      "type": "string"
    },
    "descendants": {
      "description": "Whether what is inside the placement is included.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "Its name.",
      "type": [
        "string",
        "null"
      ]
    },
    "occurrence": {
      "description": "The occurrence, by id.",
      "format": "uint64",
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
      "description": "The placement measured, as occurrence ids from the top; empty for the design.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "placement": {
      "anyOf": [
        {
          "$ref": "#/$defs/OccurrencePlacement"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where it sits, in its parent and in the world, pending moves included."
    },
    "placement_count": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "placements": {
      "description": "With `with`: one row per placement measured, this one first. Left out otherwise.",
      "items": {
        "$ref": "#/$defs/PlacementRow"
      },
      "type": "array"
    },
    "total": {
      "$ref": "#/$defs/TotalProperties"
    },
    "unmeasured_bodies": {
      "description": "The bodies left out of every figure because the kernel could not measure them (not\ncounted in `total.open_bodies_skipped`). Omitted when there are none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warnings": {
      "description": "What was left out and why, one line per body that could not be measured. Omitted when\nevery body measured.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "occurrence",
    "name",
    "path",
    "coordinate_frame",
    "descendants",
    "placement_count",
    "body_count",
    "bodies",
    "total"
  ],
  "title": "OccurrencePropertiesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrence: id or name; path?: [occurrence ids] (required if nested under multiple instances); descendants?: bool (default true); about?: [x, y, z] (mm); with?: [[occurrence ids]…] (other placements measured together with this one, each a path from the top: bodies and total cover them all and placements has a row for each, with its mass, volume and area). Physical properties of this placement in world coordinates, including pending moves; volume, density, mass, center of mass and inertia_g_mm2 only for closed, consistently oriented bodies; total.open_bodies_skipped counts open bodies excluded from volume/mass totals; bodies the kernel cannot measure are left out and named in unmeasured_bodies and warnings; total inertia as in component.properties. A placement inside it that counts as a reference (its occurrence's bom_type, else its component's) adds nothing, nor does anything inside that; this placement counts whatever its type. placement: where the occurrence sits, in_parent and world, each {position (mm), axis, angle_deg, matrix (the 3×4 rows occurrence.move takes)}
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "occurrence.properties",
  "label": "Occurrence Physical Properties",
  "panel": "",
  "params": "occurrence: id or name; path?: [occurrence ids] (required if nested under multiple instances); descendants?: bool (default true); about?: [x, y, z] (mm); with?: [[occurrence ids]…] (other placements measured together with this one, each a path from the top: bodies and total cover them all and placements has a row for each, with its mass, volume and area). Physical properties of this placement in world coordinates, including pending moves; volume, density, mass, center of mass and inertia_g_mm2 only for closed, consistently oriented bodies; total.open_bodies_skipped counts open bodies excluded from volume/mass totals; bodies the kernel cannot measure are left out and named in unmeasured_bodies and warnings; total inertia as in component.properties. A placement inside it that counts as a reference (its occurrence's bom_type, else its component's) adds nothing, nor does anything inside that; this placement counts whatever its type. placement: where the occurrence sits, in_parent and world, each {position (mm), axis, angle_deg, matrix (the 3×4 rows occurrence.move takes)}",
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
| 0.74.0 (current) | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
