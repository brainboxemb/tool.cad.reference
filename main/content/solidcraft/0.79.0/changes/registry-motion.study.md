{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "motion.study — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-motion.study.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/motion.study.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"name?; study? (edit an existing one); steps? (timeline length, default 100); keys?: [{joint, index?, points: [[step, value], …], easings?, curves?, expressions?}] (values: degrees for angles, mm for distances, or expressions; optional `expressions` matches `points` in length with `null` for plain numbers so `motion.list` keys round-trip unchanged; expressions naming parameters are kept and re-evaluated when parameters or configurations change); configs?: [{step, config}] (step-keyed configuration switches); params?: [{step, name, value}] (step-keyed parameter overrides) → study, name, steps, keys, warnings?: [string] (one for each key that asks a joint value for more than its limits allow: motion.play holds the value at the limit)"
```

**0.79.0**

```json
"name?; study? (edit an existing one); steps? (timeline length, default 100); keys?: [{joint, index?, points: [[step, value], …], easings?, curves?, expressions?}] (values: degrees for angles, mm for distances, or expressions; optional `expressions` matches `points` in length with `null` for plain numbers so `motion.list` keys round-trip unchanged; expressions naming parameters are kept and re-evaluated when parameters or configurations change); remove_joint_track?: {joint: numeric id, index: degree of freedom} (remove a saved degree of freedom track from an existing study, mutually exclusive with keys); configs?: [{step, config}] (step-keyed configuration switches); params?: [{step, name, value}] (step-keyed parameter overrides) → study, name, steps, keys, warnings?: [string] (one for each key that asks a joint value for more than its limits allow: motion.play holds the value at the limit)"
```

Native metadata comparison only; runtime compatibility is not verified.
