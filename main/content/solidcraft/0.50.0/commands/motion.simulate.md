{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.50.0",
  "title": "motion.simulate",
  "type": "reference",
  "url": "/solidcraft/0.50.0/commands/motion.simulate.html"
}

[Registry JSON](../../../../solidcraft/0.50.0/commands/motion.simulate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.50.0/describe/motion.simulate.json)

## Input JSON Schema

Simulate the assembly's moving rigid groups as rigid bodies under gravity, through its joints and motion links, from where they are now and at rest. Read-only: the design does not move.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` duration ` | ` number ` | Yes | Simulated time, s (\> 0, at most 3600). | format: ` "double" ` |
| ` gravity ` | ` array \| null ` | No | Gravity, mm/s² (default \[0, 0, −9806.65\]: standard gravity along −Z). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` output_interval ` | ` number \| null ` | No | Time between the samples returned, s (default: duration / 100, at least the step). | format: ` "double" ` |
| ` step ` | ` number \| null ` | No | Integration step, s (default 0.001). | format: ` "double" ` |


### Structure: ` gravity `

- ` Array item ` — ` number `: format: ` "double" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Simulate the assembly's moving rigid groups as rigid bodies under gravity, through its joints\nand motion links, from where they are now and at rest. Read-only: the design does not move.",
  "properties": {
    "duration": {
      "description": "Simulated time, s (> 0, at most 3600).",
      "format": "double",
      "type": "number"
    },
    "gravity": {
      "description": "Gravity, mm/s² (default [0, 0, −9806.65]: standard gravity along −Z).",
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
    "output_interval": {
      "description": "Time between the samples returned, s (default: duration / 100, at least the step).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "step": {
      "description": "Integration step, s (default 0.001).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "duration"
  ],
  "title": "SimulateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`motion.simulate\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` groups ` | ` array ` of ([` SimulatedGroup `](#output-json-schema-type-simulatedgroup)) | Yes |  |  |
| ` joints ` | ` array ` of (` integer `) | Yes | The joints simulated (between two rigid groups, one at least moving), by id. |  |
| ` links ` | ` array ` of (` integer `) | Yes | The motion links simulated, by index. |  |
| ` max_constraint_error ` | ` number ` | Yes | Maximum absolute constraint-equation residual at output samples. Translation equations use mm. Angular links use radians, and axis alignment equations use dimensionless residuals. | format: ` "double" ` |
| ` redundant_equations ` | ` integer ` | Yes | Joint equations that repeat others (a planar linkage of revolutes). | minimum: ` 0 `; format: ` "uint" ` |
| ` samples ` | ` array ` of ([` SimulationSample `](#output-json-schema-type-simulationsample)) | Yes |  |  |
| ` steps ` | ` integer ` | Yes | Integration steps taken. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` groups `

- ` Array item ` — [` SimulatedGroup `](#output-json-schema-type-simulatedgroup)

### Structure: ` joints `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` links `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` samples `

- ` Array item ` — [` SimulationSample `](#output-json-schema-type-simulationsample)

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type GroupPose

` object `

A rigid group's frame at one time (world, mm): its origin and unit axes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` origin ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` x ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` y ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` z ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointValues

` object `

A joint's values at one time, in the units \`joint.list\` gives (degrees and mm).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` values ` | ` array ` of (` number `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SimulatedGroup

` object `

A moving rigid group of the run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` mass_kg ` | ` number ` | Yes |  | format: ` "double" ` |
| ` occurrences ` | ` array ` of (` integer `) | Yes | Its occurrences (as \`assembly.mass\_properties\` lists them). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SimulationEnergy

` object `

Energies at one time, J.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kinetic ` | ` number ` | Yes |  | format: ` "double" ` |
| ` potential ` | ` number ` | Yes | Gravity's potential energy, zero at the world origin. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SimulationSample

` object `

The assembly at one time.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` energy ` | [` SimulationEnergy `](#output-json-schema-type-simulationenergy) | Yes |  |  |
| ` groups ` | ` array ` of ([` GroupPose `](#output-json-schema-type-grouppose)) | Yes | Every moving rigid group's frame. |  |
| ` joints ` | ` array ` of ([` JointValues `](#output-json-schema-type-jointvalues)) | Yes |  |  |
| ` time ` | ` number ` | Yes | s. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "GroupPose": {
      "description": "A rigid group's frame at one time (world, mm): its origin and unit axes.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "group": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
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
        "group",
        "origin",
        "x",
        "y",
        "z"
      ],
      "type": "object"
    },
    "JointValues": {
      "description": "A joint's values at one time, in the units `joint.list` gives (degrees and mm).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "values": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        }
      },
      "required": [
        "joint",
        "values"
      ],
      "type": "object"
    },
    "SimulatedGroup": {
      "description": "A moving rigid group of the run.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "group": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "mass_kg": {
          "format": "double",
          "type": "number"
        },
        "occurrences": {
          "description": "Its occurrences (as `assembly.mass_properties` lists them).",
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
        "mass_kg"
      ],
      "type": "object"
    },
    "SimulationEnergy": {
      "description": "Energies at one time, J.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kinetic": {
          "format": "double",
          "type": "number"
        },
        "potential": {
          "description": "Gravity's potential energy, zero at the world origin.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "kinetic",
        "potential"
      ],
      "type": "object"
    },
    "SimulationSample": {
      "description": "The assembly at one time.",
      "properties": {
        "energy": {
          "$ref": "#/$defs/SimulationEnergy"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "groups": {
          "description": "Every moving rigid group's frame.",
          "items": {
            "$ref": "#/$defs/GroupPose"
          },
          "type": "array"
        },
        "joints": {
          "items": {
            "$ref": "#/$defs/JointValues"
          },
          "type": "array"
        },
        "time": {
          "description": "s.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "time",
        "groups",
        "joints",
        "energy"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `motion.simulate` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "groups": {
      "items": {
        "$ref": "#/$defs/SimulatedGroup"
      },
      "type": "array"
    },
    "joints": {
      "description": "The joints simulated (between two rigid groups, one at least moving), by id.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "links": {
      "description": "The motion links simulated, by index.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "max_constraint_error": {
      "description": "Maximum absolute constraint-equation residual at output samples.\nTranslation equations use mm. Angular links use radians, and axis alignment\nequations use dimensionless residuals.",
      "format": "double",
      "type": "number"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "redundant_equations": {
      "description": "Joint equations that repeat others (a planar linkage of revolutes).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "samples": {
      "items": {
        "$ref": "#/$defs/SimulationSample"
      },
      "type": "array"
    },
    "steps": {
      "description": "Integration steps taken.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "groups",
    "joints",
    "links",
    "samples",
    "steps",
    "max_constraint_error",
    "redundant_equations"
  ],
  "title": "SimulateResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
duration: s (> 0, at most 3600); step?: s (default 0.001); output_interval?: s (default duration/100, at least the step); gravity?: [x,y,z] mm/s² (default [0,0,-9806.65]) → groups: [{group, occurrences, mass_kg}] (the moving rigid groups, as assembly.mass_properties finds them), joints: [ids] and links: [indices] simulated, samples: [{time, groups: [{group, origin, x, y, z}] (each moving group's frame, world mm), joints: [{joint, values}] (deg and mm), energy: {kinetic, potential} (J)}], steps, max_constraint_error (the maximum absolute equation residual at output samples, in mm for translations, radians for angular links and dimensionless for axis alignment), redundant_equations, warnings. Starts where the assembly is, at rest, every body at its material's density; revolute, slider, cylindrical, planar, ball and rigid joints between rigid groups, and gear, rack-and-pinion and screw links; a joint inside one rigid group or between fixed groups is left out. Read-only: the design does not move
```

```json
{
  "disabled_reason": "needs a component that is not grounded",
  "enabled": false,
  "icon": "play",
  "id": "motion.simulate",
  "label": "Simulate Motion",
  "panel": "",
  "params": "duration: s (> 0, at most 3600); step?: s (default 0.001); output_interval?: s (default duration/100, at least the step); gravity?: [x,y,z] mm/s² (default [0,0,-9806.65]) → groups: [{group, occurrences, mass_kg}] (the moving rigid groups, as assembly.mass_properties finds them), joints: [ids] and links: [indices] simulated, samples: [{time, groups: [{group, origin, x, y, z}] (each moving group's frame, world mm), joints: [{joint, values}] (deg and mm), energy: {kinetic, potential} (J)}], steps, max_constraint_error (the maximum absolute equation residual at output samples, in mm for translations, radians for angular links and dimensionless for axis alignment), redundant_equations, warnings. Starts where the assembly is, at rest, every body at its material's density; revolute, slider, cylindrical, planar, ball and rigid joints between rigid groups, and gear, rack-and-pinion and screw links; a joint inside one rigid group or between fixed groups is left out. Read-only: the design does not move",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/motion.simulate.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/motion.simulate.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/motion.simulate.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/motion.simulate.md) | metadata changed | input: modified, output: modified |
| [0.53.0](../../0.53.0/commands/motion.simulate.md) | metadata changed | input: modified, output: modified |
| [0.52.0](../../0.52.0/commands/motion.simulate.md) | unchanged | unchanged |
| 0.50.0 (current) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/motion.simulate.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/motion.simulate.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
