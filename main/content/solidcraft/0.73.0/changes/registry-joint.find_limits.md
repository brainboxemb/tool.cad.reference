{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "joint.find_limits — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-joint.find_limits.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.find_limits.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"joint: id|name; index? (one value; default every value); refine?, step?, occurrences?, against?, contact_sets?, exclude_pairs? (as joint.sweep) → values: [{index, dof, unit, value (now), min, max, min_by, max_by, range}], each value swept both ways from where it is, its own limits ignored, closed loops following; each side stops at the first contact (bisected to `refine`), where a loop cannot close, or at another limit (another value's, or another joint's through a motion link): min_by/max_by {a, b, at} | \"loop\" | \"limit\" | \"budget\" (its work ran out: the last value checked clear) | \"turn\" (an angle with no contact within a turn: a turn from the other side, or ±180° from now when nothing is met at all) | \"range\" (a distance with no contact within the parts' reach: min/max null); touching_at_start, overlapping_at_start: [{a, b, depth_mm}] (already passing into each other: they stop it only going deeper), refine_mm, gap_method, gap_tolerance_mm, pairs (0: no two parts to check, so nothing is swept). The design is not changed"
```

**0.73.0**

```json
"joint: id|name; index? (one value; default every value); refine?, step?, occurrences?, against?, contact_sets?, exclude_pairs? (as joint.sweep) → values: [{index, dof, unit, value (now), min, max, min_by, max_by, range}], each value swept both ways from where it is (a value a motion link sets is left out, and refused when it is the only one asked for), its own limits ignored, closed loops following; each side stops at the first contact (bisected to `refine`), where a loop cannot close, or at another limit (another value's, or another joint's through a motion link): min_by/max_by {a, b, at} | \"loop\" | \"limit\" | \"budget\" (its work ran out: the last value checked clear) | \"turn\" (an angle with no contact within a turn: a turn from the other side, or ±180° from now when nothing is met at all) | \"range\" (a distance with no contact within the parts' reach: min/max null); touching_at_start, overlapping_at_start: [{a, b, depth_mm}] (already passing into each other: they stop it only going deeper; depth_mm is the certified lower bound, 0 for a part with no depth bound, such as an offset face, that is not stopped by sharing more volume), intended?: [{a, b, reason}] (pairs declared intended, as joint.sweep: not checked), refine_mm, gap_method, gap_tolerance_mm, pairs (0: no two parts to check, so nothing is swept). The design is not changed"
```

Native metadata comparison only; runtime compatibility is not verified.
