{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "tolerance.study.simulate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-tolerance.study.simulate.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/tolerance.study.simulate.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "tolerance.study.simulate",
  "label": "Simulate Tolerance Study",
  "panel": "",
  "params": "definition: as tolerance.study.evaluate takes it; a variable the measures use cannot be limits_only. trials?: 1..=500000 (default 10000), seed?: integer (default 42), confidence?: 0.8..=0.999999 (default 0.95). The same seed gives the same counts, in any order of the variables. Cancelled: no result. → name?, trials, completed, seed, generator, confidence, assembly: counts, measures: [{id, name, required: {lower?, upper?}, counts, below, above, values?: {mean, std_dev, min, max, p01, p05, p50, p95, p99}}], processes, in mm; counts: {good, outside, not_assembled, unsolved, good_percent_min, good_percent_max, good_percent_of_solved?, failed_ppm_min, failed_ppm_max, failed_ppm_at_least, failed_ppm_at_most, one_sided}",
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
