{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "timeline.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-timeline.add.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.add.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"feature: a feature as the design file and timeline.inspect hold it ({type, name?, id?, …}; the name is kept even when another feature has it, the id is kept and refused when another feature has it, so later steps can refer to them); params?: [{name, expression, unit?, comment?}] (the model parameters its sketch dimensions use); format?: the design format the feature is written in (solidcraft/N, default this build's; the format steps from it run on the feature as they run on a design of that format as it opens; a replayed script gives each step its about.format; a newer format is read as this build's); format_pending?: [names] (the pending changes that format has, as a design file's format_pending; only with format); the feature goes at the marker → feature, name, error, warning"
```

**0.79.0**

```json
"feature: a feature as the design file and timeline.inspect hold it ({type, name?, id?, …}; the name is kept even when another feature has it, the id is kept and refused when another feature has it, so later steps can refer to them; design_units, which timeline.inspect gives, is the unit its arithmetic without one was typed in: 1/4 from a design in inches stays 1/4 in here); params?: [{name, expression, unit?, comment?}] (the model parameters its sketch dimensions use); format?: the design format the feature is written in (solidcraft/N, default this build's; the format steps from it run on the feature as they run on a design of that format as it opens; a replayed script gives each step its about.format; a newer format is read as this build's); format_pending?: [names] (the pending changes that format has, as a design file's format_pending; only with format); the feature goes at the marker → feature, name, error, warning"
```

Native metadata comparison only; runtime compatibility is not verified.
