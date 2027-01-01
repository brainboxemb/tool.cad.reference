{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "motion.load_case",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/motion.load_case.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/motion.load_case.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/motion.load_case.json)

## Input JSON Schema

The loads one part carries during a simulated motion: every interface wrench (moving joints, forces cut across rigid joints, springs and loads applied to the part), the weight and the inertial loads, the worst instants and the envelope of each, and optionally how the wrench of an interface splits over a group of bolts. Read-only: the design does not move.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The part (occurrence id or name) whose loads are wanted. It must be in a moving rigid group. |  |
| ` simulation ` | [` SimulateParams `](#input-json-schema-type-simulateparams) | Yes | The run, with the inputs \`motion.simulate\` takes (\{duration, step?, output\_interval?, gravity?, integrator?, drives?, study?, forces?, use\_joint\_dynamics?, end\_stops?, dampers?\}). Its \`output\_path\`, \`summary\_only\` and \`include\_reactions\` are not accepted here. |  |
| ` bolts ` | ` array \| null ` | No | Bolt groups: how the wrench of an interface splits over bolts (see \`BoltGroupParam\`). |  |
| ` format ` | [` ExportFormat `](#input-json-schema-type-exportformat) \| ` null ` | No | "json" or "csv" (default: "csv" for a path ending in .csv, otherwise "json"). |  |
| ` include_samples ` | ` boolean \| null ` | No | Return the wrench of every interface at every output instant (default false: the peaks and the envelope only). A file written with \`output\_path\` always holds every instant. |  |
| ` output_path ` | ` string \| null ` | No | Also write the load case to this file (the files an agent may write only): JSON, the whole result with every instant, or CSV, one row per instant and interface (see \`format\`). |  |
| ` rigid_joints ` | ` array \| null ` | No | The rigid joints to cut (ids or names, as \`joint.list\` gives them; a rigid group's joints are named after the group). Each must touch the part: another is refused, and a repeat is cut once. Default: every rigid joint that ties the part to a neighbour in its rigid group. An empty list cuts none. Each cut gives the wrench the far side of the joint puts on the part, found by Newton-Euler equilibrium of the far side alone; a joint on a closed loop of rigid joints is statically indeterminate and is left out with a warning. A part tied to its group by nesting rather than a joint has that interface unreported: \`balance.complete\` is false, with a warning. |  |


### Structure: ` bolts `

- ` Array item ` — [` BoltGroupParam `](#input-json-schema-type-boltgroupparam)

### Structure: ` format `

- ` anyOf 1 ` — [` ExportFormat `](#input-json-schema-type-exportformat)
- ` anyOf 2 ` — ` null `

### Structure: ` rigid_joints `

- ` Array item ` — [` IdOrName `](#input-json-schema-type-idorname)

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


#### Input JSON Schema type BoltGroupParam

` object `

A group of bolts at an interface. The interface wrench is distributed over the bolts as over a rigid group of fasteners clamping two rigid plates: the plates stay rigid and plane, each bolt has the same stiffness and no preload or prying is modelled. Axial: N/n plus bending, the moment about the group's centroid shared as \`M·y/Σy²\` (the 2 × 2 form with the product term when the group is not symmetric). Shear: in-plane force/n plus torsion, \`T·r/Σr²\` along the perpendicular of each bolt's radius.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` interface ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The interface: a joint (id or name) that is one of the interfaces of the result (a rigid cut or a moving joint). The bolts are in the plane through the joint's frame, normal to its z. |  |
| ` name ` | ` string \| null ` | No | A name for the group in the result (default "bolts N"). |  |
| ` occurrences ` | ` array \| null ` | No | Bolt parts seated at the interface (occurrence ids or names): the origin of each part's frame at the start is its position. A bolt farther than \`seat\_tolerance\` from the interface plane is used all the same, with a warning. |  |
| ` positions ` | ` array \| null ` | No | Bolt positions, world mm at the start of the run; each is projected onto the interface plane. |  |
| ` seat_tolerance ` | ` number \| null ` | No | How far from the interface plane a seated bolt's origin may be, mm (default 1). | format: ` "double" ` |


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


#### Input JSON Schema type ExportFormat

` "json" ` \| ` "csv" `

The file format of \`output\_path\`.

- ` oneOf 1 ` — ` "json" `: The result as JSON, every instant included.
- ` oneOf 2 ` — ` "csv" `: One row per output instant and source, columns \`time\_s,source,name,fx,fy,fz,mx,my,mz\` (forces in N, moments in N·m; a bolt row has its shear along x and y and its axial force along z, and no moments).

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


#### Input JSON Schema type SimulateParams

` object `

Simulate the assembly's moving rigid groups as rigid bodies under gravity, through its joints and motion links, from where they are now and at rest. Read-only: the design does not move.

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
    "BoltGroupParam": {
      "additionalProperties": false,
      "description": "A group of bolts at an interface. The interface wrench is distributed over the bolts as over a\nrigid group of fasteners clamping two rigid plates: the plates stay rigid and plane, each bolt\nhas the same stiffness and no preload or prying is modelled. Axial: N/n plus bending, the\nmoment about the group's centroid shared as `M·y/Σy²` (the 2 × 2 form with the product term\nwhen the group is not symmetric). Shear: in-plane force/n plus torsion, `T·r/Σr²` along the\nperpendicular of each bolt's radius.",
      "properties": {
        "interface": {
          "$ref": "#/$defs/IdOrName",
          "description": "The interface: a joint (id or name) that is one of the interfaces of the result (a rigid cut\nor a moving joint). The bolts are in the plane through the joint's frame, normal to its z."
        },
        "name": {
          "description": "A name for the group in the result (default \"bolts N\").",
          "type": [
            "string",
            "null"
          ]
        },
        "occurrences": {
          "description": "Bolt parts seated at the interface (occurrence ids or names): the origin of each part's\nframe at the start is its position. A bolt farther than `seat_tolerance` from the interface\nplane is used all the same, with a warning.",
          "items": {
            "$ref": "#/$defs/IdOrName"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "positions": {
          "description": "Bolt positions, world mm at the start of the run; each is projected onto the interface plane.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "seat_tolerance": {
          "description": "How far from the interface plane a seated bolt's origin may be, mm (default 1).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "interface"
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
    "ExportFormat": {
      "description": "The file format of `output_path`.",
      "oneOf": [
        {
          "const": "json",
          "description": "The result as JSON, every instant included.",
          "type": "string"
        },
        {
          "const": "csv",
          "description": "One row per output instant and source, columns `time_s,source,name,fx,fy,fz,mx,my,mz`\n(forces in N, moments in N·m; a bolt row has its shear along x and y and its axial force\nalong z, and no moments).",
          "type": "string"
        }
      ]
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
    "SimulateParams": {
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
  "description": "The loads one part carries during a simulated motion: every interface wrench (moving joints,\nforces cut across rigid joints, springs and loads applied to the part), the weight and the\ninertial loads, the worst instants and the envelope of each, and optionally how the wrench of\nan interface splits over a group of bolts. Read-only: the design does not move.",
  "properties": {
    "bolts": {
      "description": "Bolt groups: how the wrench of an interface splits over bolts (see `BoltGroupParam`).",
      "items": {
        "$ref": "#/$defs/BoltGroupParam"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "format": {
      "anyOf": [
        {
          "$ref": "#/$defs/ExportFormat"
        },
        {
          "type": "null"
        }
      ],
      "description": "\"json\" or \"csv\" (default: \"csv\" for a path ending in .csv, otherwise \"json\")."
    },
    "include_samples": {
      "description": "Return the wrench of every interface at every output instant (default false: the peaks and\nthe envelope only). A file written with `output_path` always holds every instant.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "occurrence": {
      "$ref": "#/$defs/IdOrName",
      "description": "The part (occurrence id or name) whose loads are wanted. It must be in a moving rigid group."
    },
    "output_path": {
      "description": "Also write the load case to this file (the files an agent may write only): JSON, the whole\nresult with every instant, or CSV, one row per instant and interface (see `format`).",
      "type": [
        "string",
        "null"
      ]
    },
    "rigid_joints": {
      "description": "The rigid joints to cut (ids or names, as `joint.list` gives them; a rigid group's joints\nare named after the group). Each must touch the part: another is refused, and a repeat is\ncut once. Default: every rigid joint that ties the part to a neighbour in its rigid group.\nAn empty list cuts none. Each cut gives the wrench the far side of the joint puts on the\npart, found by Newton-Euler equilibrium of the far side alone; a joint on a closed loop of\nrigid joints is statically indeterminate and is left out with a warning. A part tied to its\ngroup by nesting rather than a joint has that interface unreported: `balance.complete` is\nfalse, with a warning.",
      "items": {
        "$ref": "#/$defs/IdOrName"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "simulation": {
      "$ref": "#/$defs/SimulateParams",
      "description": "The run, with the inputs `motion.simulate` takes ({duration, step?, output_interval?,\ngravity?, integrator?, drives?, study?, forces?, use_joint_dynamics?, end_stops?,\ndampers?}). Its `output_path`, `summary_only` and `include_reactions` are not accepted here."
    }
  },
  "required": [
    "occurrence",
    "simulation"
  ],
  "title": "LoadCaseParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`motion.load\_case\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` balance ` | [` Balance `](#output-json-schema-type-balance) | Yes |  |  |
| ` center_of_mass ` | ` array ` of (` number `) | Yes | Centre of mass, mm, in the part's coordinates. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` gravity ` | ` array ` of (` number `) | Yes | Gravity of the run, mm/s², world. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` group ` | ` integer ` | Yes | Its rigid group, as \`assembly.mass\_properties\` numbers them. | minimum: ` 0 `; format: ` "uint" ` |
| ` inertia_kg_mm2 ` | ` array ` of (` array ` of (` number `)) | Yes | Inertia tensor about the centre of mass in the part's axes, kg·mm². | minItems: ` 3 `; maxItems: ` 3 ` |
| ` inertial ` | [` InertialLoads `](#output-json-schema-type-inertialloads) | Yes |  |  |
| ` instants ` | ` integer ` | Yes | The number of output instants. | minimum: ` 0 `; format: ` "uint" ` |
| ` interfaces ` | ` array ` of ([` Interface `](#output-json-schema-type-interface)) | Yes |  |  |
| ` mass_kg ` | ` number ` | Yes |  | format: ` "double" ` |
| ` max_constraint_error ` | ` number ` | Yes | Largest residual of the joint equations at the output instants (mm, rad or unitless). | format: ` "double" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` occurrence ` | ` integer ` | Yes | The part. | minimum: ` 0 `; format: ` "uint64" ` |
| ` steps ` | ` integer ` | Yes | Integration steps taken. | minimum: ` 0 `; format: ` "uint" ` |
| ` bolt_groups ` | ` array ` of ([` BoltGroupResult `](#output-json-schema-type-boltgroupresult)) | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` output_path ` | ` string \| null ` | No | The file the load case was written to. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` bolt_groups `

- ` Array item ` — [` BoltGroupResult `](#output-json-schema-type-boltgroupresult)

### Structure: ` center_of_mass `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` gravity `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` inertia_kg_mm2 `

- ` Array item ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` interfaces `

- ` Array item ` — [` Interface `](#output-json-schema-type-interface)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Balance

` object `

How well the part's loads balance.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` complete ` | ` boolean ` | Yes | Whether every interface of the part is in the result (no rigid cut left out), so that the weight, the inertial loads and the interface wrenches should sum to zero. |  |
| ` max_force_residual ` | ` number ` | Yes | Largest size of that sum over the run: a force (N) and a moment about the centre of mass (N·m). Near zero when \`complete\`; otherwise what the left-out interfaces carry. | format: ` "double" ` |
| ` max_moment_residual ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BoltGroupResult

` object `

A bolt group's result.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bending_carried ` | ` boolean ` | Yes | False when the bolts cannot carry some bending (a line of bolts, or one bolt) at some instant. |  |
| ` bolts ` | ` array ` of ([` BoltLoad `](#output-json-schema-type-boltload)) | Yes |  |  |
| ` centroid ` | ` array ` of (` number `) | Yes | The group's centroid in the part's coordinates, mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` interface ` | ` string ` | Yes | The interface's name. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` torsion_carried ` | ` boolean ` | Yes | False when the bolts cannot carry some torsion (one bolt) at some instant. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BoltLoad

` object `

One bolt of a group.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` in_plane ` | ` array ` of (` number `) | Yes | The bolt in the interface frame's x and y, mm, from the interface's origin. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` max_axial ` | ` number ` | Yes |  | format: ` "double" ` |
| ` max_shear ` | ` number ` | Yes | Largest shear force magnitude, N, and when. | format: ` "double" ` |
| ` min_axial ` | ` number ` | Yes | Smallest and largest axial force over the run, N, and when. | format: ` "double" ` |
| ` position ` | ` array ` of (` number `) | Yes | The bolt in the part's coordinates, mm (on the interface plane). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` time_of_max_axial ` | ` number ` | Yes |  | format: ` "double" ` |
| ` time_of_max_shear ` | ` number ` | Yes |  | format: ` "double" ` |
| ` time_of_min_axial ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` samples ` | ` array ` of ([` BoltSample `](#output-json-schema-type-boltsample)) | No | Every output instant (with \`include\_samples\`, and in files). |  |


#### Output JSON Schema type BoltSample

` object `

What one bolt carries at one instant.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axial ` | ` number ` | Yes | N along the interface's z: the force the bolt puts on the part, positive along z. | format: ` "double" ` |
| ` shear ` | ` array ` of (` number `) | Yes | N along the interface's x and y. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` time ` | ` number ` | Yes | s. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ComponentRange

` object `

The smallest and the largest value of one component over the run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` number ` | Yes |  | format: ` "double" ` |
| ` min ` | ` number ` | Yes |  | format: ` "double" ` |
| ` time_of_max ` | ` number ` | Yes |  | format: ` "double" ` |
| ` time_of_min ` | ` number ` | Yes | s. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Envelope

` object `

The min/max envelope of the six components of an interface wrench (N and N·m).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fx ` | [` ComponentRange `](#output-json-schema-type-componentrange) | Yes |  |  |
| ` fy ` | [` ComponentRange `](#output-json-schema-type-componentrange) | Yes |  |  |
| ` fz ` | [` ComponentRange `](#output-json-schema-type-componentrange) | Yes |  |  |
| ` mx ` | [` ComponentRange `](#output-json-schema-type-componentrange) | Yes |  |  |
| ` my ` | [` ComponentRange `](#output-json-schema-type-componentrange) | Yes |  |  |
| ` mz ` | [` ComponentRange `](#output-json-schema-type-componentrange) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FaceRef

` object `

A face that carries an interface, as a joint origin names it (a persistent face name).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | ` string ` | Yes | The face's persistent name. |  |
| ` occurrence ` | ` integer ` | Yes | The occurrence the face belongs to. | minimum: ` 0 `; format: ` "uint64" ` |
| ` role ` | ` string ` | Yes | What the joint origin uses it for: "face" (the face itself), "end" (the face across the rim of a hole), "edge\_face" (the face an edge origin lies on). |  |
| ` side ` | ` string ` | Yes | "near" (the joint origin on the part's side of the interface) or "far" (the neighbour's). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InertialLoads

` object `

The weight and the inertial loads over the run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max_acceleration ` | ` number ` | Yes | Largest acceleration of the centre of mass, mm/s², and when. | format: ` "double" ` |
| ` max_angular_acceleration ` | ` number ` | Yes | Largest angular acceleration, rad/s², and when. | format: ` "double" ` |
| ` max_angular_velocity ` | ` number ` | Yes | Largest angular velocity, rad/s, and when. | format: ` "double" ` |
| ` max_inertial_force ` | ` number ` | Yes | Largest inertial force, N, and when. | format: ` "double" ` |
| ` time_of_max_acceleration ` | ` number ` | Yes |  | format: ` "double" ` |
| ` time_of_max_angular_acceleration ` | ` number ` | Yes |  | format: ` "double" ` |
| ` time_of_max_angular_velocity ` | ` number ` | Yes |  | format: ` "double" ` |
| ` time_of_max_inertial_force ` | ` number ` | Yes |  | format: ` "double" ` |
| ` weight_n ` | ` number ` | Yes | The weight's size, N. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` samples ` | ` array ` of ([` InertialSample `](#output-json-schema-type-inertialsample)) | No | Every output instant (with \`include\_samples\`, and in files). |  |


#### Output JSON Schema type InertialSample

` object `

The weight and the inertial loads of the part at one instant (d'Alembert: the loads that make the interface wrenches balance).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` acceleration ` | ` array ` of (` number `) | Yes | Acceleration of the part's centre of mass, mm/s², in the part's axes (the frame's linear acceleration). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` angular_acceleration ` | ` array ` of (` number `) | Yes | rad/s² (the frame's angular acceleration). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` angular_velocity ` | ` array ` of (` number `) | Yes | rad/s. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` gravity ` | ` array ` of (` number `) | Yes | Gravity, mm/s², in the part's axes. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` inertial_force ` | ` array ` of (` number `) | Yes | −m·a, N. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` inertial_moment ` | ` array ` of (` number `) | Yes | −(I·α + ω×(I·ω)), N·m about the centre of mass. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` time ` | ` number ` | Yes | s. | format: ` "double" ` |
| ` weight ` | ` array ` of (` number `) | Yes | m·g, N. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Interface

` object `

One interface of the part and what it carries.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` envelope ` | [` Envelope `](#output-json-schema-type-envelope) | Yes |  |  |
| ` frame ` | [` InterfaceFrame `](#output-json-schema-type-interfaceframe) | Yes | The interface's frame; the wrench is referred to its origin. For an applied load the origin is the load's point at the start and the axes are the part's. |  |
| ` kind ` | [` InterfaceKind `](#output-json-schema-type-interfacekind) | Yes |  |  |
| ` name ` | ` string ` | Yes | A name for the interface: the joint's, or "spring 0" / "load 1" (the index in \`forces\`). |  |
| ` peaks ` | [` InterfacePeaks `](#output-json-schema-type-interfacepeaks) | Yes |  |  |
| ` faces ` | ` array ` of ([` FaceRef `](#output-json-schema-type-faceref)) | No | The faces that carry the interface, where the joint origins name them. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` joint ` | ` integer \| null ` | No | The joint's id (not for an applied load). | minimum: ` 0 `; format: ` "uint64" ` |
| ` joint_kind ` | ` string \| null ` | No | The joint's kind ("rigid", "revolute", ...). |  |
| ` other_occurrence ` | ` integer \| null ` | No | The occurrence on the other side of the joint. | minimum: ` 0 `; format: ` "uint64" ` |
| ` samples ` | ` array ` of ([` WrenchSample `](#output-json-schema-type-wrenchsample)) | No | The wrench at every output instant (with \`include\_samples\`, and in files). |  |


#### Output JSON Schema type InterfaceFrame

` object `

An interface's frame in the part's coordinates: where the wrench is referred to and its axes (z is the joint's axis, the normal of the interface).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` origin ` | ` array ` of (` number `) | Yes | mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` x ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` y ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` z ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InterfaceKind

` "moving_joint" ` \| ` "rigid_cut" ` \| ` "applied_load" `

What an interface is.

- ` oneOf 1 ` — ` "moving_joint" `: A joint between the part's rigid group and another body (or the ground) that is solved: the constraint wrench plus what motors, joint springs and drives apply across it.
- ` oneOf 2 ` — ` "rigid_cut" `: A rigid joint inside the part's rigid group, cut: the wrench of the far side on the part.
- ` oneOf 3 ` — ` "applied_load" `: A spring or a load applied to the part by the run's \`forces\`.

#### Output JSON Schema type InterfacePeaks

` object `

The worst instants of an interface.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` combined ` | [` Peak `](#output-json-schema-type-peak) | Yes | Largest of force and moment taken together (each over its own peak). |  |
| ` max_force ` | [` Peak `](#output-json-schema-type-peak) | Yes | Largest force magnitude. |  |
| ` max_moment ` | [` Peak `](#output-json-schema-type-peak) | Yes | Largest moment magnitude. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Peak

` object `

One instant that is worst by some measure.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` force ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` moment ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` score ` | ` number ` | Yes | The measure at this instant: the force's size (N), the moment's size (N·m), or for the combined peak \`\|F\|/max\|F\| + \|M\|/max\|M\|\` over the run (0 to 2). | format: ` "double" ` |
| ` time ` | ` number ` | Yes | s. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type WrenchSample

` object `

A force (N) and a moment (N·m) at one instant.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` force ` | ` array ` of (` number `) | Yes | N, in the part's axes. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` moment ` | ` array ` of (` number `) | Yes | N·m about the interface's point, in the part's axes. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` time ` | ` number ` | Yes | s. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Balance": {
      "description": "How well the part's loads balance.",
      "properties": {
        "complete": {
          "description": "Whether every interface of the part is in the result (no rigid cut left out), so that the\nweight, the inertial loads and the interface wrenches should sum to zero.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_force_residual": {
          "description": "Largest size of that sum over the run: a force (N) and a moment about the centre of mass\n(N·m). Near zero when `complete`; otherwise what the left-out interfaces carry.",
          "format": "double",
          "type": "number"
        },
        "max_moment_residual": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "complete",
        "max_force_residual",
        "max_moment_residual"
      ],
      "type": "object"
    },
    "BoltGroupResult": {
      "description": "A bolt group's result.",
      "properties": {
        "bending_carried": {
          "description": "False when the bolts cannot carry some bending (a line of bolts, or one bolt) at some instant.",
          "type": "boolean"
        },
        "bolts": {
          "items": {
            "$ref": "#/$defs/BoltLoad"
          },
          "type": "array"
        },
        "centroid": {
          "description": "The group's centroid in the part's coordinates, mm.",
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
        "interface": {
          "description": "The interface's name.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "torsion_carried": {
          "description": "False when the bolts cannot carry some torsion (one bolt) at some instant.",
          "type": "boolean"
        }
      },
      "required": [
        "name",
        "interface",
        "centroid",
        "bending_carried",
        "torsion_carried",
        "bolts"
      ],
      "type": "object"
    },
    "BoltLoad": {
      "description": "One bolt of a group.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "in_plane": {
          "description": "The bolt in the interface frame's x and y, mm, from the interface's origin.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "max_axial": {
          "format": "double",
          "type": "number"
        },
        "max_shear": {
          "description": "Largest shear force magnitude, N, and when.",
          "format": "double",
          "type": "number"
        },
        "min_axial": {
          "description": "Smallest and largest axial force over the run, N, and when.",
          "format": "double",
          "type": "number"
        },
        "position": {
          "description": "The bolt in the part's coordinates, mm (on the interface plane).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "samples": {
          "description": "Every output instant (with `include_samples`, and in files).",
          "items": {
            "$ref": "#/$defs/BoltSample"
          },
          "type": "array"
        },
        "time_of_max_axial": {
          "format": "double",
          "type": "number"
        },
        "time_of_max_shear": {
          "format": "double",
          "type": "number"
        },
        "time_of_min_axial": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "index",
        "position",
        "in_plane",
        "min_axial",
        "time_of_min_axial",
        "max_axial",
        "time_of_max_axial",
        "max_shear",
        "time_of_max_shear"
      ],
      "type": "object"
    },
    "BoltSample": {
      "description": "What one bolt carries at one instant.",
      "properties": {
        "axial": {
          "description": "N along the interface's z: the force the bolt puts on the part, positive along z.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "shear": {
          "description": "N along the interface's x and y.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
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
        "axial",
        "shear"
      ],
      "type": "object"
    },
    "ComponentRange": {
      "description": "The smallest and the largest value of one component over the run.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "format": "double",
          "type": "number"
        },
        "min": {
          "format": "double",
          "type": "number"
        },
        "time_of_max": {
          "format": "double",
          "type": "number"
        },
        "time_of_min": {
          "description": "s.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "min",
        "max",
        "time_of_min",
        "time_of_max"
      ],
      "type": "object"
    },
    "Envelope": {
      "description": "The min/max envelope of the six components of an interface wrench (N and N·m).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fx": {
          "$ref": "#/$defs/ComponentRange"
        },
        "fy": {
          "$ref": "#/$defs/ComponentRange"
        },
        "fz": {
          "$ref": "#/$defs/ComponentRange"
        },
        "mx": {
          "$ref": "#/$defs/ComponentRange"
        },
        "my": {
          "$ref": "#/$defs/ComponentRange"
        },
        "mz": {
          "$ref": "#/$defs/ComponentRange"
        }
      },
      "required": [
        "fx",
        "fy",
        "fz",
        "mx",
        "my",
        "mz"
      ],
      "type": "object"
    },
    "FaceRef": {
      "description": "A face that carries an interface, as a joint origin names it (a persistent face name).",
      "properties": {
        "face": {
          "description": "The face's persistent name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrence the face belongs to.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "role": {
          "description": "What the joint origin uses it for: \"face\" (the face itself), \"end\" (the face across the\nrim of a hole), \"edge_face\" (the face an edge origin lies on).",
          "type": "string"
        },
        "side": {
          "description": "\"near\" (the joint origin on the part's side of the interface) or \"far\" (the neighbour's).",
          "type": "string"
        }
      },
      "required": [
        "side",
        "occurrence",
        "face",
        "role"
      ],
      "type": "object"
    },
    "InertialLoads": {
      "description": "The weight and the inertial loads over the run.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_acceleration": {
          "description": "Largest acceleration of the centre of mass, mm/s², and when.",
          "format": "double",
          "type": "number"
        },
        "max_angular_acceleration": {
          "description": "Largest angular acceleration, rad/s², and when.",
          "format": "double",
          "type": "number"
        },
        "max_angular_velocity": {
          "description": "Largest angular velocity, rad/s, and when.",
          "format": "double",
          "type": "number"
        },
        "max_inertial_force": {
          "description": "Largest inertial force, N, and when.",
          "format": "double",
          "type": "number"
        },
        "samples": {
          "description": "Every output instant (with `include_samples`, and in files).",
          "items": {
            "$ref": "#/$defs/InertialSample"
          },
          "type": "array"
        },
        "time_of_max_acceleration": {
          "format": "double",
          "type": "number"
        },
        "time_of_max_angular_acceleration": {
          "format": "double",
          "type": "number"
        },
        "time_of_max_angular_velocity": {
          "format": "double",
          "type": "number"
        },
        "time_of_max_inertial_force": {
          "format": "double",
          "type": "number"
        },
        "weight_n": {
          "description": "The weight's size, N.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "weight_n",
        "max_acceleration",
        "time_of_max_acceleration",
        "max_angular_velocity",
        "time_of_max_angular_velocity",
        "max_angular_acceleration",
        "time_of_max_angular_acceleration",
        "max_inertial_force",
        "time_of_max_inertial_force"
      ],
      "type": "object"
    },
    "InertialSample": {
      "description": "The weight and the inertial loads of the part at one instant (d'Alembert: the loads that make\nthe interface wrenches balance).",
      "properties": {
        "acceleration": {
          "description": "Acceleration of the part's centre of mass, mm/s², in the part's axes (the frame's linear\nacceleration).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "angular_acceleration": {
          "description": "rad/s² (the frame's angular acceleration).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "angular_velocity": {
          "description": "rad/s.",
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
        "gravity": {
          "description": "Gravity, mm/s², in the part's axes.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "inertial_force": {
          "description": "−m·a, N.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "inertial_moment": {
          "description": "−(I·α + ω×(I·ω)), N·m about the centre of mass.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "time": {
          "description": "s.",
          "format": "double",
          "type": "number"
        },
        "weight": {
          "description": "m·g, N.",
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
        "time",
        "gravity",
        "acceleration",
        "angular_velocity",
        "angular_acceleration",
        "weight",
        "inertial_force",
        "inertial_moment"
      ],
      "type": "object"
    },
    "Interface": {
      "description": "One interface of the part and what it carries.",
      "properties": {
        "envelope": {
          "$ref": "#/$defs/Envelope"
        },
        "faces": {
          "description": "The faces that carry the interface, where the joint origins name them.",
          "items": {
            "$ref": "#/$defs/FaceRef"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "frame": {
          "$ref": "#/$defs/InterfaceFrame",
          "description": "The interface's frame; the wrench is referred to its origin. For an applied load the\norigin is the load's point at the start and the axes are the part's."
        },
        "joint": {
          "description": "The joint's id (not for an applied load).",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "joint_kind": {
          "description": "The joint's kind (\"rigid\", \"revolute\", ...).",
          "type": [
            "string",
            "null"
          ]
        },
        "kind": {
          "$ref": "#/$defs/InterfaceKind"
        },
        "name": {
          "description": "A name for the interface: the joint's, or \"spring 0\" / \"load 1\" (the index in `forces`).",
          "type": "string"
        },
        "other_occurrence": {
          "description": "The occurrence on the other side of the joint.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "peaks": {
          "$ref": "#/$defs/InterfacePeaks"
        },
        "samples": {
          "description": "The wrench at every output instant (with `include_samples`, and in files).",
          "items": {
            "$ref": "#/$defs/WrenchSample"
          },
          "type": "array"
        }
      },
      "required": [
        "name",
        "kind",
        "frame",
        "peaks",
        "envelope"
      ],
      "type": "object"
    },
    "InterfaceFrame": {
      "description": "An interface's frame in the part's coordinates: where the wrench is referred to and its axes\n(z is the joint's axis, the normal of the interface).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "origin": {
          "description": "mm.",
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
    "InterfaceKind": {
      "description": "What an interface is.",
      "oneOf": [
        {
          "const": "moving_joint",
          "description": "A joint between the part's rigid group and another body (or the ground) that is solved:\nthe constraint wrench plus what motors, joint springs and drives apply across it.",
          "type": "string"
        },
        {
          "const": "rigid_cut",
          "description": "A rigid joint inside the part's rigid group, cut: the wrench of the far side on the part.",
          "type": "string"
        },
        {
          "const": "applied_load",
          "description": "A spring or a load applied to the part by the run's `forces`.",
          "type": "string"
        }
      ]
    },
    "InterfacePeaks": {
      "description": "The worst instants of an interface.",
      "properties": {
        "combined": {
          "$ref": "#/$defs/Peak",
          "description": "Largest of force and moment taken together (each over its own peak)."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_force": {
          "$ref": "#/$defs/Peak",
          "description": "Largest force magnitude."
        },
        "max_moment": {
          "$ref": "#/$defs/Peak",
          "description": "Largest moment magnitude."
        }
      },
      "required": [
        "max_force",
        "max_moment",
        "combined"
      ],
      "type": "object"
    },
    "Peak": {
      "description": "One instant that is worst by some measure.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "force": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "moment": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "score": {
          "description": "The measure at this instant: the force's size (N), the moment's size (N·m), or for the\ncombined peak `|F|/max|F| + |M|/max|M|` over the run (0 to 2).",
          "format": "double",
          "type": "number"
        },
        "time": {
          "description": "s.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "time",
        "score",
        "force",
        "moment"
      ],
      "type": "object"
    },
    "WrenchSample": {
      "description": "A force (N) and a moment (N·m) at one instant.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "force": {
          "description": "N, in the part's axes.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "moment": {
          "description": "N·m about the interface's point, in the part's axes.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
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
        "force",
        "moment"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `motion.load_case` returns.",
  "properties": {
    "balance": {
      "$ref": "#/$defs/Balance"
    },
    "bolt_groups": {
      "items": {
        "$ref": "#/$defs/BoltGroupResult"
      },
      "type": "array"
    },
    "center_of_mass": {
      "description": "Centre of mass, mm, in the part's coordinates.",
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
    "gravity": {
      "description": "Gravity of the run, mm/s², world.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "group": {
      "description": "Its rigid group, as `assembly.mass_properties` numbers them.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "inertia_kg_mm2": {
      "description": "Inertia tensor about the centre of mass in the part's axes, kg·mm².",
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
      "type": "array"
    },
    "inertial": {
      "$ref": "#/$defs/InertialLoads"
    },
    "instants": {
      "description": "The number of output instants.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "interfaces": {
      "items": {
        "$ref": "#/$defs/Interface"
      },
      "type": "array"
    },
    "mass_kg": {
      "format": "double",
      "type": "number"
    },
    "max_constraint_error": {
      "description": "Largest residual of the joint equations at the output instants (mm, rad or unitless).",
      "format": "double",
      "type": "number"
    },
    "name": {
      "type": "string"
    },
    "occurrence": {
      "description": "The part.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "output_path": {
      "description": "The file the load case was written to.",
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
    "occurrence",
    "name",
    "group",
    "mass_kg",
    "center_of_mass",
    "inertia_kg_mm2",
    "gravity",
    "instants",
    "interfaces",
    "inertial",
    "balance",
    "steps",
    "max_constraint_error"
  ],
  "title": "LoadCaseResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrence: id|name (the part; it must be in a moving rigid group); simulation: {duration, step?, output_interval?, gravity?, integrator?, drives?, study?, forces?, use_joint_dynamics?, require_closure?, end_stops?, dampers?} (the run, the inputs of motion.simulate; its output_path, summary_only and include_reactions are not accepted here; what the stops of joint limits, end-stops and dampers hold is not reported: a run where one acts gives balance.complete false with a warning; separated joints follow motion.simulate's closure check, diagnostic results are incomplete and cannot be exported as CSV); rigid_joints?: [id|name] (rigid joints of the part's rigid group to cut, each touching the part (others are refused, a repeat is cut once), default every one tying the part to a neighbour, [] none; a joint on a closed loop of rigid joints is statically indeterminate and is left out with a warning; a part tied to its group by nesting, not a joint, gives balance.complete false with a warning); bolts?: [{name?, interface: id|name (a joint of the result), positions?: [[x,y,z]] (world mm at the start, projected on the interface plane), occurrences?: [id|name] (bolt parts seated at the interface: their frame origins), seat_tolerance?: mm (default 1)}] (the wrench of the interface shared over the bolts as a rigid bolt group: axial N/n plus M·y/Σy² bending, shear F/n plus T·r/Σr² torsion, about the group's centroid; equal bolts, rigid plates, no preload or prying); include_samples?: bool (default false: peaks and envelopes only); output_path?: file path (also writes the load case, every instant included, as JSON or CSV; the files an agent may write only); format?: "json"|"csv" (default csv for a path ending in .csv, else json) → occurrence, name, group, mass_kg, center_of_mass (mm, part coordinates), inertia_kg_mm2 (about the centre of mass, part axes), gravity, instants, interfaces: [{name, kind: moving_joint|rigid_cut|applied_load, joint?, joint_kind?, other_occurrence?, frame: {origin, x, y, z} (part coordinates; the wrench is about its origin), faces?: [{side: near|far, occurrence, face, role}], peaks: {max_force, max_moment, combined}: {time, score, force, moment}, envelope: {fx, fy, fz, mx, my, mz}: {min, max, time_of_min, time_of_max}, samples?: [{time, force [N], moment [N·m]}] (what the neighbour puts on the part, part axes)}], inertial: {weight_n, max_acceleration, max_angular_velocity, max_angular_acceleration, max_inertial_force, their times, samples?: [{time, gravity, acceleration, angular_velocity, angular_acceleration, weight, inertial_force, inertial_moment}]}, bolt_groups?: [{name, interface, centroid, bending_carried, torsion_carried, bolts: [{index, position, in_plane, min_axial, max_axial, max_shear, their times, samples?: [{time, axial [N], shear [N, N]}]}]}], balance: {complete, max_force_residual, max_moment_residual} (weight + inertial loads + interface wrenches, ~0 when complete), instants, steps, max_constraint_error, warnings, output_path?. Read-only: the design does not move
```

```json
{
  "disabled_reason": "needs a component that is not grounded",
  "enabled": false,
  "icon": "play",
  "id": "motion.load_case",
  "label": "Part Load Case",
  "panel": "",
  "params": "occurrence: id|name (the part; it must be in a moving rigid group); simulation: {duration, step?, output_interval?, gravity?, integrator?, drives?, study?, forces?, use_joint_dynamics?, require_closure?, end_stops?, dampers?} (the run, the inputs of motion.simulate; its output_path, summary_only and include_reactions are not accepted here; what the stops of joint limits, end-stops and dampers hold is not reported: a run where one acts gives balance.complete false with a warning; separated joints follow motion.simulate's closure check, diagnostic results are incomplete and cannot be exported as CSV); rigid_joints?: [id|name] (rigid joints of the part's rigid group to cut, each touching the part (others are refused, a repeat is cut once), default every one tying the part to a neighbour, [] none; a joint on a closed loop of rigid joints is statically indeterminate and is left out with a warning; a part tied to its group by nesting, not a joint, gives balance.complete false with a warning); bolts?: [{name?, interface: id|name (a joint of the result), positions?: [[x,y,z]] (world mm at the start, projected on the interface plane), occurrences?: [id|name] (bolt parts seated at the interface: their frame origins), seat_tolerance?: mm (default 1)}] (the wrench of the interface shared over the bolts as a rigid bolt group: axial N/n plus M·y/Σy² bending, shear F/n plus T·r/Σr² torsion, about the group's centroid; equal bolts, rigid plates, no preload or prying); include_samples?: bool (default false: peaks and envelopes only); output_path?: file path (also writes the load case, every instant included, as JSON or CSV; the files an agent may write only); format?: \"json\"|\"csv\" (default csv for a path ending in .csv, else json) → occurrence, name, group, mass_kg, center_of_mass (mm, part coordinates), inertia_kg_mm2 (about the centre of mass, part axes), gravity, instants, interfaces: [{name, kind: moving_joint|rigid_cut|applied_load, joint?, joint_kind?, other_occurrence?, frame: {origin, x, y, z} (part coordinates; the wrench is about its origin), faces?: [{side: near|far, occurrence, face, role}], peaks: {max_force, max_moment, combined}: {time, score, force, moment}, envelope: {fx, fy, fz, mx, my, mz}: {min, max, time_of_min, time_of_max}, samples?: [{time, force [N], moment [N·m]}] (what the neighbour puts on the part, part axes)}], inertial: {weight_n, max_acceleration, max_angular_velocity, max_angular_acceleration, max_inertial_force, their times, samples?: [{time, gravity, acceleration, angular_velocity, angular_acceleration, weight, inertial_force, inertial_moment}]}, bolt_groups?: [{name, interface, centroid, bending_carried, torsion_carried, bolts: [{index, position, in_plane, min_axial, max_axial, max_shear, their times, samples?: [{time, axial [N], shear [N, N]}]}]}], balance: {complete, max_force_residual, max_moment_residual} (weight + inertial loads + interface wrenches, ~0 when complete), instants, steps, max_constraint_error, warnings, output_path?. Read-only: the design does not move",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | metadata changed | input: modified |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
