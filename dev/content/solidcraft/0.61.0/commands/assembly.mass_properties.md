{
  "referenceBackend": "solidcraft",
  "referenceCategory": "assembly",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "assembly.mass_properties",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/assembly.mass_properties.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/assembly.mass_properties.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/assembly.mass_properties.json)

## Input JSON Schema

Mass, centre of mass and inertia tensor of every occurrence of the design and of every rigid group (occurrences joined by rigid joints, which move as one body), from each body's material density. Read-only.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` every_placement ` | ` boolean \| null ` | No | List an occurrence inside a subassembly that is placed more than once at each of its placements, by its \`path\`, so the subassembly weighs what it holds wherever it is placed. Default: false: such an occurrence is listed at the subassembly's first placement only, and a warning says so. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Mass, centre of mass and inertia tensor of every occurrence of the design and of every rigid\ngroup (occurrences joined by rigid joints, which move as one body), from each body's material\ndensity. Read-only.",
  "properties": {
    "every_placement": {
      "default": null,
      "description": "List an occurrence inside a subassembly that is placed more than once at each of its\nplacements, by its `path`, so the subassembly weighs what it holds wherever it is placed.\nDefault: false: such an occurrence is listed at the subassembly's first placement only,\nand a warning says so.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "AssemblyMassParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`assembly.mass\_properties\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` groups ` | ` array ` of ([` RigidGroupMass `](#output-json-schema-type-rigidgroupmass)) | Yes | The rigid groups, in order of their lowest occurrence id. |  |
| ` occurrences ` | ` array ` of ([` OccurrenceMass `](#output-json-schema-type-occurrencemass)) | Yes | Every occurrence, the design's own bodies (0) first, then by occurrence id. With \`every\_placement\`, the further placements of the occurrences inside a component that is placed more than once follow, each with its \`path\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of (` string `) | No | Approximations made (open bodies, repeated subassemblies, scaled frames). |  |


### Structure: ` groups `

- ` Array item ` — [` RigidGroupMass `](#output-json-schema-type-rigidgroupmass)

### Structure: ` occurrences `

- ` Array item ` — [` OccurrenceMass `](#output-json-schema-type-occurrencemass)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type BodyMassEntry

` object `

One body of an occurrence.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` closed ` | ` boolean ` | Yes | A closed solid: an open body (a surface) has no volume and adds no mass. |  |
| ` density_g_cm3 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` mass_kg ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` material ` | ` string ` | Yes | Its physical material (the default material when none is assigned). |  |
| ` name ` | ` string ` | Yes | The body's world name (matching \`inspect.measure\`: qualified with its occurrence path for further placements). |  |
| ` volume_mm3 ` | ` number \| null ` | Yes | Volume in mm³ and mass in kg, for a closed body only. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MassFrame

` object `

A placed coordinate frame in world coordinates (mm): its origin and its unit axes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` origin ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` x ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` y ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` z ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OccurrenceMass

` object `

One occurrence (0: the design's own bodies, which never move).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of ([` BodyMassEntry `](#output-json-schema-type-bodymassentry)) | Yes |  |  |
| ` component ` | ` integer ` | Yes | The component it places. | minimum: ` 0 `; format: ` "uint64" ` |
| ` fixed ` | ` boolean ` | Yes | Grounded, or the design itself. |  |
| ` frame ` | [` MassFrame `](#output-json-schema-type-massframe) | Yes | The occurrence's frame (its component's origin and axes as placed). |  |
| ` group ` | ` integer ` | Yes | Index of its rigid group in \`groups\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` mass ` | [` RigidMass `](#output-json-schema-type-rigidmass) \| ` null ` | Yes | Its own bodies' totals in its frame; \`null\` when it holds no closed body. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` occurrence ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` open_bodies_skipped ` | ` integer ` | Yes | Bodies left out because they are not closed solids. | minimum: ` 0 `; format: ` "uint" ` |
| ` path ` | ` array ` of (` integer `) | Yes | Occurrence ids from the top of the assembly down (empty for 0). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` inertia_omitted_bodies ` | ` array ` of (` string `) | No | The closed bodies whose inertia is unknown (a mesh body whose mesh does not close, or a failed exact integration): they count in \`mass\`, but their inertia is unknown, which leaves \`mass.inertia\_\*\` \`null\`. Omitted when every closed body has one. \`mass.partial\_inertia\_\*\` then holds the tensor of the others. |  |


#### Output JSON Schema type RigidGroupMass

` object `

Occurrences that move as one body.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fixed ` | ` boolean ` | Yes | Holds the design itself or a grounded occurrence: it does not move. |  |
| ` frame ` | [` MassFrame `](#output-json-schema-type-massframe) | Yes |  |  |
| ` frame_occurrence ` | ` integer ` | Yes | The occurrence whose frame \`frame\` is: 0 (world) for a fixed group holding the design, else the group's lowest occurrence id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` group ` | ` integer ` | Yes | Its index in \`groups\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` mass ` | [` RigidMass `](#output-json-schema-type-rigidmass) \| ` null ` | Yes | Totals of all its occurrences in \`frame\` (parallel-axis theorem); \`null\` when massless. |  |
| ` occurrences ` | ` array ` of (` integer `) | Yes | The occurrences it holds, ascending (0: the design's own bodies). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` inertia_omitted_bodies ` | ` array ` of (` string `) | No | The bodies (world names) of its occurrences whose inertia is unknown, as \`inertia\_omitted\_bodies\` on each occurrence: they leave \`mass.inertia\_\*\` \`null\`, and \`mass.partial\_inertia\_\*\` holds the tensor of the others. Omitted when there are none. |  |


#### Output JSON Schema type RigidMass

` object `

Mass, centre of mass and inertia tensor of one rigid body (or of several taken as one).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center_of_mass_local_mm ` | ` array ` of (` number `) | Yes | Centre of mass in the frame's coordinates, mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` center_of_mass_mm ` | ` array ` of (` number `) | Yes | Centre of mass in world coordinates, mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` inertia_local_kg_mm2 ` | ` array \| null ` | Yes | The same tensor in the frame's axes, kg·mm². \`null\` as above, or when the frame is scaled (its axes are not a rotation). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` inertia_world_kg_mm2 ` | ` array \| null ` | Yes | Inertia tensor about the centre of mass, world axes, kg·mm², row by row: the moments on the diagonal (Ixx = ∫ (y² + z²) dm …), the negated products of inertia off it (−∫ x y dm …), as URDF and most dynamics libraries take it. \`null\` when a closed body's inertia is unknown: a mesh body whose mesh does not close, or a failed exact integration (a warning names it). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` mass_kg ` | ` number ` | Yes | Mass in kg. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` partial_inertia_local_kg_mm2 ` | ` array \| null ` | No | \`partial\_inertia\_world\_kg\_mm2\` in the frame's axes, kg·mm². Absent as it is, or when the frame is scaled. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` partial_inertia_world_kg_mm2 ` | ` array \| null ` | No | Present only when \`inertia\_world\_kg\_mm2\` is \`null\` because some closed bodies' meshes do not close (\`inertia\_omitted\_bodies\` on the occurrence or group names them): the tensor of the bodies whose inertia is known, in the same world axes, about the same point as the full tensor would be (this record's \`center\_of\_mass\_mm\`, the centre of ALL the closed bodies, the omitted ones' mass included) and in the same units. It is not the tensor about the centre of mass of the known bodies alone, so that the full tensor is this one plus the omitted bodies' own terms about the same point. It is a lower bound of the truth, never the inertia: \`inertia\_world\_kg\_mm2\` stays \`null\`. | minItems: ` 3 `; maxItems: ` 3 ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BodyMassEntry": {
      "description": "One body of an occurrence.",
      "properties": {
        "closed": {
          "description": "A closed solid: an open body (a surface) has no volume and adds no mass.",
          "type": "boolean"
        },
        "density_g_cm3": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "mass_kg": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "material": {
          "description": "Its physical material (the default material when none is assigned).",
          "type": "string"
        },
        "name": {
          "description": "The body's world name (matching `inspect.measure`: qualified with its occurrence path for\nfurther placements).",
          "type": "string"
        },
        "volume_mm3": {
          "description": "Volume in mm³ and mass in kg, for a closed body only.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "name",
        "material",
        "density_g_cm3",
        "closed",
        "volume_mm3",
        "mass_kg"
      ],
      "type": "object"
    },
    "MassFrame": {
      "description": "A placed coordinate frame in world coordinates (mm): its origin and its unit axes.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "origin": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "x": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "y": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "z": {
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
        "origin",
        "x",
        "y",
        "z"
      ],
      "type": "object"
    },
    "OccurrenceMass": {
      "description": "One occurrence (0: the design's own bodies, which never move).",
      "properties": {
        "bodies": {
          "items": {
            "$ref": "#/$defs/BodyMassEntry"
          },
          "type": "array"
        },
        "component": {
          "description": "The component it places.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fixed": {
          "description": "Grounded, or the design itself.",
          "type": "boolean"
        },
        "frame": {
          "$ref": "#/$defs/MassFrame",
          "description": "The occurrence's frame (its component's origin and axes as placed)."
        },
        "group": {
          "description": "Index of its rigid group in `groups`.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "inertia_omitted_bodies": {
          "description": "The closed bodies whose inertia is unknown (a mesh body whose mesh does not close, or a\nfailed exact integration):\nthey count in `mass`, but their inertia is unknown, which leaves `mass.inertia_*` `null`.\nOmitted when every closed body has one. `mass.partial_inertia_*` then holds the tensor\nof the others.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "mass": {
          "anyOf": [
            {
              "$ref": "#/$defs/RigidMass"
            },
            {
              "type": "null"
            }
          ],
          "description": "Its own bodies' totals in its frame; `null` when it holds no closed body."
        },
        "name": {
          "type": "string"
        },
        "occurrence": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "open_bodies_skipped": {
          "description": "Bodies left out because they are not closed solids.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "path": {
          "description": "Occurrence ids from the top of the assembly down (empty for 0).",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "occurrence",
        "name",
        "component",
        "path",
        "group",
        "fixed",
        "frame",
        "bodies",
        "open_bodies_skipped",
        "mass"
      ],
      "type": "object"
    },
    "RigidGroupMass": {
      "description": "Occurrences that move as one body.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fixed": {
          "description": "Holds the design itself or a grounded occurrence: it does not move.",
          "type": "boolean"
        },
        "frame": {
          "$ref": "#/$defs/MassFrame"
        },
        "frame_occurrence": {
          "description": "The occurrence whose frame `frame` is: 0 (world) for a fixed group holding the design,\nelse the group's lowest occurrence id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "group": {
          "description": "Its index in `groups`.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "inertia_omitted_bodies": {
          "description": "The bodies (world names) of its occurrences whose inertia is unknown, as\n`inertia_omitted_bodies` on each occurrence: they leave `mass.inertia_*` `null`, and\n`mass.partial_inertia_*` holds the tensor of the others. Omitted when there are none.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "mass": {
          "anyOf": [
            {
              "$ref": "#/$defs/RigidMass"
            },
            {
              "type": "null"
            }
          ],
          "description": "Totals of all its occurrences in `frame` (parallel-axis theorem); `null` when massless."
        },
        "occurrences": {
          "description": "The occurrences it holds, ascending (0: the design's own bodies).",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "group",
        "occurrences",
        "fixed",
        "frame_occurrence",
        "frame",
        "mass"
      ],
      "type": "object"
    },
    "RigidMass": {
      "description": "Mass, centre of mass and inertia tensor of one rigid body (or of several taken as one).",
      "properties": {
        "center_of_mass_local_mm": {
          "description": "Centre of mass in the frame's coordinates, mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "center_of_mass_mm": {
          "description": "Centre of mass in world coordinates, mm.",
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
        "inertia_local_kg_mm2": {
          "description": "The same tensor in the frame's axes, kg·mm². `null` as above, or when the frame is\nscaled (its axes are not a rotation).",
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
        "inertia_world_kg_mm2": {
          "description": "Inertia tensor about the centre of mass, world axes, kg·mm², row by row: the moments on\nthe diagonal (Ixx = ∫ (y² + z²) dm …), the negated products of inertia off it\n(−∫ x y dm …), as URDF and most dynamics libraries take it. `null` when a closed body's\ninertia is unknown: a mesh body whose mesh does not close, or a failed exact integration\n(a warning names it).",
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
        "mass_kg": {
          "description": "Mass in kg.",
          "format": "double",
          "type": "number"
        },
        "partial_inertia_local_kg_mm2": {
          "description": "`partial_inertia_world_kg_mm2` in the frame's axes, kg·mm². Absent as it is, or when the\nframe is scaled.",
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
        "partial_inertia_world_kg_mm2": {
          "description": "Present only when `inertia_world_kg_mm2` is `null` because some closed bodies' meshes do\nnot close (`inertia_omitted_bodies` on the occurrence or group names them): the tensor of\nthe bodies whose inertia is known, in the same world axes, about the same point as the\nfull tensor would be (this record's `center_of_mass_mm`, the centre of ALL the closed\nbodies, the omitted ones' mass included) and in the same units. It is not the tensor\nabout the centre of mass of the known bodies alone, so that the full tensor is this one\nplus the omitted bodies' own terms about the same point. It is a lower bound of the\ntruth, never the inertia: `inertia_world_kg_mm2` stays `null`.",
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
        }
      },
      "required": [
        "mass_kg",
        "center_of_mass_mm",
        "center_of_mass_local_mm",
        "inertia_world_kg_mm2",
        "inertia_local_kg_mm2"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `assembly.mass_properties` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "groups": {
      "description": "The rigid groups, in order of their lowest occurrence id.",
      "items": {
        "$ref": "#/$defs/RigidGroupMass"
      },
      "type": "array"
    },
    "occurrences": {
      "description": "Every occurrence, the design's own bodies (0) first, then by occurrence id. With\n`every_placement`, the further placements of the occurrences inside a component that is\nplaced more than once follow, each with its `path`.",
      "items": {
        "$ref": "#/$defs/OccurrenceMass"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warnings": {
      "description": "Approximations made (open bodies, repeated subassemblies, scaled frames).",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "occurrences",
    "groups"
  ],
  "title": "AssemblyMassResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
every_placement?: bool (default false: an occurrence inside a subassembly placed more than once is listed at the subassembly's first placement only, with a warning; true: at each of its placements, by its path, in the groups as at the first; refused for a design of 100000 placements or more) → occurrences: [{occurrence (0: the design's own bodies), name, component, path, group, fixed, frame {origin, x, y, z}, bodies: [{name, material, density_g_cm3, closed, volume_mm3, mass_kg}], open_bodies_skipped, mass}], groups: [{group, occurrences, fixed, frame_occurrence, frame, mass}] (occurrences an unsuppressed rigid joint ties together, and a nested occurrence no joint places with its parent; fixed: holds the design or a grounded occurrence), warnings. mass: {mass_kg, center_of_mass_mm (world), center_of_mass_local_mm, inertia_world_kg_mm2, inertia_local_kg_mm2 (about the centre of mass, in world and frame axes; integrated on the exact surfaces, a mesh body's summed over its triangles; null when a closed body's inertia is unknown (a mesh body whose mesh does not close, or a failed exact integration, named in warnings), then partial_inertia_world_kg_mm2 and partial_inertia_local_kg_mm2 hold the tensor of the other bodies about the same centre, and the occurrence or group lists inertia_omitted_bodies)} or null when massless. Read-only; pending moves count; each body at its material's density (the default material's when none is assigned)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "assembly.mass_properties",
  "label": "Mass Properties",
  "panel": "",
  "params": "every_placement?: bool (default false: an occurrence inside a subassembly placed more than once is listed at the subassembly's first placement only, with a warning; true: at each of its placements, by its path, in the groups as at the first; refused for a design of 100000 placements or more) → occurrences: [{occurrence (0: the design's own bodies), name, component, path, group, fixed, frame {origin, x, y, z}, bodies: [{name, material, density_g_cm3, closed, volume_mm3, mass_kg}], open_bodies_skipped, mass}], groups: [{group, occurrences, fixed, frame_occurrence, frame, mass}] (occurrences an unsuppressed rigid joint ties together, and a nested occurrence no joint places with its parent; fixed: holds the design or a grounded occurrence), warnings. mass: {mass_kg, center_of_mass_mm (world), center_of_mass_local_mm, inertia_world_kg_mm2, inertia_local_kg_mm2 (about the centre of mass, in world and frame axes; integrated on the exact surfaces, a mesh body's summed over its triangles; null when a closed body's inertia is unknown (a mesh body whose mesh does not close, or a failed exact integration, named in warnings), then partial_inertia_world_kg_mm2 and partial_inertia_local_kg_mm2 hold the tensor of the other bodies about the same centre, and the occurrence or group lists inertia_omitted_bodies)} or null when massless. Read-only; pending moves count; each body at its material's density (the default material's when none is assigned)",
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
| 0.61.0 (current) | metadata changed | output: modified |
| [0.57.0](../../0.57.0/commands/assembly.mass_properties.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/assembly.mass_properties.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/assembly.mass_properties.md) | metadata changed | output: modified |
| [0.53.0](../../0.53.0/commands/assembly.mass_properties.md) | metadata changed | input: modified, output: modified |
| [0.52.0](../../0.52.0/commands/assembly.mass_properties.md) | unchanged | output: modified |
| [0.50.0](../../0.50.0/commands/assembly.mass_properties.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/assembly.mass_properties.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/assembly.mass_properties.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/assembly.mass_properties.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/assembly.mass_properties.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/assembly.mass_properties.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
