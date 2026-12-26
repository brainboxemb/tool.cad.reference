{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.tolerance_stack — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-inspect.tolerance_stack.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.tolerance_stack.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"contributors: [{name?, nominal? (mm) | parameter? (design parameter name), tolerance? (±mm) | plus?/minus? (mm), sign?: +1|-1|number (default 1), coating_thickness?: mm (default 0), coating_tolerance?: ±mm (default 0), coating_surfaces?: 0..=16, coating_effect?: reduce_clearance|add_to_dimension, distribution?: normal|uniform|triangular, sigma_level?: (0, 12] (default 3)}], min_clearance?: mm (default 0), rss_sigma?: (0, 12] (default 3), trials?: 1..=500000 (default 10000), seed?: u64 (default 42) → nominal, nominal_uncoated, coating_shift_total, min_clearance, worst_case: {min, max, half_band, binds}, rss: {mean, std_dev, sigma_multiplier, min, max, p_bind_analytical, binds}, monte_carlo: {trials, seed, mean, std_dev, min, max, p01, p05, p50, p95, p99, bind_count, p_bind}, contributors: [{...}]"
```

**0.73.0**

```json
"contributors: [{name?, nominal? (mm) | parameter? (design length parameter name) | drawing_dimension?: {drawing: id, dimension: id, member?: zero-based chain/set member}, tolerance? (±mm) | plus?/minus? (mm), sign?: +1|-1|number (default 1), coating_thickness?: mm (default 0), coating_tolerance?: ±mm (default 0), coating_surfaces?: 0..=16, coating_effect?: reduce_clearance|add_to_dimension, distribution?: normal|uniform|triangular, sigma_level?: (0, 12] (default 3)}], min_clearance?: mm (default 0), rss_sigma?: (0, 12] (default 3), trials?: 1..=500000 (default 10000), seed?: u64 (default 42). Sources are resolved afresh; drawing values use the saved view, never overridden text or last_good. Broken links name their contributor. → nominal, nominal_uncoated, coating_shift_total, min_clearance, worst_case: {min, max, half_band, binds}, rss: {mean, std_dev, sigma_multiplier, min, max, p_bind_analytical, binds}, monte_carlo: {trials, seed, mean, std_dev, min, max, p01, p05, p50, p95, p99, bind_count, p_bind}, contributors: [{...}]"
```

Native metadata comparison only; runtime compatibility is not verified.
