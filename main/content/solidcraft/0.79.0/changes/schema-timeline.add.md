{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "timeline.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-timeline.add.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.add.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/RecordedFeature/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/RecordedFeature/description `

**0.77.0**

```json
"A feature as the design file and timeline.inspect hold it: {type, name?, id?, …}. The name is kept even when another feature has it; the id is kept, and refused when another feature has it. Whether the rest is a feature is the command's to check."
```

**0.79.0**

```json
"A feature as the design file and timeline.inspect hold it: {type, name?, id?, …}. The name is kept even when another feature has it; the id is kept, and refused when another feature has it. `design_units` (mm, cm, m, in or ft, as timeline.inspect gives it) says what arithmetic without a unit was typed in: `1/4` from a design in inches keeps its size in a design with other units. Without it, it is read in this design's units. Whether the rest is a feature is the command's to check."
```

Native metadata comparison only; runtime compatibility is not verified.
