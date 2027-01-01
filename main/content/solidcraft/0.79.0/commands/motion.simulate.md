{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "motion.simulate",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/motion.simulate.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/motion.simulate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/motion.simulate.json)

## Input JSON Schema

Simulate the assembly's moving rigid groups as rigid bodies under gravity, through its joints and motion links, from where they are now and at rest. Read-only: the design does not move.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` duration ` | ` number ` | Yes | Simulated time, s (\> 0, at most 3600). | format: ` "double" ` |
| ` dampers ` | ` array \| null ` | No | End-of-stroke dampers at joint limits, each \{joint, index?, bound, stroke, model?, c?, table?, return\_spring?, max\_energy\_per\_impact\_j?, max\_energy\_per\_hour\_j?\}; the run reports every impact and warns when one exceeds a damper's energy capacity. |  |
| ` drives ` | ` array \| null ` | No | Imposed motions: joint values made to follow a profile (the run reports what they take), each \{joint, index?, profile\} or \{study, duration?\}. Units: degrees for angular values and mm for linear ones (rates per second); the profile should start at the joint's own value. |  |
| ` end_stops ` | [` EndStopsParam `](#input-json-schema-type-endstopsparam) \| ` null ` | No | How the joints' motion limits stop the motion (a rigid stop by default, or a compliant end-stop with a stiffness and damping): \{stiffness?, damping?, limits?: \[\{joint, index?, bound?, stiffness?, damping?\}\]\}. |  |
| ` forces ` | ` array \| null ` | No | Force elements: motors, joint springs, springs between two parts and loads. Units: N, N·m, mm, degrees, N/mm, N·m/rad (see each). |  |
| ` gravity ` | ` array \| null ` | No | Gravity, mm/s² (default \[0, 0, −9806.65\]: standard gravity along −Z). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` include_reactions ` | ` boolean \| null ` | No | Return the force and torque each joint puts on its B side at every sample (default false). |  |
| ` integrator ` | [` IntegratorParam `](#input-json-schema-type-integratorparam) \| ` null ` | No | How the equations are stepped: "rk4" (default: fixed steps of \`step\`) or an adaptive Dormand–Prince 5(4) with error control, \{"type": "adaptive", "rel\_tol"?, "abs\_tol"?, "min\_step"?, "max\_step"?\} (tolerances default 1e-6, steps 1e-9 s to the output interval; \`step\` is then unused). |  |
| ` output_interval ` | ` number \| null ` | No | Time between the samples returned, s (default: duration / 100; at least the step with "rk4"). | format: ` "double" ` |
| ` output_path ` | ` string \| null ` | No | Also write the whole result, samples included, to this JSON file. |  |
| ` require_closure ` | ` boolean \| null ` | No | Reject joint separation at any accepted step, including between output samples. Defaults to true for drives starting at the assembly pose. Set true for load plots, even when the first key repositions a joint. |  |
| ` step ` | ` number \| null ` | No | Integration step, s (default 0.001). | format: ` "double" ` |
| ` study ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | A motion study followed as drives over the simulated duration (as \`drives: \[\{study\}\]\`). |  |
| ` summary_only ` | ` boolean \| null ` | No | Return the \`summary\` only, no samples (default false). |  |
| ` use_joint_dynamics ` | ` boolean \| null ` | No | Apply the damping of \`joint.dynamics\` as a damper on each joint value (default false: joint dynamics are ignored; friction is not simulated). |  |


### Structure: ` dampers `

- ` Array item ` — [` DamperParam `](#input-json-schema-type-damperparam)

### Structure: ` drives `

- ` Array item ` — [` DriveParam `](#input-json-schema-type-driveparam)

### Structure: ` end_stops `

- ` anyOf 1 ` — [` EndStopsParam `](#input-json-schema-type-endstopsparam)
- ` anyOf 2 ` — ` null `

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


#### Input JSON Schema type DamperModelParam

` "linear" ` \| ` "quadratic" ` \| ` "table" `

How a damper's force follows the compression and its speed.

- ` oneOf 1 ` — ` "linear" `: \`c·v\`, with \`c\` in N·s/mm (N·m·s/rad on an angle).
- ` oneOf 2 ` — ` "quadratic" `: \`c·v²\`, with \`c\` in N·s²/mm² (N·m·s²/rad² on an angle).
- ` oneOf 3 ` — ` "table" `: A force-stroke curve, \`table\`: \[\[stroke, force\], ...\]. It does not depend on the speed, except that it ramps up from nothing at rest to its full value over the first mm/s (deg/s) of compression speed (more with a long step on a light mass), so that a damper under a steady push settles instead of chattering.

#### Input JSON Schema type DamperParam

` object `

An end-of-stroke damper at one limit of a joint value. It is a force element that starts \`stroke\` before the limit and is compressed as the value goes on toward it: while the compression grows it resists with a force of the compression speed (\`c·v\`, \`c·v²\`) or of the compression (\`table\`), and its return spring pushes back. The joint's end-stop behind it takes over where the stroke is used up (the damper has bottomed out, and the run says so).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bound ` | [` LimitBound `](#input-json-schema-type-limitbound) | Yes | Which limit the damper is at. |  |
| ` joint ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The joint (id or name); it must be simulated and have a limit at \`bound\`. |  |
| ` stroke ` | ` number ` | Yes | How far it can be compressed, mm (degrees on an angle); at most the width of the limits (less the other damper's stroke, if the joint has one at the other limit too). | format: ` "double" ` |
| ` c ` | ` number \| null ` | No | The coefficient of "linear" and "quadratic" (≥ 0). | format: ` "double" ` |
| ` index ` | ` integer \| null ` | No | Which of its values (default 0). | minimum: ` 0 `; format: ` "uint" ` |
| ` max_energy_per_hour_j ` | ` number \| null ` | No | What it can absorb in an hour, J: the run warns when the energy it absorbed, over the simulated time and extrapolated to an hour, is more. | format: ` "double" ` |
| ` max_energy_per_impact_j ` | ` number \| null ` | No | What the damper can absorb in one impact, J: the run warns of an impact that absorbs more. | format: ` "double" ` |
| ` model ` | [` DamperModelParam `](#input-json-schema-type-dampermodelparam) \| ` null ` | No | How its force follows the compression and speed (default "linear" with \`c\`, or "table" with \`table\`). |  |
| ` return_spring ` | [` ReturnSpringParam `](#input-json-schema-type-returnspringparam) \| ` null ` | No | The internal return spring (default none). |  |
| ` table ` | ` array \| null ` | No | The points \[stroke, force\] of "table" (stroke in mm or degrees, from 0, increasing; force in N or N·m, ≥ 0): linear in between, held outside; the force ramps up with the speed over the first mm/s (deg/s), lengthened with a long fixed step on a light mass. |  |


#### Input JSON Schema type DriveParam

[` JointDrive `](#input-json-schema-type-jointdrive) \| [` StudyDrive `](#input-json-schema-type-studydrive)

A drive: a joint value on a profile, or a motion study.

- ` anyOf 1 ` — [` JointDrive `](#input-json-schema-type-jointdrive)
- ` anyOf 2 ` — [` StudyDrive `](#input-json-schema-type-studydrive)

#### Input JSON Schema type EndStopOverride

` object `

One limit (or both limits) of a joint value that stops differently from the rest.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The joint (id or name); it must be simulated and have the limit. |  |
| ` bound ` | [` LimitBound `](#input-json-schema-type-limitbound) \| ` null ` | No | Which limit (default both). |  |
| ` damping ` | ` number \| null ` | No | Its damping (needs a stiffness, here or in \`end\_stops\`). | format: ` "double" ` |
| ` index ` | ` integer \| null ` | No | Which of its values (default 0). | minimum: ` 0 `; format: ` "uint" ` |
| ` stiffness ` | ` number \| null ` | No | A compliant end-stop with this stiffness (\> 0). | format: ` "double" ` |


#### Input JSON Schema type EndStopsParam

` object `

How the joints' motion limits stop the motion. Each saved limit of a simulated joint is a rigid stop by default (a hard stop with no bounce: the value that reaches it loses its speed toward it, and the impact is reported); a \`stiffness\` makes them compliant, one-sided spring-dampers that only push back, both limits of a value alike. A compliant end-stop a value starts past pushes it back at once. A value that a drive or a motion link imposes keeps its rigid stops (the run says so).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` damping ` | ` number \| null ` | No | Damping of the compliant end-stops (default 0), N·s/mm or N·m·s/rad; needs \`stiffness\`. | format: ` "double" ` |
| ` limits ` | ` array \| null ` | No | End-stops that differ from the others, each \{joint, index?, bound?, stiffness?, damping?\}. |  |
| ` stiffness ` | ` number \| null ` | No | Makes every end-stop compliant: its stiffness, N/mm on a length, N·m/rad on an angle (\> 0). | format: ` "double" ` |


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


#### Input JSON Schema type LimitBound

` "min" ` \| ` "max" `

Which end of a joint value's limits.

- ` oneOf 1 ` — ` "min" `: The lower limit: stops the value going down.
- ` oneOf 2 ` — ` "max" `: The upper limit: stops the value going up.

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

#### Input JSON Schema type ReturnSpringParam

` object `

A damper's internal return spring: it pushes the value back out by \`stiffness·x + preload\` (x the compression) whatever the speed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` stiffness ` | ` number ` | Yes | N/mm on a length, N·m/rad on an angle (≥ 0). | format: ` "double" ` |
| ` preload ` | ` number \| null ` | No | Its force at the start of the stroke, N or N·m (default 0). | format: ` "double" ` |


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
    "DamperModelParam": {
      "description": "How a damper's force follows the compression and its speed.",
      "oneOf": [
        {
          "const": "linear",
          "description": "`c·v`, with `c` in N·s/mm (N·m·s/rad on an angle).",
          "type": "string"
        },
        {
          "const": "quadratic",
          "description": "`c·v²`, with `c` in N·s²/mm² (N·m·s²/rad² on an angle).",
          "type": "string"
        },
        {
          "const": "table",
          "description": "A force-stroke curve, `table`: [[stroke, force], ...]. It does not depend on the speed, except that it ramps up\nfrom nothing at rest to its full value over the first mm/s (deg/s) of compression speed (more with a long step on a\nlight mass), so that a damper under a steady push settles instead of chattering.",
          "type": "string"
        }
      ]
    },
    "DamperParam": {
      "additionalProperties": false,
      "description": "An end-of-stroke damper at one limit of a joint value. It is a force element that starts\n`stroke` before the limit and is compressed as the value goes on toward it: while the\ncompression grows it resists with a force of the compression speed (`c·v`, `c·v²`) or of the\ncompression (`table`), and its return spring pushes back. The joint's end-stop behind it takes\nover where the stroke is used up (the damper has bottomed out, and the run says so).",
      "properties": {
        "bound": {
          "$ref": "#/$defs/LimitBound",
          "description": "Which limit the damper is at."
        },
        "c": {
          "description": "The coefficient of \"linear\" and \"quadratic\" (≥ 0).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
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
          "description": "The joint (id or name); it must be simulated and have a limit at `bound`."
        },
        "max_energy_per_hour_j": {
          "description": "What it can absorb in an hour, J: the run warns when the energy it absorbed, over the\nsimulated time and extrapolated to an hour, is more.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "max_energy_per_impact_j": {
          "description": "What the damper can absorb in one impact, J: the run warns of an impact that absorbs more.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "model": {
          "anyOf": [
            {
              "$ref": "#/$defs/DamperModelParam"
            },
            {
              "type": "null"
            }
          ],
          "description": "How its force follows the compression and speed (default \"linear\" with `c`, or \"table\" with `table`)."
        },
        "return_spring": {
          "anyOf": [
            {
              "$ref": "#/$defs/ReturnSpringParam"
            },
            {
              "type": "null"
            }
          ],
          "description": "The internal return spring (default none)."
        },
        "stroke": {
          "description": "How far it can be compressed, mm (degrees on an angle); at most the width of the limits\n(less the other damper's stroke, if the joint has one at the other limit too).",
          "format": "double",
          "type": "number"
        },
        "table": {
          "description": "The points [stroke, force] of \"table\" (stroke in mm or degrees, from 0, increasing; force in N or N·m, ≥ 0): linear in between, held outside; the force ramps up with the speed over the first mm/s (deg/s), lengthened with a long fixed step on a light mass.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "joint",
        "bound",
        "stroke"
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
    "EndStopOverride": {
      "additionalProperties": false,
      "description": "One limit (or both limits) of a joint value that stops differently from the rest.",
      "properties": {
        "bound": {
          "anyOf": [
            {
              "$ref": "#/$defs/LimitBound"
            },
            {
              "type": "null"
            }
          ],
          "description": "Which limit (default both)."
        },
        "damping": {
          "description": "Its damping (needs a stiffness, here or in `end_stops`).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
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
          "description": "The joint (id or name); it must be simulated and have the limit."
        },
        "stiffness": {
          "description": "A compliant end-stop with this stiffness (> 0).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "joint"
      ],
      "type": "object"
    },
    "EndStopsParam": {
      "additionalProperties": false,
      "description": "How the joints' motion limits stop the motion. Each saved limit of a simulated joint is a rigid\nstop by default (a hard stop with no bounce: the value that reaches it loses its speed toward\nit, and the impact is reported); a `stiffness` makes them compliant, one-sided spring-dampers\nthat only push back, both limits of a value alike. A compliant end-stop a value starts past\npushes it back at once. A value that a drive or a motion link imposes keeps its rigid stops\n(the run says so).",
      "properties": {
        "damping": {
          "description": "Damping of the compliant end-stops (default 0), N·s/mm or N·m·s/rad; needs `stiffness`.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "limits": {
          "description": "End-stops that differ from the others, each {joint, index?, bound?, stiffness?, damping?}.",
          "items": {
            "$ref": "#/$defs/EndStopOverride"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "stiffness": {
          "description": "Makes every end-stop compliant: its stiffness, N/mm on a length, N·m/rad on an angle (> 0).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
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
    "LimitBound": {
      "description": "Which end of a joint value's limits.",
      "oneOf": [
        {
          "const": "min",
          "description": "The lower limit: stops the value going down.",
          "type": "string"
        },
        {
          "const": "max",
          "description": "The upper limit: stops the value going up.",
          "type": "string"
        }
      ]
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
    "ReturnSpringParam": {
      "additionalProperties": false,
      "description": "A damper's internal return spring: it pushes the value back out by `stiffness·x + preload`\n(x the compression) whatever the speed.",
      "properties": {
        "preload": {
          "description": "Its force at the start of the stroke, N or N·m (default 0).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "stiffness": {
          "description": "N/mm on a length, N·m/rad on an angle (≥ 0).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "stiffness"
      ],
      "type": "object"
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
    "dampers": {
      "description": "End-of-stroke dampers at joint limits, each {joint, index?, bound, stroke, model?, c?, table?,\nreturn_spring?, max_energy_per_impact_j?, max_energy_per_hour_j?}; the run reports every\nimpact and warns when one exceeds a damper's energy capacity.",
      "items": {
        "$ref": "#/$defs/DamperParam"
      },
      "type": [
        "array",
        "null"
      ]
    },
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
    "end_stops": {
      "anyOf": [
        {
          "$ref": "#/$defs/EndStopsParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the joints' motion limits stop the motion (a rigid stop by default, or a compliant\nend-stop with a stiffness and damping): {stiffness?, damping?, limits?: [{joint, index?,\nbound?, stiffness?, damping?}]}."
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
    "require_closure": {
      "description": "Reject joint separation at any accepted step, including between output samples. Defaults to true\nfor drives starting at the assembly pose. Set true for load plots,\neven when the first key repositions a joint.",
      "type": [
        "boolean",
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
| ` impacts ` | ` array ` of ([` ImpactReport `](#output-json-schema-type-impactreport)) | No | Every impact on a joint limit's end-stop or on a damper, by time (when there are any; at most the first 1000 are listed, with a warning). |  |
| ` joint_settings ` | [` JointSettingsReport `](#output-json-schema-type-jointsettingsreport) \| ` null ` | No | What the run made of each saved setting of the joints (\`joint.dynamics\`, \`joint.limits\`): applied, only warned about, or left for an OpenUSD physics export. |  |
| ` output_path ` | ` string \| null ` | No | The file the whole result was written to. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` summary ` | [` SimulationSummary `](#output-json-schema-type-simulationsummary) \| ` null ` | No | Peaks and RMS values (with drives, forces, \`include\_reactions\` or \`summary\_only\`). |  |
| ` warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` groups `

- ` Array item ` — [` SimulatedGroup `](#output-json-schema-type-simulatedgroup)

### Structure: ` impacts `

- ` Array item ` — [` ImpactReport `](#output-json-schema-type-impactreport)

### Structure: ` joint_settings `

- ` anyOf 1 ` — [` JointSettingsReport `](#output-json-schema-type-jointsettingsreport)
- ` anyOf 2 ` — ` null `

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

#### Output JSON Schema type AttributeReport

` object `

An OpenUSD attribute that holds a setting.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` found ` | ` number \| null ` | No | With \`read\_back\`: the value found, in the setting's \`unit\`. | format: ` "double" ` |
| ` read_back ` | [` ReadState `](#output-json-schema-type-readstate) \| ` null ` | No | With \`read\_back\`: whether the file read again holds the value. |  |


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


#### Output JSON Schema type FileState

` "written" ` \| ` "read_back" `

How far an exported file was checked.

- ` oneOf 1 ` — ` "written" `: Written, not read again.
- ` oneOf 2 ` — ` "read_back" `: Written and read again (\`read\_back: true\`): each attribute says what was found.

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


#### Output JSON Schema type ImpactElement

` "end_stop" ` \| ` "compliant_stop" ` \| ` "damper" `

What took the impact.

- ` oneOf 1 ` — ` "end_stop" `: The rigid stop at a joint limit (a hard stop with no bounce).
- ` oneOf 2 ` — ` "compliant_stop" `: A compliant end-stop at a joint limit.
- ` oneOf 3 ` — ` "damper" `: A damper.

#### Output JSON Schema type ImpactReport

` object `

One impact of a joint value on an end-stop or a damper.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` absorbed_energy_j ` | ` number ` | Yes | The energy the impact took out of the motion, J: the kinetic energy a rigid stop took from what it stopped, or what the damping dissipated during the contact (a damper's return spring gives its part back). | format: ` "double" ` |
| ` arrival_speed ` | ` number ` | Yes | The speed of the value toward the stop on arrival: degrees/s on an angle, mm/s on a length. | format: ` "double" ` |
| ` bound ` | [` LimitBound `](#output-json-schema-type-limitbound) | Yes | Which limit: "min" or "max". |  |
| ` element ` | [` ImpactElement `](#output-json-schema-type-impactelement) | Yes | What took the impact. |  |
| ` index ` | ` integer ` | Yes | Which of its values. | minimum: ` 0 `; format: ` "uint" ` |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` time ` | ` number ` | Yes | When the value reached it, s. | format: ` "double" ` |
| ` bottomed_out ` | ` boolean \| null ` | No | Whether the damper was compressed to the end of its stroke (dampers only). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` impulse ` | ` number \| null ` | No | The impulse of a rigid end-stop, N·s or N·m·s. | format: ` "double" ` |
| ` peak_force ` | ` number \| null ` | No | The greatest force (N) or torque (N·m) a damper or compliant stop put on the value, at the instants the run stepped through; left out for a rigid end-stop (its force is an impulse). | format: ` "double" ` |
| ` stroke_used ` | ` number \| null ` | No | A damper's deepest compression, or a compliant stop's penetration: mm or degrees. | format: ` "double" ` |


#### Output JSON Schema type JointReaction

` object `

What a joint puts on its B side at one time.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` force ` | ` array ` of (` number `) | Yes | World force, N. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` torque ` | ` array ` of (` number `) | Yes | World torque about the joint frame's origin, N·m. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointReadBack

` object `

A joint found in a file read again.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sides ` | [` SidesRead `](#output-json-schema-type-sidesread) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` parts ` | ` array ` of (` string `) | No | The parts it joins (\`physics:body0\`, then \`physics:body1\`; empty for the world). |  |
| ` positive ` | [` PositiveMotion `](#output-json-schema-type-positivemotion) \| ` null ` | No | What a growing value moves in the file, where the design says the same of its one value. |  |
| ` prim ` | ` string \| null ` | No | Its prim; none when the file does not hold the joint. |  |


#### Output JSON Schema type JointReport

` object `

A read-only breakdown of one joint.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` child ` | [` SideReport `](#output-json-schema-type-sidereport) | Yes | Side B: a positive value moves it against the parent. |  |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` parent ` | [` SideReport `](#output-json-schema-type-sidereport) | Yes | Side A. |  |
| ` state ` | [` JointState `](#output-json-schema-type-jointstate) | Yes |  |  |
| ` type ` | ` string ` | Yes | revolute, slider, cylindrical, … |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` read_back ` | [` JointReadBack `](#output-json-schema-type-jointreadback) \| ` null ` | No | With \`read\_back\`: the joint as the file holds it. |  |
| ` reason ` | ` string \| null ` | No | Why it is left out. |  |
| ` values ` | ` array ` of ([` ValueReport `](#output-json-schema-type-valuereport)) | No | Its values, one for each degree of freedom; none for a rigid joint. |  |


#### Output JSON Schema type JointSettingsReport

` object `

Every joint of the assembly with its saved settings, value by value. Read-only: it changes neither the run nor the file.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` collision ` | [` SettingRole `](#output-json-schema-type-settingrole) | Yes | What the bodies' collision shapes (\`body.collision\`) do. |  |
| ` joints ` | ` array ` of ([` JointReport `](#output-json-schema-type-jointreport)) | Yes |  |  |
| ` of ` | [` SettingsOf `](#output-json-schema-type-settingsof) | Yes |  |  |
| ` file ` | [` FileState `](#output-json-schema-type-filestate) \| ` null ` | No | An export: whether the file was read again. \`written\` says only that the file holds the values, not what a simulator does with them. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointState

` string `

Whether a joint is part of the run or the file. enum: ` ["simulated", "written", "left_out"] `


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


#### Output JSON Schema type LimitBound

` "min" ` \| ` "max" `

Which end of a joint value's limits.

- ` oneOf 1 ` — ` "min" `: The lower limit: stops the value going down.
- ` oneOf 2 ` — ` "max" `: The upper limit: stops the value going up.

#### Output JSON Schema type MotionSense

` "turns_right_handed" ` \| ` "slides_along" `

How a joint value moves.

- ` oneOf 1 ` — ` "turns_right_handed" `: Turns right-handed about the axis.
- ` oneOf 2 ` — ` "slides_along" `: Slides along the axis.

#### Output JSON Schema type MovingSide

` "child" ` \| ` "parent" ` \| ` "child_against_parent" `

The side of a joint that moves as its value grows.

- ` oneOf 1 ` — ` "child" `: The child: the parent is fixed.
- ` oneOf 2 ` — ` "parent" `: The parent: the child is fixed.
- ` oneOf 3 ` — ` "child_against_parent" `: The child against the parent: neither is fixed.

#### Output JSON Schema type PositiveMotion

` object `

What moves in the world as a joint value grows. Two joints that differ only in which side is the parent have opposite axes and opposite values for one motion.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | The axis, a world unit vector. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` moves ` | [` MovingSide `](#output-json-schema-type-movingside) | Yes |  |  |
| ` origin ` | ` array ` of (` number `) | Yes | The joint's origin on its parent, world mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` sense ` | [` MotionSense `](#output-json-schema-type-motionsense) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ReadState

` "same" ` \| ` "different" ` \| ` "missing" `

What reading a file again found of a value.

- ` oneOf 1 ` — ` "same" `: The same number, to the file's single precision.
- ` oneOf 2 ` — ` "different" `: Another number.
- ` oneOf 3 ` — ` "missing" `: None.

#### Output JSON Schema type SettingName

` string `

A saved number of a joint value. enum: ` ["damping", "friction", "armature", "effort_limit", "speed_limit", "drive_stiffness", "drive_damping", "drive_target", "lower_limit", "upper_limit"] `


#### Output JSON Schema type SettingReport

` object `

One setting of a joint value.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` role ` | [` SettingRole `](#output-json-schema-type-settingrole) | Yes |  |  |
| ` setting ` | [` SettingName `](#output-json-schema-type-settingname) | Yes |  |  |
| ` source ` | [` SettingSource `](#output-json-schema-type-settingsource) | Yes |  |  |
| ` unit ` | ` string ` | Yes | Of \`saved\`, \`effective\` and the values read back. |  |
| ` attributes ` | ` array ` of ([` AttributeReport `](#output-json-schema-type-attributereport)) | No | The OpenUSD attributes that hold it. OpenUSD states angles in degrees, so the numbers in the file differ from \`effective\`. |  |
| ` effective ` | ` number \| null ` | No | The number that acted in the run or that the file holds; none when the setting did nothing there. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No |  |  |
| ` saved ` | ` number \| null ` | No | The number the design saves; none when it was worked out. | format: ` "double" ` |


#### Output JSON Schema type SettingRole

` "applied" ` \| ` "warning_only" ` \| ` "export_only" ` \| ` "written" ` \| ` "not_used" ` \| ` "left_out" ` \| ` "unsupported" `

What became of a setting.

- ` oneOf 1 ` — ` "applied" `: The run used it: \`effective\` acted on the motion.
- ` oneOf 2 ` — ` "warning_only" `: The run did not use it, and only warns about it.
- ` oneOf 3 ` — ` "export_only" `: The run did not use it; an OpenUSD physics export of the joint writes it.
- ` oneOf 4 ` — ` "written" `: The file holds it. This does not say that a simulator uses it.
- ` oneOf 5 ` — ` "not_used" `: Neither the run nor an OpenUSD physics export takes it.
- ` oneOf 6 ` — ` "left_out" `: The file does not hold it.
- ` oneOf 7 ` — ` "unsupported" `: The saved number is out of the range a joint can hold, so it is ignored.

#### Output JSON Schema type SettingSource

` "joint_dynamics" ` \| ` "joint_limits" ` \| ` "motion_link" `

Where the effective value comes from.

- ` oneOf 1 ` — ` "joint_dynamics" `: Saved with \`joint.dynamics\`.
- ` oneOf 2 ` — ` "joint_limits" `: Saved with \`joint.limits\`.
- ` oneOf 3 ` — ` "motion_link" `: The range of the joint that drives it, through a motion link: the joint saves none.

#### Output JSON Schema type SettingsOf

` "run" ` \| ` "openusd_export" `

What the settings were worked out for.

- ` oneOf 1 ` — ` "run" `: A \`motion.simulate\` run.
- ` oneOf 2 ` — ` "openusd_export" `: An OpenUSD file with physics.

#### Output JSON Schema type SideReport

` object `

One side of a joint.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` collision_shapes ` | ` object ` | Yes | How many bodies of its component have each collision shape (auto, mesh, box, …). |  |
| ` fixed ` | ` boolean ` | Yes | Whether it stays put: grounded, or tied to something that is. |  |
| ` merged_count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` occurrence ` | ` integer ` | Yes | 0 for the design itself. | minimum: ` 0 `; format: ` "uint64" ` |
| ` path ` | ` string ` | Yes | The occurrence names from the top of the assembly down (\`/\` between); empty for the design itself. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` merged_with ` | ` array ` of (` string `) | No | Other occurrences that are one body with it (at most 16; \`merged\_count\` counts them all). An export writes each placement as a body of its own. |  |


#### Output JSON Schema type SidesRead

` string ` \| ` "same" ` \| ` "swapped" ` \| ` "different" `

How the two sides of a joint read from a file compare with the design's.

- ` oneOf 1 ` — ` string `: enum: ` ["missing"] `
- ` oneOf 2 ` — ` "same" `: The same parent and child, their frames in the same places.
- ` oneOf 3 ` — ` "swapped" `: Parent and child changed places: the values count the other way.
- ` oneOf 4 ` — ` "different" `: Other parts, or frames in other places.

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


#### Output JSON Schema type ValueInput

` "imposed_motion" ` \| ` "motor" ` \| ` "joint_spring" ` \| ` "motion_link" ` \| ` "position_drive" `

What acts on a joint value beside gravity and contact with its limits.

- ` oneOf 1 ` — ` "imposed_motion" `: A drive of the run: the value follows a profile whatever effort that takes.
- ` oneOf 2 ` — ` "motor" `: A motor of the run: a given effort, and the motion that follows from it.
- ` oneOf 3 ` — ` "joint_spring" `: A joint spring of the run.
- ` oneOf 4 ` — ` "motion_link" `: A motion link that this value follows.
- ` oneOf 5 ` — ` "position_drive" `: The saved position drive, written in the file.

#### Output JSON Schema type ValueReport

` object `

One value (degree of freedom) of a joint.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes | angle, distance, … |  |
| ` unit ` | ` string ` | Yes | deg or mm. |  |
| ` value ` | ` number ` | Yes | Where it stands (deg or mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` inputs ` | ` array ` of ([` ValueInput `](#output-json-schema-type-valueinput)) | No | What drives it. |  |
| ` not_saved ` | ` array ` of ([` SettingName `](#output-json-schema-type-settingname)) | No | The settings it saves nothing for. |  |
| ` positive ` | [` PositiveMotion `](#output-json-schema-type-positivemotion) \| ` null ` | No | What a growing value moves; none where neither side can move or the value has no axis of its own (a ball joint's). |  |
| ` settings ` | ` array ` of ([` SettingReport `](#output-json-schema-type-settingreport)) | No | The settings it saves, and those worked out for it. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "AttributeReport": {
      "description": "An OpenUSD attribute that holds a setting.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "found": {
          "description": "With `read_back`: the value found, in the setting's `unit`.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "name": {
          "type": "string"
        },
        "read_back": {
          "anyOf": [
            {
              "$ref": "#/$defs/ReadState"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `read_back`: whether the file read again holds the value."
        }
      },
      "required": [
        "name"
      ],
      "type": "object"
    },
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
    "FileState": {
      "description": "How far an exported file was checked.",
      "oneOf": [
        {
          "const": "written",
          "description": "Written, not read again.",
          "type": "string"
        },
        {
          "const": "read_back",
          "description": "Written and read again (`read_back: true`): each attribute says what was found.",
          "type": "string"
        }
      ]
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
    "ImpactElement": {
      "description": "What took the impact.",
      "oneOf": [
        {
          "const": "end_stop",
          "description": "The rigid stop at a joint limit (a hard stop with no bounce).",
          "type": "string"
        },
        {
          "const": "compliant_stop",
          "description": "A compliant end-stop at a joint limit.",
          "type": "string"
        },
        {
          "const": "damper",
          "description": "A damper.",
          "type": "string"
        }
      ]
    },
    "ImpactReport": {
      "description": "One impact of a joint value on an end-stop or a damper.",
      "properties": {
        "absorbed_energy_j": {
          "description": "The energy the impact took out of the motion, J: the kinetic energy a rigid stop took\nfrom what it stopped, or what the damping dissipated during the contact (a damper's\nreturn spring gives its part back).",
          "format": "double",
          "type": "number"
        },
        "arrival_speed": {
          "description": "The speed of the value toward the stop on arrival: degrees/s on an angle, mm/s on a length.",
          "format": "double",
          "type": "number"
        },
        "bottomed_out": {
          "description": "Whether the damper was compressed to the end of its stroke (dampers only).",
          "type": [
            "boolean",
            "null"
          ]
        },
        "bound": {
          "$ref": "#/$defs/LimitBound",
          "description": "Which limit: \"min\" or \"max\"."
        },
        "element": {
          "$ref": "#/$defs/ImpactElement",
          "description": "What took the impact."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "impulse": {
          "description": "The impulse of a rigid end-stop, N·s or N·m·s.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "index": {
          "description": "Which of its values.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "joint": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "peak_force": {
          "description": "The greatest force (N) or torque (N·m) a damper or compliant stop put on the value, at the\ninstants the run stepped through; left out for a rigid end-stop (its force is an impulse).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "stroke_used": {
          "description": "A damper's deepest compression, or a compliant stop's penetration: mm or degrees.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "time": {
          "description": "When the value reached it, s.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "time",
        "joint",
        "index",
        "bound",
        "element",
        "arrival_speed",
        "absorbed_energy_j"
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
    "JointReadBack": {
      "description": "A joint found in a file read again.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "parts": {
          "description": "The parts it joins (`physics:body0`, then `physics:body1`; empty for the world).",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "positive": {
          "anyOf": [
            {
              "$ref": "#/$defs/PositiveMotion"
            },
            {
              "type": "null"
            }
          ],
          "description": "What a growing value moves in the file, where the design says the same of its one value."
        },
        "prim": {
          "description": "Its prim; none when the file does not hold the joint.",
          "type": [
            "string",
            "null"
          ]
        },
        "sides": {
          "$ref": "#/$defs/SidesRead"
        }
      },
      "required": [
        "sides"
      ],
      "type": "object"
    },
    "JointReport": {
      "description": "A read-only breakdown of one joint.",
      "properties": {
        "child": {
          "$ref": "#/$defs/SideReport",
          "description": "Side B: a positive value moves it against the parent."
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
        "name": {
          "type": "string"
        },
        "parent": {
          "$ref": "#/$defs/SideReport",
          "description": "Side A."
        },
        "read_back": {
          "anyOf": [
            {
              "$ref": "#/$defs/JointReadBack"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `read_back`: the joint as the file holds it."
        },
        "reason": {
          "description": "Why it is left out.",
          "type": [
            "string",
            "null"
          ]
        },
        "state": {
          "$ref": "#/$defs/JointState"
        },
        "type": {
          "description": "revolute, slider, cylindrical, …",
          "type": "string"
        },
        "values": {
          "description": "Its values, one for each degree of freedom; none for a rigid joint.",
          "items": {
            "$ref": "#/$defs/ValueReport"
          },
          "type": "array"
        }
      },
      "required": [
        "joint",
        "name",
        "type",
        "state",
        "parent",
        "child"
      ],
      "type": "object"
    },
    "JointSettingsReport": {
      "description": "Every joint of the assembly with its saved settings, value by value. Read-only: it changes\nneither the run nor the file.",
      "properties": {
        "collision": {
          "$ref": "#/$defs/SettingRole",
          "description": "What the bodies' collision shapes (`body.collision`) do."
        },
        "file": {
          "anyOf": [
            {
              "$ref": "#/$defs/FileState"
            },
            {
              "type": "null"
            }
          ],
          "description": "An export: whether the file was read again. `written` says only that the file holds the\nvalues, not what a simulator does with them."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joints": {
          "items": {
            "$ref": "#/$defs/JointReport"
          },
          "type": "array"
        },
        "of": {
          "$ref": "#/$defs/SettingsOf"
        }
      },
      "required": [
        "of",
        "collision",
        "joints"
      ],
      "type": "object"
    },
    "JointState": {
      "description": "Whether a joint is part of the run or the file.",
      "enum": [
        "simulated",
        "written",
        "left_out"
      ],
      "type": "string"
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
    "LimitBound": {
      "description": "Which end of a joint value's limits.",
      "oneOf": [
        {
          "const": "min",
          "description": "The lower limit: stops the value going down.",
          "type": "string"
        },
        {
          "const": "max",
          "description": "The upper limit: stops the value going up.",
          "type": "string"
        }
      ]
    },
    "MotionSense": {
      "description": "How a joint value moves.",
      "oneOf": [
        {
          "const": "turns_right_handed",
          "description": "Turns right-handed about the axis.",
          "type": "string"
        },
        {
          "const": "slides_along",
          "description": "Slides along the axis.",
          "type": "string"
        }
      ]
    },
    "MovingSide": {
      "description": "The side of a joint that moves as its value grows.",
      "oneOf": [
        {
          "const": "child",
          "description": "The child: the parent is fixed.",
          "type": "string"
        },
        {
          "const": "parent",
          "description": "The parent: the child is fixed.",
          "type": "string"
        },
        {
          "const": "child_against_parent",
          "description": "The child against the parent: neither is fixed.",
          "type": "string"
        }
      ]
    },
    "PositiveMotion": {
      "description": "What moves in the world as a joint value grows. Two joints that differ only in which side is\nthe parent have opposite axes and opposite values for one motion.",
      "properties": {
        "axis": {
          "description": "The axis, a world unit vector.",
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
        "moves": {
          "$ref": "#/$defs/MovingSide"
        },
        "origin": {
          "description": "The joint's origin on its parent, world mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "sense": {
          "$ref": "#/$defs/MotionSense"
        }
      },
      "required": [
        "moves",
        "sense",
        "axis",
        "origin"
      ],
      "type": "object"
    },
    "ReadState": {
      "description": "What reading a file again found of a value.",
      "oneOf": [
        {
          "const": "same",
          "description": "The same number, to the file's single precision.",
          "type": "string"
        },
        {
          "const": "different",
          "description": "Another number.",
          "type": "string"
        },
        {
          "const": "missing",
          "description": "None.",
          "type": "string"
        }
      ]
    },
    "SettingName": {
      "description": "A saved number of a joint value.",
      "enum": [
        "damping",
        "friction",
        "armature",
        "effort_limit",
        "speed_limit",
        "drive_stiffness",
        "drive_damping",
        "drive_target",
        "lower_limit",
        "upper_limit"
      ],
      "type": "string"
    },
    "SettingReport": {
      "description": "One setting of a joint value.",
      "properties": {
        "attributes": {
          "description": "The OpenUSD attributes that hold it. OpenUSD states angles in degrees, so the numbers in\nthe file differ from `effective`.",
          "items": {
            "$ref": "#/$defs/AttributeReport"
          },
          "type": "array"
        },
        "effective": {
          "description": "The number that acted in the run or that the file holds; none when the setting did\nnothing there.",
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
        "note": {
          "type": [
            "string",
            "null"
          ]
        },
        "role": {
          "$ref": "#/$defs/SettingRole"
        },
        "saved": {
          "description": "The number the design saves; none when it was worked out.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "setting": {
          "$ref": "#/$defs/SettingName"
        },
        "source": {
          "$ref": "#/$defs/SettingSource"
        },
        "unit": {
          "description": "Of `saved`, `effective` and the values read back.",
          "type": "string"
        }
      },
      "required": [
        "setting",
        "unit",
        "source",
        "role"
      ],
      "type": "object"
    },
    "SettingRole": {
      "description": "What became of a setting.",
      "oneOf": [
        {
          "const": "applied",
          "description": "The run used it: `effective` acted on the motion.",
          "type": "string"
        },
        {
          "const": "warning_only",
          "description": "The run did not use it, and only warns about it.",
          "type": "string"
        },
        {
          "const": "export_only",
          "description": "The run did not use it; an OpenUSD physics export of the joint writes it.",
          "type": "string"
        },
        {
          "const": "written",
          "description": "The file holds it. This does not say that a simulator uses it.",
          "type": "string"
        },
        {
          "const": "not_used",
          "description": "Neither the run nor an OpenUSD physics export takes it.",
          "type": "string"
        },
        {
          "const": "left_out",
          "description": "The file does not hold it.",
          "type": "string"
        },
        {
          "const": "unsupported",
          "description": "The saved number is out of the range a joint can hold, so it is ignored.",
          "type": "string"
        }
      ]
    },
    "SettingSource": {
      "description": "Where the effective value comes from.",
      "oneOf": [
        {
          "const": "joint_dynamics",
          "description": "Saved with `joint.dynamics`.",
          "type": "string"
        },
        {
          "const": "joint_limits",
          "description": "Saved with `joint.limits`.",
          "type": "string"
        },
        {
          "const": "motion_link",
          "description": "The range of the joint that drives it, through a motion link: the joint saves none.",
          "type": "string"
        }
      ]
    },
    "SettingsOf": {
      "description": "What the settings were worked out for.",
      "oneOf": [
        {
          "const": "run",
          "description": "A `motion.simulate` run.",
          "type": "string"
        },
        {
          "const": "openusd_export",
          "description": "An OpenUSD file with physics.",
          "type": "string"
        }
      ]
    },
    "SideReport": {
      "description": "One side of a joint.",
      "properties": {
        "collision_shapes": {
          "additionalProperties": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "description": "How many bodies of its component have each collision shape (auto, mesh, box, …).",
          "type": "object"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fixed": {
          "description": "Whether it stays put: grounded, or tied to something that is.",
          "type": "boolean"
        },
        "merged_count": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "merged_with": {
          "description": "Other occurrences that are one body with it (at most 16; `merged_count` counts them all).\nAn export writes each placement as a body of its own.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "occurrence": {
          "description": "0 for the design itself.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "path": {
          "description": "The occurrence names from the top of the assembly down (`/` between); empty for the design\nitself.",
          "type": "string"
        }
      },
      "required": [
        "occurrence",
        "path",
        "fixed",
        "merged_count",
        "collision_shapes"
      ],
      "type": "object"
    },
    "SidesRead": {
      "description": "How the two sides of a joint read from a file compare with the design's.",
      "oneOf": [
        {
          "enum": [
            "missing"
          ],
          "type": "string"
        },
        {
          "const": "same",
          "description": "The same parent and child, their frames in the same places.",
          "type": "string"
        },
        {
          "const": "swapped",
          "description": "Parent and child changed places: the values count the other way.",
          "type": "string"
        },
        {
          "const": "different",
          "description": "Other parts, or frames in other places.",
          "type": "string"
        }
      ]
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
    },
    "ValueInput": {
      "description": "What acts on a joint value beside gravity and contact with its limits.",
      "oneOf": [
        {
          "const": "imposed_motion",
          "description": "A drive of the run: the value follows a profile whatever effort that takes.",
          "type": "string"
        },
        {
          "const": "motor",
          "description": "A motor of the run: a given effort, and the motion that follows from it.",
          "type": "string"
        },
        {
          "const": "joint_spring",
          "description": "A joint spring of the run.",
          "type": "string"
        },
        {
          "const": "motion_link",
          "description": "A motion link that this value follows.",
          "type": "string"
        },
        {
          "const": "position_drive",
          "description": "The saved position drive, written in the file.",
          "type": "string"
        }
      ]
    },
    "ValueReport": {
      "description": "One value (degree of freedom) of a joint.",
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
        "inputs": {
          "description": "What drives it.",
          "items": {
            "$ref": "#/$defs/ValueInput"
          },
          "type": "array"
        },
        "name": {
          "description": "angle, distance, …",
          "type": "string"
        },
        "not_saved": {
          "description": "The settings it saves nothing for.",
          "items": {
            "$ref": "#/$defs/SettingName"
          },
          "type": "array"
        },
        "positive": {
          "anyOf": [
            {
              "$ref": "#/$defs/PositiveMotion"
            },
            {
              "type": "null"
            }
          ],
          "description": "What a growing value moves; none where neither side can move or the value has no axis of\nits own (a ball joint's)."
        },
        "settings": {
          "description": "The settings it saves, and those worked out for it.",
          "items": {
            "$ref": "#/$defs/SettingReport"
          },
          "type": "array"
        },
        "unit": {
          "description": "deg or mm.",
          "type": "string"
        },
        "value": {
          "description": "Where it stands (deg or mm).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "index",
        "name",
        "value",
        "unit"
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
    "impacts": {
      "description": "Every impact on a joint limit's end-stop or on a damper, by time (when there are any; at most\nthe first 1000 are listed, with a warning).",
      "items": {
        "$ref": "#/$defs/ImpactReport"
      },
      "type": "array"
    },
    "joint_settings": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointSettingsReport"
        },
        {
          "type": "null"
        }
      ],
      "description": "What the run made of each saved setting of the joints (`joint.dynamics`, `joint.limits`):\napplied, only warned about, or left for an OpenUSD physics export."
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
duration: s (> 0, at most 3600); step?: s (default 0.001); output_interval?: s (default duration/100, at least the step with rk4); gravity?: [x,y,z] mm/s² (default [0,0,-9806.65]); integrator?: "rk4" (default, fixed steps) or {type: "adaptive", rel_tol?, abs_tol?, min_step?, max_step?} (Dormand-Prince 5(4); tolerances default 1e-6, steps 1e-9 s to output_interval); drives?: [{joint: id|name, index?: 0, profile} or {study: id|name, duration?: s (default the simulated duration)}] (a joint value made to follow a profile; the profile's numbers are degrees for angular values and mm for linear ones, rates per second; profile: {type: constant, value} | {type: linear, value? (default the joint's value now; 0 for a motor), rate} | {type: ramp, from, to, start?, duration} (cycloidal) | {type: harmonic, offset?, amplitude, frequency (Hz), phase? (deg)} | {type: table, points: [[s, value], ...]}; start it at the joint's own value; a study's steps are spread over its duration, its easings are followed, two keys at one step, a formula segment and a step easing that changes the value are refused, and configuration and parameter keys are not applied (a warning says so); table and study drives change speed abruptly at their points, so the efforts reported miss the impulses there; driving a motion link's follower warns); study?: id|name (as drives: [{study}]); forces?: [{type: motor, joint, index?, effort: profile (N·m on angles, N on lengths)} | {type: joint_spring, joint, index?, stiffness (N·m/rad or N/mm), damping? (N·m·s/rad or N·s/mm), rest? (deg or mm)} | {type: spring, a: {occurrence, point?}, b: {occurrence, point?}, stiffness (N/mm), damping? (N·s/mm), free_length (mm), preload? (N)} | {type: load, occurrence, point?, force? [N], torque? [N·m]}] (points are world mm at the start, default the centre of mass, or the world origin on the ground: occurrence 0 or a grounded one); require_closure?: bool (reject separated joints even between samples; default true for drives starting at the assembly pose, false for diagnostic replays. Use require_closure: false to inspect the poses with a warning instead of rejecting a separated mechanism); use_joint_dynamics?: bool (default false: apply the damping of joint.dynamics; its friction is not simulated); end_stops?: {stiffness? (N/mm or N·m/rad: compliant end-stops), damping? (N·s/mm or N·m·s/rad), limits?: [{joint, index?, bound?: min|max, stiffness?, damping?}]} (a joint value's saved limits are rigid stops by default; with a stiffness they are one-sided spring-dampers that only push back, both limits of a value alike, and one a value starts past pushes it back at once; a driven or linked value keeps its rigid stops, with a warning); dampers?: [{joint, index?, bound: min|max, stroke (mm or deg, at most the travel between the limits), model?: linear|quadratic|table, c? (N·s/mm, N·s²/mm²; N·m·s/rad, N·m·s²/rad² on an angle), table?: [[stroke, force], ...] (mm or deg, N or N·m), return_spring?: {stiffness, preload?}, max_energy_per_impact_j?, max_energy_per_hour_j?}] (an end-of-stroke damper starts a stroke before the limit it is at: while the compression grows it resists with c·v, c·v² or the table's force (which ramps up from nothing over the first mm/s or deg/s of speed, longer with a long fixed step on a light mass), only then, and the return spring pushes back; the limit's stop takes over where the stroke is used up (bottomed out); a damper on a driven or linked value is left out with a warning; a warning says when an impact absorbs more than the per-impact capacity, or the energy absorbed over the run, extrapolated to an hour, more than the per-hour one); include_reactions?: bool (default false: per sample reactions: [{joint, force: [N], torque: [N·m]}], what the joint puts on its B side, world, about the joint frame's origin; the torque leaves out what drives, motors, joint springs, end-stops and dampers apply about the joint's free axis); summary_only?: bool (default false: no samples, only the summary); output_path?: file path (also writes the whole result, samples included, as JSON; the files an agent may write only) → groups: [{group, occurrences, mass_kg}] (the moving rigid groups, as assembly.mass_properties finds them), joints: [ids] and links: [indices] simulated, samples: [{time, groups: [{group, origin, x, y, z}] (each moving group's frame, world mm), joints: [{joint, values, at_stop?}] (deg and mm; at_stop: which of the joint's values sit at a saved limit), energy: {kinetic, potential (gravity only), input? (J of work put in by drives, motors and loads, when there are any), spring?, dissipated? (J stored in springs and taken out by dampers and stops, with forces, use_joint_dynamics, compliant end_stops or dampers)}, drives?: [{joint, index, effort (N·m or N), velocity (deg/s or mm/s), power_w}] (what each drive takes), reactions? (with include_reactions)}], summary? (with drives, forces, include_reactions or summary_only: {joints: [{joint, max_force_n, rms_force_n, max_torque_nm, rms_torque_nm}], drives: [{joint, index, max_effort, rms_effort, max_power_w, rms_power_w}]}, peaks are absolute values and RMS values are over the output samples), impacts? (each arrival on a limit's stop, a compliant end-stop or a damper, by time: [{time, joint, index, bound: min|max, element: end_stop|compliant_stop|damper, arrival_speed (deg/s or mm/s), peak_force? (N or N·m, dampers and compliant stops), impulse? (N·s or N·m·s, rigid stops), absorbed_energy_j (a rigid stop takes the kinetic energy of what it stops, also counted as dissipated), stroke_used? (deg or mm), bottomed_out? (dampers)}]), joint_settings: {of: run, collision, joints: [{joint, name, type, state: simulated|left_out, reason?, parent and child: {occurrence, path, fixed, merged_with?, merged_count, collision_shapes}, values: [{index, name, value, unit, positive?: {moves: child|parent|child_against_parent, sense, axis, origin} (what a growing value moves in the world), inputs?: [imposed_motion|motor|joint_spring|motion_link], settings: [{setting, saved?, unit, effective?, source, role: applied|warning_only|export_only|not_used|unsupported, note?}], not_saved?}]}]} (what the run made of each saved number of joint.dynamics and joint.limits; export_only: only an OpenUSD physics export writes it), output_path?, steps, max_constraint_error (the maximum absolute equation residual at output samples, in mm for translations, radians for angular links and dimensionless for axis alignment), redundant_equations, warnings. Starts where the assembly is, at rest, every body at its material's density; revolute, slider, cylindrical, planar, ball and rigid joints between rigid groups, and gear, rack-and-pinion and screw links; a joint's saved limits stop and hold its values in the run (a hard stop with no bounce, unless end_stops makes them compliant; a ball joint's limits are left out with a warning); a joint inside one rigid group or between fixed groups is left out. Read-only: the design does not move
```

```json
{
  "disabled_reason": "needs a component that is not grounded",
  "enabled": false,
  "icon": "play",
  "id": "motion.simulate",
  "label": "Simulate Motion",
  "panel": "",
  "params": "duration: s (> 0, at most 3600); step?: s (default 0.001); output_interval?: s (default duration/100, at least the step with rk4); gravity?: [x,y,z] mm/s² (default [0,0,-9806.65]); integrator?: \"rk4\" (default, fixed steps) or {type: \"adaptive\", rel_tol?, abs_tol?, min_step?, max_step?} (Dormand-Prince 5(4); tolerances default 1e-6, steps 1e-9 s to output_interval); drives?: [{joint: id|name, index?: 0, profile} or {study: id|name, duration?: s (default the simulated duration)}] (a joint value made to follow a profile; the profile's numbers are degrees for angular values and mm for linear ones, rates per second; profile: {type: constant, value} | {type: linear, value? (default the joint's value now; 0 for a motor), rate} | {type: ramp, from, to, start?, duration} (cycloidal) | {type: harmonic, offset?, amplitude, frequency (Hz), phase? (deg)} | {type: table, points: [[s, value], ...]}; start it at the joint's own value; a study's steps are spread over its duration, its easings are followed, two keys at one step, a formula segment and a step easing that changes the value are refused, and configuration and parameter keys are not applied (a warning says so); table and study drives change speed abruptly at their points, so the efforts reported miss the impulses there; driving a motion link's follower warns); study?: id|name (as drives: [{study}]); forces?: [{type: motor, joint, index?, effort: profile (N·m on angles, N on lengths)} | {type: joint_spring, joint, index?, stiffness (N·m/rad or N/mm), damping? (N·m·s/rad or N·s/mm), rest? (deg or mm)} | {type: spring, a: {occurrence, point?}, b: {occurrence, point?}, stiffness (N/mm), damping? (N·s/mm), free_length (mm), preload? (N)} | {type: load, occurrence, point?, force? [N], torque? [N·m]}] (points are world mm at the start, default the centre of mass, or the world origin on the ground: occurrence 0 or a grounded one); require_closure?: bool (reject separated joints even between samples; default true for drives starting at the assembly pose, false for diagnostic replays. Use require_closure: false to inspect the poses with a warning instead of rejecting a separated mechanism); use_joint_dynamics?: bool (default false: apply the damping of joint.dynamics; its friction is not simulated); end_stops?: {stiffness? (N/mm or N·m/rad: compliant end-stops), damping? (N·s/mm or N·m·s/rad), limits?: [{joint, index?, bound?: min|max, stiffness?, damping?}]} (a joint value's saved limits are rigid stops by default; with a stiffness they are one-sided spring-dampers that only push back, both limits of a value alike, and one a value starts past pushes it back at once; a driven or linked value keeps its rigid stops, with a warning); dampers?: [{joint, index?, bound: min|max, stroke (mm or deg, at most the travel between the limits), model?: linear|quadratic|table, c? (N·s/mm, N·s²/mm²; N·m·s/rad, N·m·s²/rad² on an angle), table?: [[stroke, force], ...] (mm or deg, N or N·m), return_spring?: {stiffness, preload?}, max_energy_per_impact_j?, max_energy_per_hour_j?}] (an end-of-stroke damper starts a stroke before the limit it is at: while the compression grows it resists with c·v, c·v² or the table's force (which ramps up from nothing over the first mm/s or deg/s of speed, longer with a long fixed step on a light mass), only then, and the return spring pushes back; the limit's stop takes over where the stroke is used up (bottomed out); a damper on a driven or linked value is left out with a warning; a warning says when an impact absorbs more than the per-impact capacity, or the energy absorbed over the run, extrapolated to an hour, more than the per-hour one); include_reactions?: bool (default false: per sample reactions: [{joint, force: [N], torque: [N·m]}], what the joint puts on its B side, world, about the joint frame's origin; the torque leaves out what drives, motors, joint springs, end-stops and dampers apply about the joint's free axis); summary_only?: bool (default false: no samples, only the summary); output_path?: file path (also writes the whole result, samples included, as JSON; the files an agent may write only) → groups: [{group, occurrences, mass_kg}] (the moving rigid groups, as assembly.mass_properties finds them), joints: [ids] and links: [indices] simulated, samples: [{time, groups: [{group, origin, x, y, z}] (each moving group's frame, world mm), joints: [{joint, values, at_stop?}] (deg and mm; at_stop: which of the joint's values sit at a saved limit), energy: {kinetic, potential (gravity only), input? (J of work put in by drives, motors and loads, when there are any), spring?, dissipated? (J stored in springs and taken out by dampers and stops, with forces, use_joint_dynamics, compliant end_stops or dampers)}, drives?: [{joint, index, effort (N·m or N), velocity (deg/s or mm/s), power_w}] (what each drive takes), reactions? (with include_reactions)}], summary? (with drives, forces, include_reactions or summary_only: {joints: [{joint, max_force_n, rms_force_n, max_torque_nm, rms_torque_nm}], drives: [{joint, index, max_effort, rms_effort, max_power_w, rms_power_w}]}, peaks are absolute values and RMS values are over the output samples), impacts? (each arrival on a limit's stop, a compliant end-stop or a damper, by time: [{time, joint, index, bound: min|max, element: end_stop|compliant_stop|damper, arrival_speed (deg/s or mm/s), peak_force? (N or N·m, dampers and compliant stops), impulse? (N·s or N·m·s, rigid stops), absorbed_energy_j (a rigid stop takes the kinetic energy of what it stops, also counted as dissipated), stroke_used? (deg or mm), bottomed_out? (dampers)}]), joint_settings: {of: run, collision, joints: [{joint, name, type, state: simulated|left_out, reason?, parent and child: {occurrence, path, fixed, merged_with?, merged_count, collision_shapes}, values: [{index, name, value, unit, positive?: {moves: child|parent|child_against_parent, sense, axis, origin} (what a growing value moves in the world), inputs?: [imposed_motion|motor|joint_spring|motion_link], settings: [{setting, saved?, unit, effective?, source, role: applied|warning_only|export_only|not_used|unsupported, note?}], not_saved?}]}]} (what the run made of each saved number of joint.dynamics and joint.limits; export_only: only an OpenUSD physics export writes it), output_path?, steps, max_constraint_error (the maximum absolute equation residual at output samples, in mm for translations, radians for angular links and dimensionless for axis alignment), redundant_equations, warnings. Starts where the assembly is, at rest, every body at its material's density; revolute, slider, cylindrical, planar, ball and rigid joints between rigid groups, and gear, rack-and-pinion and screw links; a joint's saved limits stop and hold its values in the run (a hard stop with no bounce, unless end_stops makes them compliant; a ball joint's limits are left out with a warning); a joint inside one rigid group or between fixed groups is left out. Read-only: the design does not move",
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
| 0.79.0 (current) | metadata changed | output: modified |
| 0.77.0 | metadata changed | input: modified |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | metadata changed | input: modified, output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
