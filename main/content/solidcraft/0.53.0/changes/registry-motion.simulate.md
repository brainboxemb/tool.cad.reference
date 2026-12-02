{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "motion.simulate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-motion.simulate.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/motion.simulate.md)

[Current command](../commands/motion.simulate.md)

## Registry fields

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.52.0**

```json
"duration: s (> 0, at most 3600); step?: s (default 0.001); output_interval?: s (default duration/100, at least the step); gravity?: [x,y,z] mm/s² (default [0,0,-9806.65]) → groups: [{group, occurrences, mass_kg}] (the moving rigid groups, as assembly.mass_properties finds them), joints: [ids] and links: [indices] simulated, samples: [{time, groups: [{group, origin, x, y, z}] (each moving group's frame, world mm), joints: [{joint, values}] (deg and mm), energy: {kinetic, potential} (J)}], steps, max_constraint_error (the maximum absolute equation residual at output samples, in mm for translations, radians for angular links and dimensionless for axis alignment), redundant_equations, warnings. Starts where the assembly is, at rest, every body at its material's density; revolute, slider, cylindrical, planar, ball and rigid joints between rigid groups, and gear, rack-and-pinion and screw links; a joint inside one rigid group or between fixed groups is left out. Read-only: the design does not move"
```

**0.53.0**

```json
"duration: s (> 0, at most 3600); step?: s (default 0.001); output_interval?: s (default duration/100, at least the step with rk4); gravity?: [x,y,z] mm/s² (default [0,0,-9806.65]); integrator?: \"rk4\" (default, fixed steps) or {type: \"adaptive\", rel_tol?, abs_tol?, min_step?, max_step?} (Dormand-Prince 5(4); tolerances default 1e-6, steps 1e-9 s to output_interval); drives?: [{joint: id|name, index?: 0, profile} or {study: id|name, duration?: s (default the simulated duration)}] (a joint value made to follow a profile; the profile's numbers are degrees for angular values and mm for linear ones, rates per second; profile: {type: constant, value} | {type: linear, value? (default the joint's value now; 0 for a motor), rate} | {type: ramp, from, to, start?, duration} (cycloidal) | {type: harmonic, offset?, amplitude, frequency (Hz), phase? (deg)} | {type: table, points: [[s, value], ...]}; start it at the joint's own value; a study's steps are spread over its duration, two keys at one step are refused; table and study drives change speed abruptly at their points, so the efforts reported miss the impulses there; driving a motion link's follower warns); study?: id|name (as drives: [{study}]); forces?: [{type: motor, joint, index?, effort: profile (N·m on angles, N on lengths)} | {type: joint_spring, joint, index?, stiffness (N·m/rad or N/mm), damping? (N·m·s/rad or N·s/mm), rest? (deg or mm)} | {type: spring, a: {occurrence, point?}, b: {occurrence, point?}, stiffness (N/mm), damping? (N·s/mm), free_length (mm), preload? (N)} | {type: load, occurrence, point?, force? [N], torque? [N·m]}] (points are world mm at the start, default the centre of mass, or the world origin on the ground: occurrence 0 or a grounded one); use_joint_dynamics?: bool (default false: apply the damping of joint.dynamics; its friction is not simulated); include_reactions?: bool (default false: per sample reactions: [{joint, force: [N], torque: [N·m]}], what the joint puts on its B side, world, about the joint frame's origin; the torque leaves out what drives, motors and joint springs apply about the joint's free axis); summary_only?: bool (default false: no samples, only the summary); output_path?: file path (also writes the whole result, samples included, as JSON; the files an agent may write only) → groups: [{group, occurrences, mass_kg}] (the moving rigid groups, as assembly.mass_properties finds them), joints: [ids] and links: [indices] simulated, samples: [{time, groups: [{group, origin, x, y, z}] (each moving group's frame, world mm), joints: [{joint, values, at_stop?}] (deg and mm; at_stop: which of the joint's values sit at a saved limit), energy: {kinetic, potential (gravity only), input? (J of work put in by drives, motors and loads, when there are any), spring?, dissipated? (J stored in springs and taken out by dampers, with forces or use_joint_dynamics)}, drives?: [{joint, index, effort (N·m or N), velocity (deg/s or mm/s), power_w}] (what each drive takes), reactions? (with include_reactions)}], summary? (with drives, forces, include_reactions or summary_only: {joints: [{joint, max_force_n, rms_force_n, max_torque_nm, rms_torque_nm}], drives: [{joint, index, max_effort, rms_effort, max_power_w, rms_power_w}]}, peaks are absolute values and RMS values are over the output samples), output_path?, steps, max_constraint_error (the maximum absolute equation residual at output samples, in mm for translations, radians for angular links and dimensionless for axis alignment), redundant_equations, warnings. Starts where the assembly is, at rest, every body at its material's density; revolute, slider, cylindrical, planar, ball and rigid joints between rigid groups, and gear, rack-and-pinion and screw links; a joint's saved limits stop and hold its values in the run (a hard stop with no bounce; a ball joint's limits are left out with a warning); a joint inside one rigid group or between fixed groups is left out. Read-only: the design does not move"
```

Native metadata comparison only; runtime compatibility is not verified.
