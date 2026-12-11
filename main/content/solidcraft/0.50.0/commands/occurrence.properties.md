{
  "referenceBackend": "solidcraft",
  "referenceCategory": "occurrence",
  "referenceKind": "command",
  "referenceVersion": "0.50.0",
  "title": "occurrence.properties",
  "type": "reference",
  "url": "/solidcraft/0.50.0/commands/occurrence.properties.html"
}

[Registry JSON](../../../../solidcraft/0.50.0/commands/occurrence.properties.json) · [Exact engine.describe JSON](../../../../solidcraft/0.50.0/describe/occurrence.properties.json)

## Input JSON Schema

Measure an occurrence where its placement puts it, in world coordinates, with what is inside it unless \`descendants\` is false: material-aware mass and centre of mass, and volume, density and inertia for closed, consistently oriented bodies, with totals and principal moments. Pending moves are included. The design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | [` OccurrenceRef `](#input-json-schema-type-occurrenceref) | Yes | The occurrence, by id or name. |  |
| ` about ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | A point in mm, also given the total inertia about it (\`total.inertia\_about\`). |  |
| ` descendants ` | ` boolean ` | No | Include the placements inside it. Default: \`true\`. |  |
| ` path ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) | No | The occurrence's exact placement, as occurrence ids from the top of the design (1 to 64), ending in \`occurrence\`. Needed when it is nested under several instances. |  |


### Structure: ` about `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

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
| ` bodies ` | ` array ` of ([` BodyProperties `](#output-json-schema-type-bodyproperties)) | Yes |  |  |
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


### Structure: ` bodies `

- ` Array item ` — [` BodyProperties `](#output-json-schema-type-bodyproperties)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` path `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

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
    "placement_count": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "total": {
      "$ref": "#/$defs/TotalProperties"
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
occurrence: id or name; path?: [occurrence ids] (required if nested under multiple instances); descendants?: bool (default true); about?: [x, y, z] (mm). Physical properties of this placement in world coordinates, including pending moves; volume, density, mass, center of mass and inertia_g_mm2 only for closed, consistently oriented bodies; total.open_bodies_skipped counts open bodies excluded from volume/mass totals; total inertia as in component.properties. A placement inside it that counts as a reference (its occurrence's bom_type, else its component's) adds nothing, nor does anything inside that; this placement counts whatever its type
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "occurrence.properties",
  "label": "Occurrence Physical Properties",
  "panel": "",
  "params": "occurrence: id or name; path?: [occurrence ids] (required if nested under multiple instances); descendants?: bool (default true); about?: [x, y, z] (mm). Physical properties of this placement in world coordinates, including pending moves; volume, density, mass, center of mass and inertia_g_mm2 only for closed, consistently oriented bodies; total.open_bodies_skipped counts open bodies excluded from volume/mass totals; total inertia as in component.properties. A placement inside it that counts as a reference (its occurrence's bom_type, else its component's) adds nothing, nor does anything inside that; this placement counts whatever its type",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/occurrence.properties.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/occurrence.properties.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/occurrence.properties.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/occurrence.properties.md) | metadata changed | output: modified |
| [0.53.0](../../0.53.0/commands/occurrence.properties.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/occurrence.properties.md) | metadata changed | output: modified |
| 0.50.0 (current) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/occurrence.properties.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/occurrence.properties.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/occurrence.properties.md) | metadata changed | unchanged |
| [0.43.0](../../0.43.0/commands/occurrence.properties.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/occurrence.properties.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
