{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.53.0",
  "title": "motion.simulate",
  "type": "reference",
  "url": "/solidcraft/0.53.0/commands/motion.simulate.html"
}

[Registry JSON](../../../../solidcraft/0.53.0/commands/motion.simulate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.53.0/describe/motion.simulate.json)

## Input JSON Schema

Simulate the assembly's moving rigid groups as rigid bodies under gravity, through its joints and motion links, from where they are now and at rest. Read-only: the design does not move.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` duration ` | ` number ` | Yes | Simulated time, s (\> 0, at most 3600). | format: ` "double" ` |
| ` drives ` | ` array \| null ` | No | Imposed motions: joint values made to follow a profile (the run reports what they take), each \{joint, index?, profile\} or \{study, duration?\}. Units: degrees for angular values and mm for linear ones (rates per second); the profile should start at the joint's own value. |  |
| ` forces ` | ` array \| null ` | No | Force elements: motors, joint springs, springs between two parts and loads. Units: N, N·m, mm, degrees, N/mm, N·m/rad (see each). |  |
| ` gravity ` | ` array \| null ` | No | Gravity, mm/s² (default \[0, 0, −9806.65\]: standard gravity along −Z). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` include_reactions ` | ` boolean \| null ` | No | Return the force and torque each joint puts on its B side at every sample (default false). |  |
| ` integrator ` | [` IntegratorParam `](#input-json-schema-type-integratorparam) \| ` null ` | No | How the equations are stepped: "rk4" (default: fixed steps of \`step\`) or an adaptive Dormand–Prince 5(4) with error control, \{"type": "adaptive", "rel\_tol"?, "abs\_tol"?, "min\_step"?, "max\_step"?\} (tolerances default 1e-6, steps 1e-9 s to the output interval; \`step\` is then unused). |  |
| ` output_interval ` | ` number \| null ` | No | Time between the samples returned, s (default: duration / 100; at least the step with "rk4"). | format: ` "double" ` |
| ` output_path ` | ` string \| null ` | No | Also write the whole result, samples included, to this JSON file. |  |
| ` step ` | ` number \| null ` | No | Integration step, s (default 0.001). | format: ` "double" ` |
| ` study ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | A motion study followed as drives over the simulated duration (as \`drives: \[\{study\}\]\`). |  |
| ` summary_only ` | ` boolean \| null ` | No | Return the \`summary\` only, no samples (default false). |  |
| ` use_joint_dynamics ` | ` boolean \| null ` | No | Apply the damping of \`joint.dynamics\` as a damper on each joint value (default false: joint dynamics are ignored; friction is not simulated). |  |


### Structure: ` drives `

- ` Array item ` — [` DriveParam `](#input-json-schema-type-driveparam)

### Structure: ` forces `

- ` Array item ` — [` ForceParam `](#input-json-schema-type-forceparam)

### Structure: ` gravity `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` integrator `

- ` anyOf 1 ` — [` IntegratorParam `](#input-json-schema-type-integratorparam)
- ` anyOf 2 ` — ` null `

### Structure: ` study `

- ` anyOf 1 ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AdaptiveIntegrator

` object `

Dormand–Prince 5(4) with error control.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` type ` | [` AdaptiveTag `](#input-json-schema-type-adaptivetag) | Yes |  |  |
| ` abs_tol ` | ` number \| null ` | No | Absolute error tolerance (default 1e-6). | format: ` "double" ` |
| ` max_step ` | ` number \| null ` | No | Largest step, s (default: the output interval). | format: ` "double" ` |
| ` min_step ` | ` number \| null ` | No | Smallest step, s (default 1e-9). | format: ` "double" ` |
| ` rel_tol ` | ` number \| null ` | No | Relative error tolerance (default 1e-6). | format: ` "double" ` |


#### Input JSON Schema type AdaptiveTag

` string `

The adaptive integrator's name. enum: ` ["adaptive"] `


#### Input JSON Schema type AnchorParam

` object `

A point of a part, or of the ground.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The occurrence (id or name); a grounded one, or 0 (the root), is the ground. |  |
| ` point ` | ` array \| null ` | No | The point in world mm where the run starts (default: the part's centre of mass, or the world origin on the ground). | minItems: ` 3 `; maxItems: ` 3 ` |


#### Input JSON Schema type DriveParam

[` JointDrive `](#input-json-schema-type-jointdrive) \| [` StudyDrive `](#input-json-schema-type-studydrive)

A drive: a joint value on a profile, or a motion study.

- ` anyOf 1 ` — [` JointDrive `](#input-json-schema-type-jointdrive)
- ` anyOf 2 ` — [` StudyDrive `](#input-json-schema-type-studydrive)

#### Input JSON Schema type FixedIntegrator

` "rk4" `

A fixed-step integrator's name.

- ` oneOf 1 ` — ` "rk4" `: Classical fourth-order Runge–Kutta with the run's \`step\`.

#### Input JSON Schema type ForceParam

` object ` \| ` object ` \| ` object ` \| ` object `

A force element.

- ` oneOf 1 ` — ` object `: A motor: an effort (N·m on an angular value, N on a linear one) along a joint value, on a profile; it pushes B's side forward.
    - ` effort ` — [` ProfileParam `](#input-json-schema-type-profileparam) (required in this object)
    - ` index ` — ` integer \| null `: minimum: ` 0 `; format: ` "uint" `
    - ` joint ` — [` IdOrName `](#input-json-schema-type-idorname) (required in this object)
    - ` type ` — ` "motor" ` (required in this object)
- ` oneOf 2 ` — ` object `: A spring and damper on a joint value: it pushes back by \`stiffness·(value − rest) + damping·rate\`. Angular values: N·m/rad and N·m·s/rad, \`rest\` in degrees. Linear values: N/mm and N·s/mm, \`rest\` in mm.
    - ` damping ` — ` number \| null `: format: ` "double" `
    - ` index ` — ` integer \| null `: minimum: ` 0 `; format: ` "uint" `
    - ` joint ` — [` IdOrName `](#input-json-schema-type-idorname) (required in this object)
    - ` rest ` — ` number \| null `: format: ` "double" `
    - ` stiffness ` — ` number ` (required in this object): format: ` "double" `
    - ` type ` — ` "joint_spring" ` (required in this object)
- ` oneOf 3 ` — ` object `: A spring and damper between two points: its tension is \`stiffness·(length − free\_length) + damping·(rate of length) + preload\`. Stiffness in N/mm, damping in N·s/mm, free\_length in mm, preload in N.
    - ` a ` — [` AnchorParam `](#input-json-schema-type-anchorparam) (required in this object)
    - ` b ` — [` AnchorParam `](#input-json-schema-type-anchorparam) (required in this object)
    - ` damping ` — ` number \| null `: format: ` "double" `
    - ` free_length ` — ` number ` (required in this object): format: ` "double" `
    - ` preload ` — ` number \| null `: format: ` "double" `
    - ` stiffness ` — ` number ` (required in this object): format: ` "double" `
    - ` type ` — ` "spring" ` (required in this object)
- ` oneOf 4 ` — ` object `: A constant force (N, world) at a point of a moving part, and a constant torque (N·m, world).
    - ` force ` — ` array \| null `: minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` occurrence ` — [` IdOrName `](#input-json-schema-type-idorname) (required in this object)
    - ` point ` — ` array \| null `: World mm where the run starts (default: the centre of mass). minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` torque ` — ` array \| null `: minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` type ` — ` "load" ` (required in this object)

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type IntegratorParam

[` FixedIntegrator `](#input-json-schema-type-fixedintegrator) \| [` AdaptiveIntegrator `](#input-json-schema-type-adaptiveintegrator)

"rk4", or an adaptive integrator.

- ` anyOf 1 ` — [` FixedIntegrator `](#input-json-schema-type-fixedintegrator)
- ` anyOf 2 ` — [` AdaptiveIntegrator `](#input-json-schema-type-adaptiveintegrator)

#### Input JSON Schema type JointDrive

` object `

A joint value made to follow a profile.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The joint (id or name); it must be simulated. |  |
| ` profile ` | [` ProfileParam `](#input-json-schema-type-profileparam) | Yes |  |  |
| ` index ` | ` integer \| null ` | No | Which of its values (default 0). | minimum: ` 0 `; format: ` "uint" ` |


#### Input JSON Schema type ProfileParam

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

A value along time (s). Its numbers are in the units of what it describes: degrees (and degrees per second) for an angular drive, mm for a linear one, N·m for a motor on an angular value, N for one on a linear value. \`phase\` is in degrees and \`frequency\` in Hz.

- ` oneOf 1 ` — ` object `: \`value\`.
    - ` type ` — ` "constant" ` (required in this object)
    - ` value ` — ` number ` (required in this object): format: ` "double" `
- ` oneOf 2 ` — ` object `: \`value + rate·t\` (value default: a drive's joint value now, 0 for a motor).
    - ` rate ` — ` number ` (required in this object): format: ` "double" `
    - ` type ` — ` "linear" ` (required in this object)
    - ` value ` — ` number \| null `: format: ` "double" `
- ` oneOf 3 ` — ` object `: From \`from\` to \`to\` between \`start\` (default 0) and \`start + duration\`, along a cycloidal step whose speed and acceleration start and end at zero.
    - ` duration ` — ` number ` (required in this object): format: ` "double" `
    - ` from ` — ` number ` (required in this object): format: ` "double" `
    - ` start ` — ` number `: default: ` 0.0 `; format: ` "double" `
    - ` to ` — ` number ` (required in this object): format: ` "double" `
    - ` type ` — ` "ramp" ` (required in this object)
- ` oneOf 4 ` — ` object `: \`offset + amplitude·sin(2π·frequency·t + phase)\`.
    - ` amplitude ` — ` number ` (required in this object): format: ` "double" `
    - ` frequency ` — ` number ` (required in this object): format: ` "double" `
    - ` offset ` — ` number `: default: ` 0.0 `; format: ` "double" `
    - ` phase ` — ` number `: default: ` 0.0 `; format: ` "double" `
    - ` type ` — ` "harmonic" ` (required in this object)
- ` oneOf 5 ` — ` object `: \[time, value\] points, times increasing: linear in between, held before the first and after the last.
    - ` points ` — ` array ` of (` array ` of (` number `)) (required in this object)
        - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: format: ` "double" `
    - ` type ` — ` "table" ` (required in this object)

#### Input JSON Schema type StudyDrive

` object `

The joint values of a motion study followed as drives.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` study ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The motion study (id or name). |  |
| ` duration ` | ` number \| null ` | No | Seconds the study's whole timeline takes (default: the simulated duration). | format: ` "double" ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "AdaptiveIntegrator": {
      "additionalProperties": false,
      "description": "Dormand–Prince 5(4) with error control.",
      "properties": {
        "abs_tol": {
          "description": "Absolute error tolerance (default 1e-6).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "max_step": {
          "description": "Largest step, s (default: the output interval).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "min_step": {
          "description": "Smallest step, s (default 1e-9).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "rel_tol": {
          "description": "Relative error tolerance (default 1e-6).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "type": {
          "$ref": "#/$defs/AdaptiveTag"
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    },
    "AdaptiveTag": {
      "description": "The adaptive integrator's name.",
      "enum": [
        "adaptive"
      ],
      "type": "string"
    },
    "AnchorParam": {
      "additionalProperties": false,
      "description": "A point of a part, or of the ground.",
      "properties": {
        "occurrence": {
          "$ref": "#/$defs/IdOrName",
          "description": "The occurrence (id or name); a grounded one, or 0 (the root), is the ground."
        },
        "point": {
          "description": "The point in world mm where the run starts (default: the part's centre of mass, or the\nworld origin on the ground).",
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
        }
      },
      "required": [
        "occurrence"
      ],
      "type": "object"
    },
    "DriveParam": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointDrive"
        },
        {
          "$ref": "#/$defs/StudyDrive"
        }
      ],
      "description": "A drive: a joint value on a profile, or a motion study."
    },
    "FixedIntegrator": {
      "description": "A fixed-step integrator's name.",
      "oneOf": [
        {
          "const": "rk4",
          "description": "Classical fourth-order Runge–Kutta with the run's `step`.",
          "type": "string"
        }
      ]
    },
    "ForceParam": {
      "description": "A force element.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "A motor: an effort (N·m on an angular value, N on a linear one) along a joint value, on a\nprofile; it pushes B's side forward.",
          "properties": {
            "effort": {
              "$ref": "#/$defs/ProfileParam"
            },
            "index": {
              "format": "uint",
              "minimum": 0,
              "type": [
                "integer",
                "null"
              ]
            },
            "joint": {
              "$ref": "#/$defs/IdOrName"
            },
            "type": {
              "const": "motor",
              "type": "string"
            }
          },
          "required": [
            "type",
            "joint",
            "effort"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A spring and damper on a joint value: it pushes back by `stiffness·(value − rest) +\ndamping·rate`. Angular values: N·m/rad and N·m·s/rad, `rest` in degrees. Linear values:\nN/mm and N·s/mm, `rest` in mm.",
          "properties": {
            "damping": {
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            },
            "index": {
              "format": "uint",
              "minimum": 0,
              "type": [
                "integer",
                "null"
              ]
            },
            "joint": {
              "$ref": "#/$defs/IdOrName"
            },
            "rest": {
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            },
            "stiffness": {
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "joint_spring",
              "type": "string"
            }
          },
          "required": [
            "type",
            "joint",
            "stiffness"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A spring and damper between two points: its tension is `stiffness·(length − free_length) +\ndamping·(rate of length) + preload`. Stiffness in N/mm, damping in N·s/mm, free_length in\nmm, preload in N.",
          "properties": {
            "a": {
              "$ref": "#/$defs/AnchorParam"
            },
            "b": {
              "$ref": "#/$defs/AnchorParam"
            },
            "damping": {
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            },
            "free_length": {
              "format": "double",
              "type": "number"
            },
            "preload": {
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            },
            "stiffness": {
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "spring",
              "type": "string"
            }
          },
          "required": [
            "type",
            "a",
            "b",
            "stiffness",
            "free_length"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A constant force (N, world) at a point of a moving part, and a constant torque (N·m, world).",
          "properties": {
            "force": {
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
            "occurrence": {
              "$ref": "#/$defs/IdOrName"
            },
            "point": {
              "description": "World mm where the run starts (default: the centre of mass).",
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
            "torque": {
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
            "type": {
              "const": "load",
              "type": "string"
            }
          },
          "required": [
            "type",
            "occurrence"
          ],
          "type": "object"
        }
      ]
    },
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "IntegratorParam": {
      "anyOf": [
        {
          "$ref": "#/$defs/FixedIntegrator"
        },
        {
          "$ref": "#/$defs/AdaptiveIntegrator"
        }
      ],
      "description": "\"rk4\", or an adaptive integrator."
    },
    "JointDrive": {
      "additionalProperties": false,
      "description": "A joint value made to follow a profile.",
      "properties": {
        "index": {
          "description": "Which of its values (default 0).",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "joint": {
          "$ref": "#/$defs/IdOrName",
          "description": "The joint (id or name); it must be simulated."
        },
        "profile": {
          "$ref": "#/$defs/ProfileParam"
        }
      },
      "required": [
        "joint",
        "profile"
      ],
      "type": "object"
    },
    "ProfileParam": {
      "description": "A value along time (s). Its numbers are in the units of what it describes: degrees (and\ndegrees per second) for an angular drive, mm for a linear one, N·m for a motor on an angular\nvalue, N for one on a linear value. `phase` is in degrees and `frequency` in Hz.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "`value`.",
          "properties": {
            "type": {
              "const": "constant",
              "type": "string"
            },
            "value": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "type",
            "value"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "`value + rate·t` (value default: a drive's joint value now, 0 for a motor).",
          "properties": {
            "rate": {
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "linear",
              "type": "string"
            },
            "value": {
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            }
          },
          "required": [
            "type",
            "rate"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "From `from` to `to` between `start` (default 0) and `start + duration`, along a cycloidal\nstep whose speed and acceleration start and end at zero.",
          "properties": {
            "duration": {
              "format": "double",
              "type": "number"
            },
            "from": {
              "format": "double",
              "type": "number"
            },
            "start": {
              "default": 0.0,
              "format": "double",
              "type": "number"
            },
            "to": {
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "ramp",
              "type": "string"
            }
          },
          "required": [
            "type",
            "from",
            "to",
            "duration"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "`offset + amplitude·sin(2π·frequency·t + phase)`.",
          "properties": {
            "amplitude": {
              "format": "double",
              "type": "number"
            },
            "frequency": {
              "format": "double",
              "type": "number"
            },
            "offset": {
              "default": 0.0,
              "format": "double",
              "type": "number"
            },
            "phase": {
              "default": 0.0,
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "harmonic",
              "type": "string"
            }
          },
          "required": [
            "type",
            "amplitude",
            "frequency"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "[time, value] points, times increasing: linear in between, held before the first and\nafter the last.",
          "properties": {
            "points": {
              "items": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "type": "array"
            },
            "type": {
              "const": "table",
              "type": "string"
            }
          },
          "required": [
            "type",
            "points"
          ],
          "type": "object"
        }
      ]
    },
    "StudyDrive": {
      "additionalProperties": false,
      "description": "The joint values of a motion study followed as drives.",
      "properties": {
        "duration": {
          "description": "Seconds the study's whole timeline takes (default: the simulated duration).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "study": {
          "$ref": "#/$defs/IdOrName",
          "description": "The motion study (id or name)."
        }
      },
      "required": [
        "study"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Simulate the assembly's moving rigid groups as rigid bodies under gravity, through its joints\nand motion links, from where they are now and at rest. Read-only: the design does not move.",
  "properties": {
    "drives": {
      "description": "Imposed motions: joint values made to follow a profile (the run reports what they take),\neach {joint, index?, profile} or {study, duration?}. Units: degrees for angular values and\nmm for linear ones (rates per second); the profile should start at the joint's own value.",
      "items": {
        "$ref": "#/$defs/DriveParam"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "duration": {
      "description": "Simulated time, s (> 0, at most 3600).",
      "format": "double",
      "type": "number"
    },
    "forces": {
      "description": "Force elements: motors, joint springs, springs between two parts and loads. Units: N, N·m,\nmm, degrees, N/mm, N·m/rad (see each).",
      "items": {
        "$ref": "#/$defs/ForceParam"
      },
      "type": [
        "array",
        "null"
      ]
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
    "include_reactions": {
      "description": "Return the force and torque each joint puts on its B side at every sample (default false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "integrator": {
      "anyOf": [
        {
          "$ref": "#/$defs/IntegratorParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the equations are stepped: \"rk4\" (default: fixed steps of `step`) or an adaptive\nDormand–Prince 5(4) with error control, {\"type\": \"adaptive\", \"rel_tol\"?, \"abs_tol\"?,\n\"min_step\"?, \"max_step\"?} (tolerances default 1e-6, steps 1e-9 s to the output interval;\n`step` is then unused)."
    },
    "output_interval": {
      "description": "Time between the samples returned, s (default: duration / 100; at least the step with \"rk4\").",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "output_path": {
      "description": "Also write the whole result, samples included, to this JSON file.",
      "type": [
        "string",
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
    },
    "study": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdOrName"
        },
        {
          "type": "null"
        }
      ],
      "description": "A motion study followed as drives over the simulated duration (as `drives: [{study}]`)."
    },
    "summary_only": {
      "description": "Return the `summary` only, no samples (default false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "use_joint_dynamics": {
      "description": "Apply the damping of `joint.dynamics` as a damper on each joint value (default false: joint\ndynamics are ignored; friction is not simulated).",
      "type": [
        "boolean",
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
| ` samples ` | ` array ` of ([` SimulationSample `](#output-json-schema-type-simulationsample)) | Yes | Empty with \`summary\_only\`. |  |
| ` steps ` | ` integer ` | Yes | Integration steps taken. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` output_path ` | ` string \| null ` | No | The file the whole result was written to. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` summary ` | [` SimulationSummary `](#output-json-schema-type-simulationsummary) \| ` null ` | No | Peaks and RMS values (with drives, forces, \`include\_reactions\` or \`summary\_only\`). |  |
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

### Structure: ` summary `

- ` anyOf 1 ` — [` SimulationSummary `](#output-json-schema-type-simulationsummary)
- ` anyOf 2 ` — ` null `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type DriveSample

` object `

What a drive takes at one time.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` effort ` | ` number ` | Yes | What the drive applies along the value: N·m for an angle, N for a distance. | format: ` "double" ` |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` power_w ` | ` number ` | Yes | Effort times rate, W. | format: ` "double" ` |
| ` velocity ` | ` number ` | Yes | The value's rate: degrees/s for an angle, mm/s for a distance. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type DriveSummary

` object `

A drive over the run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` max_effort ` | ` number ` | Yes | Largest absolute effort over the output samples (N·m or N). | format: ` "double" ` |
| ` max_power_w ` | ` number ` | Yes | Largest absolute power, W. | format: ` "double" ` |
| ` rms_effort ` | ` number ` | Yes |  | format: ` "double" ` |
| ` rms_power_w ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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


#### Output JSON Schema type JointReaction

` object `

What a joint puts on its B side at one time.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` force ` | ` array ` of (` number `) | Yes | World force, N. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` torque ` | ` array ` of (` number `) | Yes | World torque about the joint frame's origin, N·m. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointSummary

` object `

A joint's reaction over the run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` max_force_n ` | ` number ` | Yes | Largest force magnitude over the output samples, N. | format: ` "double" ` |
| ` max_torque_nm ` | ` number ` | Yes | Largest torque magnitude over the output samples, N·m. | format: ` "double" ` |
| ` rms_force_n ` | ` number ` | Yes | Root mean square of the force magnitude over the output samples, N. | format: ` "double" ` |
| ` rms_torque_nm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointValues

` object `

A joint's values at one time, in the units \`joint.list\` gives (degrees and mm).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` values ` | ` array ` of (` number `) | Yes |  |  |
| ` at_stop ` | ` array \| null ` | No | Which of \`values\` sit at a saved limit (present only when the joint has saved limits). |  |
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
| ` dissipated ` | ` number \| null ` | No | Energy taken out since the start by dampers (only with \`forces\` or \`use\_joint\_dynamics\`). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` input ` | ` number \| null ` | No | Work put in since the start by drives, motors and loads (only when the run has any). | format: ` "double" ` |
| ` spring ` | ` number \| null ` | No | Energy stored in springs, joint springs included (only with \`forces\` or \`use\_joint\_dynamics\`). | format: ` "double" ` |


#### Output JSON Schema type SimulationSample

` object `

The assembly at one time.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` energy ` | [` SimulationEnergy `](#output-json-schema-type-simulationenergy) | Yes |  |  |
| ` groups ` | ` array ` of ([` GroupPose `](#output-json-schema-type-grouppose)) | Yes | Every moving rigid group's frame. |  |
| ` joints ` | ` array ` of ([` JointValues `](#output-json-schema-type-jointvalues)) | Yes |  |  |
| ` time ` | ` number ` | Yes | s. | format: ` "double" ` |
| ` drives ` | ` array ` of ([` DriveSample `](#output-json-schema-type-drivesample)) | No | What each drive takes, in the order given (when there are drives). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reactions ` | ` array ` of ([` JointReaction `](#output-json-schema-type-jointreaction)) | No | Every simulated joint's reaction (when \`include\_reactions\` is true). |  |


#### Output JSON Schema type SimulationSummary

` object `

Peaks and root mean squares over the output samples (each counting once).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joints ` | ` array ` of ([` JointSummary `](#output-json-schema-type-jointsummary)) | Yes |  |  |
| ` drives ` | ` array ` of ([` DriveSummary `](#output-json-schema-type-drivesummary)) | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "DriveSample": {
      "description": "What a drive takes at one time.",
      "properties": {
        "effort": {
          "description": "What the drive applies along the value: N·m for an angle, N for a distance.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "joint": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "power_w": {
          "description": "Effort times rate, W.",
          "format": "double",
          "type": "number"
        },
        "velocity": {
          "description": "The value's rate: degrees/s for an angle, mm/s for a distance.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "joint",
        "index",
        "effort",
        "velocity",
        "power_w"
      ],
      "type": "object"
    },
    "DriveSummary": {
      "description": "A drive over the run.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "joint": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "max_effort": {
          "description": "Largest absolute effort over the output samples (N·m or N).",
          "format": "double",
          "type": "number"
        },
        "max_power_w": {
          "description": "Largest absolute power, W.",
          "format": "double",
          "type": "number"
        },
        "rms_effort": {
          "format": "double",
          "type": "number"
        },
        "rms_power_w": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "joint",
        "index",
        "max_effort",
        "rms_effort",
        "max_power_w",
        "rms_power_w"
      ],
      "type": "object"
    },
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
    "JointReaction": {
      "description": "What a joint puts on its B side at one time.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "force": {
          "description": "World force, N.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "joint": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "torque": {
          "description": "World torque about the joint frame's origin, N·m.",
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
        "joint",
        "force",
        "torque"
      ],
      "type": "object"
    },
    "JointSummary": {
      "description": "A joint's reaction over the run.",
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
        "max_force_n": {
          "description": "Largest force magnitude over the output samples, N.",
          "format": "double",
          "type": "number"
        },
        "max_torque_nm": {
          "description": "Largest torque magnitude over the output samples, N·m.",
          "format": "double",
          "type": "number"
        },
        "rms_force_n": {
          "description": "Root mean square of the force magnitude over the output samples, N.",
          "format": "double",
          "type": "number"
        },
        "rms_torque_nm": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "joint",
        "max_force_n",
        "rms_force_n",
        "max_torque_nm",
        "rms_torque_nm"
      ],
      "type": "object"
    },
    "JointValues": {
      "description": "A joint's values at one time, in the units `joint.list` gives (degrees and mm).",
      "properties": {
        "at_stop": {
          "description": "Which of `values` sit at a saved limit (present only when the joint has saved limits).",
          "items": {
            "type": "boolean"
          },
          "type": [
            "array",
            "null"
          ]
        },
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
        "dissipated": {
          "description": "Energy taken out since the start by dampers (only with `forces` or `use_joint_dynamics`).",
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
        "input": {
          "description": "Work put in since the start by drives, motors and loads (only when the run has any).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "kinetic": {
          "format": "double",
          "type": "number"
        },
        "potential": {
          "description": "Gravity's potential energy, zero at the world origin.",
          "format": "double",
          "type": "number"
        },
        "spring": {
          "description": "Energy stored in springs, joint springs included (only with `forces` or `use_joint_dynamics`).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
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
        "drives": {
          "description": "What each drive takes, in the order given (when there are drives).",
          "items": {
            "$ref": "#/$defs/DriveSample"
          },
          "type": "array"
        },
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
        "reactions": {
          "description": "Every simulated joint's reaction (when `include_reactions` is true).",
          "items": {
            "$ref": "#/$defs/JointReaction"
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
    },
    "SimulationSummary": {
      "description": "Peaks and root mean squares over the output samples (each counting once).",
      "properties": {
        "drives": {
          "items": {
            "$ref": "#/$defs/DriveSummary"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joints": {
          "items": {
            "$ref": "#/$defs/JointSummary"
          },
          "type": "array"
        }
      },
      "required": [
        "joints"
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
    "output_path": {
      "description": "The file the whole result was written to.",
      "type": [
        "string",
        "null"
      ]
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
      "description": "Empty with `summary_only`.",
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
    "summary": {
      "anyOf": [
        {
          "$ref": "#/$defs/SimulationSummary"
        },
        {
          "type": "null"
        }
      ],
      "description": "Peaks and RMS values (with drives, forces, `include_reactions` or `summary_only`)."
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
duration: s (> 0, at most 3600); step?: s (default 0.001); output_interval?: s (default duration/100, at least the step with rk4); gravity?: [x,y,z] mm/s² (default [0,0,-9806.65]); integrator?: "rk4" (default, fixed steps) or {type: "adaptive", rel_tol?, abs_tol?, min_step?, max_step?} (Dormand-Prince 5(4); tolerances default 1e-6, steps 1e-9 s to output_interval); drives?: [{joint: id|name, index?: 0, profile} or {study: id|name, duration?: s (default the simulated duration)}] (a joint value made to follow a profile; the profile's numbers are degrees for angular values and mm for linear ones, rates per second; profile: {type: constant, value} | {type: linear, value? (default the joint's value now; 0 for a motor), rate} | {type: ramp, from, to, start?, duration} (cycloidal) | {type: harmonic, offset?, amplitude, frequency (Hz), phase? (deg)} | {type: table, points: [[s, value], ...]}; start it at the joint's own value; a study's steps are spread over its duration, two keys at one step are refused; table and study drives change speed abruptly at their points, so the efforts reported miss the impulses there; driving a motion link's follower warns); study?: id|name (as drives: [{study}]); forces?: [{type: motor, joint, index?, effort: profile (N·m on angles, N on lengths)} | {type: joint_spring, joint, index?, stiffness (N·m/rad or N/mm), damping? (N·m·s/rad or N·s/mm), rest? (deg or mm)} | {type: spring, a: {occurrence, point?}, b: {occurrence, point?}, stiffness (N/mm), damping? (N·s/mm), free_length (mm), preload? (N)} | {type: load, occurrence, point?, force? [N], torque? [N·m]}] (points are world mm at the start, default the centre of mass, or the world origin on the ground: occurrence 0 or a grounded one); use_joint_dynamics?: bool (default false: apply the damping of joint.dynamics; its friction is not simulated); include_reactions?: bool (default false: per sample reactions: [{joint, force: [N], torque: [N·m]}], what the joint puts on its B side, world, about the joint frame's origin; the torque leaves out what drives, motors and joint springs apply about the joint's free axis); summary_only?: bool (default false: no samples, only the summary); output_path?: file path (also writes the whole result, samples included, as JSON; the files an agent may write only) → groups: [{group, occurrences, mass_kg}] (the moving rigid groups, as assembly.mass_properties finds them), joints: [ids] and links: [indices] simulated, samples: [{time, groups: [{group, origin, x, y, z}] (each moving group's frame, world mm), joints: [{joint, values, at_stop?}] (deg and mm; at_stop: which of the joint's values sit at a saved limit), energy: {kinetic, potential (gravity only), input? (J of work put in by drives, motors and loads, when there are any), spring?, dissipated? (J stored in springs and taken out by dampers, with forces or use_joint_dynamics)}, drives?: [{joint, index, effort (N·m or N), velocity (deg/s or mm/s), power_w}] (what each drive takes), reactions? (with include_reactions)}], summary? (with drives, forces, include_reactions or summary_only: {joints: [{joint, max_force_n, rms_force_n, max_torque_nm, rms_torque_nm}], drives: [{joint, index, max_effort, rms_effort, max_power_w, rms_power_w}]}, peaks are absolute values and RMS values are over the output samples), output_path?, steps, max_constraint_error (the maximum absolute equation residual at output samples, in mm for translations, radians for angular links and dimensionless for axis alignment), redundant_equations, warnings. Starts where the assembly is, at rest, every body at its material's density; revolute, slider, cylindrical, planar, ball and rigid joints between rigid groups, and gear, rack-and-pinion and screw links; a joint's saved limits stop and hold its values in the run (a hard stop with no bounce; a ball joint's limits are left out with a warning); a joint inside one rigid group or between fixed groups is left out. Read-only: the design does not move
```

```json
{
  "disabled_reason": "needs a component that is not grounded",
  "enabled": false,
  "icon": "play",
  "id": "motion.simulate",
  "label": "Simulate Motion",
  "panel": "",
  "params": "duration: s (> 0, at most 3600); step?: s (default 0.001); output_interval?: s (default duration/100, at least the step with rk4); gravity?: [x,y,z] mm/s² (default [0,0,-9806.65]); integrator?: \"rk4\" (default, fixed steps) or {type: \"adaptive\", rel_tol?, abs_tol?, min_step?, max_step?} (Dormand-Prince 5(4); tolerances default 1e-6, steps 1e-9 s to output_interval); drives?: [{joint: id|name, index?: 0, profile} or {study: id|name, duration?: s (default the simulated duration)}] (a joint value made to follow a profile; the profile's numbers are degrees for angular values and mm for linear ones, rates per second; profile: {type: constant, value} | {type: linear, value? (default the joint's value now; 0 for a motor), rate} | {type: ramp, from, to, start?, duration} (cycloidal) | {type: harmonic, offset?, amplitude, frequency (Hz), phase? (deg)} | {type: table, points: [[s, value], ...]}; start it at the joint's own value; a study's steps are spread over its duration, two keys at one step are refused; table and study drives change speed abruptly at their points, so the efforts reported miss the impulses there; driving a motion link's follower warns); study?: id|name (as drives: [{study}]); forces?: [{type: motor, joint, index?, effort: profile (N·m on angles, N on lengths)} | {type: joint_spring, joint, index?, stiffness (N·m/rad or N/mm), damping? (N·m·s/rad or N·s/mm), rest? (deg or mm)} | {type: spring, a: {occurrence, point?}, b: {occurrence, point?}, stiffness (N/mm), damping? (N·s/mm), free_length (mm), preload? (N)} | {type: load, occurrence, point?, force? [N], torque? [N·m]}] (points are world mm at the start, default the centre of mass, or the world origin on the ground: occurrence 0 or a grounded one); use_joint_dynamics?: bool (default false: apply the damping of joint.dynamics; its friction is not simulated); include_reactions?: bool (default false: per sample reactions: [{joint, force: [N], torque: [N·m]}], what the joint puts on its B side, world, about the joint frame's origin; the torque leaves out what drives, motors and joint springs apply about the joint's free axis); summary_only?: bool (default false: no samples, only the summary); output_path?: file path (also writes the whole result, samples included, as JSON; the files an agent may write only) → groups: [{group, occurrences, mass_kg}] (the moving rigid groups, as assembly.mass_properties finds them), joints: [ids] and links: [indices] simulated, samples: [{time, groups: [{group, origin, x, y, z}] (each moving group's frame, world mm), joints: [{joint, values, at_stop?}] (deg and mm; at_stop: which of the joint's values sit at a saved limit), energy: {kinetic, potential (gravity only), input? (J of work put in by drives, motors and loads, when there are any), spring?, dissipated? (J stored in springs and taken out by dampers, with forces or use_joint_dynamics)}, drives?: [{joint, index, effort (N·m or N), velocity (deg/s or mm/s), power_w}] (what each drive takes), reactions? (with include_reactions)}], summary? (with drives, forces, include_reactions or summary_only: {joints: [{joint, max_force_n, rms_force_n, max_torque_nm, rms_torque_nm}], drives: [{joint, index, max_effort, rms_effort, max_power_w, rms_power_w}]}, peaks are absolute values and RMS values are over the output samples), output_path?, steps, max_constraint_error (the maximum absolute equation residual at output samples, in mm for translations, radians for angular links and dimensionless for axis alignment), redundant_equations, warnings. Starts where the assembly is, at rest, every body at its material's density; revolute, slider, cylindrical, planar, ball and rigid joints between rigid groups, and gear, rack-and-pinion and screw links; a joint's saved limits stop and hold its values in the run (a hard stop with no bounce; a ball joint's limits are left out with a warning); a joint inside one rigid group or between fixed groups is left out. Read-only: the design does not move",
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
| 0.53.0 (current) | metadata changed | input: modified, output: modified |
| [0.52.0](../../0.52.0/commands/motion.simulate.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/motion.simulate.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/motion.simulate.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/motion.simulate.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
