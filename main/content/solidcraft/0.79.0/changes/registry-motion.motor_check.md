{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "motion.motor_check — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-motion.motor_check.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/motion.motor_check.md)

## Native metadata

```json
{
  "disabled_reason": "needs a component that is not grounded",
  "enabled": false,
  "icon": "play",
  "id": "motion.motor_check",
  "label": "Motor and Supply Check",
  "panel": "",
  "params": "simulation: {duration, step?, output_interval?, gravity?, integrator?, drives?, study?, forces?, use_joint_dynamics?, require_closure?, end_stops?, dampers?} (the run, the inputs of motion.simulate; its output_path, summary_only and include_reactions are not accepted here; output_interval sets the instants checked); axes: [{joint: id|name, index?: 0, source?: drive|motor (what the motor has to deliver: the run's drive on the value, the default when there is one, or its motor forces), motor: {name?, occurrence?: id|name (the part that is the motor), torque_constant (Kt, N·m/A), back_emf_constant (Ke, V·s/rad), resistance (ohm), rotor_inertia? (kg·mm²), peak_current? (A), continuous_current? (A)}, transmission?: {ratio? (motor turns per joint turn, default 1; angles), lead? (mm of joint travel per motor turn; needed for lengths), reversed?: bool, efficiency? (above 0 to 1, default 1)}, converter?: {max_duty? (above 0 to 1, default 1), efficiency? (above 0 to 1, default 1), standing_loss? (W, default 0)}, load_includes_rotor_inertia?: bool (needed with rotor_inertia: false adds the torque that speeds the rotor up)}]; supply: {voltage (V), peak_current? (A), continuous_current? (A), accepts_regeneration?: bool}; duty_period?: s (default the duration: how often the run repeats, the motors off for the remainder); include_samples?: bool (default false); output_path?: file path (also writes the check, every instant included, as JSON or CSV; the files an agent may write only); format?: \"json\"|\"csv\" (default csv for a path ending in .csv, else json). Steady-state brushed DC motors: V = R·I + Ke·ω, T = Kt·I. Every number that is needed and missing is named in one error → feasible (voltage and peak currents suffice throughout), within_continuous? (RMS currents over the duty period against the continuous ones), first_infeasible?: {axis?, name, limit: voltage|peak_current, start_s, end_s, first_sample, last_sample, worst_s, required, available}, duration_s, duty_period_s, instants, axes: [{name, joint, joint_name, index, angle, source, shaft: {ratio, transmission_efficiency, converter_efficiency, available_voltage_v, added_rotor_inertia_kg_mm2}, feasible, within_continuous?, peak_torque_nm, peak_speed_rad_s, peak_current_a, peak_voltage_v, peak_mechanical_power_w: {value, time_s}, rms_torque_nm, rms_current_a, energy: {joint_work_j, driving_work_j, braking_work_j, copper_loss_j, converter_loss_j, drawn_j, returned_j}, heat: {motor, occurrence?, duty_period_s, average_loss_w, peak_loss_w, energy_j} (the winding's), infeasible: [interval], overloads: [interval] (past the continuous current), samples?: [{time, joint_effort (N·m or N), joint_velocity (deg/s or mm/s), speed_rad_s, torque_nm, available_torque_nm|null, current_a, available_current_a|null (null: no current in the direction asked for keeps both the voltage and the peak current), voltage_v, mechanical_power_w, copper_loss_w, converter_loss_w, supply_power_w}]}], supply: {voltage_v, feasible, within_continuous?, peak_current_a, rms_current_a, peak_power_w, drawn_j, returned_j, rejected_j, shared_j, infeasible, overloads, regeneration: [interval] (power comes back that it doesn't take), samples?: [{time, power_w, current_a, rejected_w}]}, assumptions?, unchecked? (checks that need an input that wasn't given), warnings?, output_path?. The run is never changed: what a motor that falls short would really do needs a new run with its available torque. Read-only: the design does not move",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
