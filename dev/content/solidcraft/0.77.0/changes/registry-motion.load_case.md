{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "motion.load_case — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/registry-motion.load_case.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/motion.load_case.md)

## Registry fields

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.76.0**

```json
"occurrence: id|name (the part; it must be in a moving rigid group); simulation: {duration, step?, output_interval?, gravity?, integrator?, drives?, study?, forces?, use_joint_dynamics?, end_stops?, dampers?} (the run, the inputs of motion.simulate; its output_path, summary_only and include_reactions are not accepted here; what the stops of joint limits, end-stops and dampers hold is not reported: a run where one acts gives balance.complete false with a warning); rigid_joints?: [id|name] (rigid joints of the part's rigid group to cut, each touching the part (others are refused, a repeat is cut once), default every one tying the part to a neighbour, [] none; a joint on a closed loop of rigid joints is statically indeterminate and is left out with a warning; a part tied to its group by nesting, not a joint, gives balance.complete false with a warning); bolts?: [{name?, interface: id|name (a joint of the result), positions?: [[x,y,z]] (world mm at the start, projected on the interface plane), occurrences?: [id|name] (bolt parts seated at the interface: their frame origins), seat_tolerance?: mm (default 1)}] (the wrench of the interface shared over the bolts as a rigid bolt group: axial N/n plus M·y/Σy² bending, shear F/n plus T·r/Σr² torsion, about the group's centroid; equal bolts, rigid plates, no preload or prying); include_samples?: bool (default false: peaks and envelopes only); output_path?: file path (also writes the load case, every instant included, as JSON or CSV; the files an agent may write only); format?: \"json\"|\"csv\" (default csv for a path ending in .csv, else json) → occurrence, name, group, mass_kg, center_of_mass (mm, part coordinates), inertia_kg_mm2 (about the centre of mass, part axes), gravity, instants, interfaces: [{name, kind: moving_joint|rigid_cut|applied_load, joint?, joint_kind?, other_occurrence?, frame: {origin, x, y, z} (part coordinates; the wrench is about its origin), faces?: [{side: near|far, occurrence, face, role}], peaks: {max_force, max_moment, combined}: {time, score, force, moment}, envelope: {fx, fy, fz, mx, my, mz}: {min, max, time_of_min, time_of_max}, samples?: [{time, force [N], moment [N·m]}] (what the neighbour puts on the part, part axes)}], inertial: {weight_n, max_acceleration, max_angular_velocity, max_angular_acceleration, max_inertial_force, their times, samples?: [{time, gravity, acceleration, angular_velocity, angular_acceleration, weight, inertial_force, inertial_moment}]}, bolt_groups?: [{name, interface, centroid, bending_carried, torsion_carried, bolts: [{index, position, in_plane, min_axial, max_axial, max_shear, their times, samples?: [{time, axial [N], shear [N, N]}]}]}], balance: {complete, max_force_residual, max_moment_residual} (weight + inertial loads + interface wrenches, ~0 when complete), instants, steps, max_constraint_error, warnings, output_path?. Read-only: the design does not move"
```

**0.77.0**

```json
"occurrence: id|name (the part; it must be in a moving rigid group); simulation: {duration, step?, output_interval?, gravity?, integrator?, drives?, study?, forces?, use_joint_dynamics?, require_closure?, end_stops?, dampers?} (the run, the inputs of motion.simulate; its output_path, summary_only and include_reactions are not accepted here; what the stops of joint limits, end-stops and dampers hold is not reported: a run where one acts gives balance.complete false with a warning; separated joints follow motion.simulate's closure check, diagnostic results are incomplete and cannot be exported as CSV); rigid_joints?: [id|name] (rigid joints of the part's rigid group to cut, each touching the part (others are refused, a repeat is cut once), default every one tying the part to a neighbour, [] none; a joint on a closed loop of rigid joints is statically indeterminate and is left out with a warning; a part tied to its group by nesting, not a joint, gives balance.complete false with a warning); bolts?: [{name?, interface: id|name (a joint of the result), positions?: [[x,y,z]] (world mm at the start, projected on the interface plane), occurrences?: [id|name] (bolt parts seated at the interface: their frame origins), seat_tolerance?: mm (default 1)}] (the wrench of the interface shared over the bolts as a rigid bolt group: axial N/n plus M·y/Σy² bending, shear F/n plus T·r/Σr² torsion, about the group's centroid; equal bolts, rigid plates, no preload or prying); include_samples?: bool (default false: peaks and envelopes only); output_path?: file path (also writes the load case, every instant included, as JSON or CSV; the files an agent may write only); format?: \"json\"|\"csv\" (default csv for a path ending in .csv, else json) → occurrence, name, group, mass_kg, center_of_mass (mm, part coordinates), inertia_kg_mm2 (about the centre of mass, part axes), gravity, instants, interfaces: [{name, kind: moving_joint|rigid_cut|applied_load, joint?, joint_kind?, other_occurrence?, frame: {origin, x, y, z} (part coordinates; the wrench is about its origin), faces?: [{side: near|far, occurrence, face, role}], peaks: {max_force, max_moment, combined}: {time, score, force, moment}, envelope: {fx, fy, fz, mx, my, mz}: {min, max, time_of_min, time_of_max}, samples?: [{time, force [N], moment [N·m]}] (what the neighbour puts on the part, part axes)}], inertial: {weight_n, max_acceleration, max_angular_velocity, max_angular_acceleration, max_inertial_force, their times, samples?: [{time, gravity, acceleration, angular_velocity, angular_acceleration, weight, inertial_force, inertial_moment}]}, bolt_groups?: [{name, interface, centroid, bending_carried, torsion_carried, bolts: [{index, position, in_plane, min_axial, max_axial, max_shear, their times, samples?: [{time, axial [N], shear [N, N]}]}]}], balance: {complete, max_force_residual, max_moment_residual} (weight + inertial loads + interface wrenches, ~0 when complete), instants, steps, max_constraint_error, warnings, output_path?. Read-only: the design does not move"
```

Native metadata comparison only; runtime compatibility is not verified.
