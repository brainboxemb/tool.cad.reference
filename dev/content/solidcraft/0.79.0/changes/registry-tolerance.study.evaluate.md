{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "tolerance.study.evaluate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-tolerance.study.evaluate.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/tolerance.study.evaluate.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "tolerance.study.evaluate",
  "label": "Evaluate Tolerance Study",
  "panel": "",
  "params": "definition: {name?, variables: [{id, name?, nominal: {expression: \"30 mm\"|parameter|formula}, limits: {deviations: {lower, upper}}|{sizes: {lower, upper}}|\"exact\", process?, draw_number?: integer, for tolerance.study.simulate}] (1..=256), measures: [{id, name?, equation: {linear: [{variable: id, factor}] (1..=256), constant?: length}, requirement?: {lower?, upper?, target?}, reading?: diametral|radial}] (1..=64), default_process?, shared_effects?: [{name, std_dev, acts_on: [{variable: id, factor}]}], each part of the spread of the normal variables it acts on, planning_factor?: 1..=10}. process: {from_limits: {shape?: normal|uniform|triangular, sigma_level?: number (default 3), drift? | shift_share?: 0..=1}} (default) | {normal: {mean_offset?, std_dev | cp: number, drift?}} | {bounded: {shape?: uniform|triangular, lower, upper}} | \"limits_only\". Lengths are expressions with a unit. A positive factor opens the gap. Reaching a limit meets it. Refusals name the row or measure. → name?, satisfied, measures: [{id, name, reading?, nominal, worst_case: {lower, upper}, required: {lower?, upper?}, margins: {lower?, upper?}, target?: {value, distance}, status: met|at_limit|violated|open, violations: [{limit: lower|upper, required, actual, by, nominal_outside, causes: [{variable, name, at, size, shift}]}], contributions: [{variable, name, factor, nominal, size_at_lower, size_at_upper, to_lower, to_upper}], prediction?: {mean: {lower, upper}, drift?, std_dev, std_devs, range: {lower, upper}, all_normal, limits_only, variance_shares: [{variable, name, share} | {shared_effect, share}], effective_count?, expected_outside?: {below_ppm, above_ppm, outside_ppm}}, planning?: {factor, allowance, range: {lower, upper}, wider_than_worst_case}}], processes: [{variable, name, source: variable|study|default, from_limits, distribution?, mean?, drift?, std_dev?, ends?: {lower, upper}, outside_limits?: {below_ppm, above_ppm}}], in mm",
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
