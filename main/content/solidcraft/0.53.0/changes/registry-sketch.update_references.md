{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.update_references — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-sketch.update_references.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/sketch.update_references.md)

[Current command](../commands/sketch.update_references.md)

## Registry fields

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.52.0**

```json
"sketch?: id|name (default: every sketch with links); capture?: bool (first capture the uncaptured moves of the placements the links read); files?: bool (first update linked designs, one component at a time: a component whose file cannot be read keeps its bodies and is reported unavailable). Reads each link where its source is now, solves and stores the sketch, rebuilds what follows. Reports each link changed, unchanged, frozen or lost, and the features that failed (ok: false)"
```

**0.53.0**

```json
"sketch?: id|name (default: every sketch with links); capture?: bool (first capture the uncaptured moves of the placements the links read); files?: bool (first update linked designs, one component at a time: a component whose file cannot be read keeps its bodies and is reported unavailable); reproject?: bool (also read the frozen projections once, where their sources are now: a stale or partly orphaned one gets its missing and moved edges back, its healthy curves keep their ids and the constraints on them; they report changed, unchanged or lost (the source is gone: ok is false) and stay frozen). Reads each link where its source is now, solves and stores the sketch, rebuilds what follows. Reports each link changed, unchanged, frozen or lost, and the features that failed (ok: false)"
```

Native metadata comparison only; runtime compatibility is not verified.
