{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "timeline.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-timeline.inspect.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.inspect.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"group: folder id → group, name, parent, features, joints; or feature: id|name → type, definition (the fields timeline.edit's set changes, with their current values; a fillet's and a chamfer's always give tangent_chain), position_now?: [x,y,z] (a hole placed by expressions or at one sketch point: where they place it now; definition's position keeps the point it was made at), pick_names?: {edge_names?, edge_refs?, face_names?} (the names the feature follows its picked edges and faces by, as the design file stores them and timeline.export_script writes them; left out when it stores none), inputs: [{label, param, expression, unit}] (named inputs parameters.change can also set), error, warning, report? (what the last build counted, for features that keep it: Living Hinge's slots to band_width_mm); or features: \"all\" (every feature, in timeline order) or [ids] (up to 10000; ids only, not names), without feature and group → document_id, revision (both as document.revision gives them, read in the same call), features: [what feature gives for each, plus component: its component's id, 0 for the root], missing: [the ids that name no feature]"
```

**0.79.0**

```json
"group: folder id → group, name, parent, features, joints; or feature: id|name → type, design_units (the design's units: arithmetic without a unit, 1/4, is read in them), definition (the fields timeline.edit's set changes, with their current values; a fillet's and a chamfer's always give tangent_chain), position_now?: [x,y,z] (a hole placed by expressions or at one sketch point: where they place it now; definition's position keeps the point it was made at), pick_names?: {edge_names?, edge_refs?, face_names?} (the names the feature follows its picked edges and faces by, as the design file stores them and timeline.export_script writes them; left out when it stores none), inputs: [{label, param, expression, unit}] (named inputs parameters.change can also set), error, warning, notice?: {message, contact, action} (a join kept pieces that only touch as separate bodies: why, and the command that makes them one body), report? (what the last build counted, for features that keep it: Living Hinge's slots to band_width_mm), created_bodies?, changed_bodies?, removed_bodies? (the bodies the feature made, changed and removed, from the model just before and just after it; left out when the feature is rolled back, suppressed or fails); or features: \"all\" (every feature, in timeline order) or [ids] (up to 10000; ids only, not names), without feature and group → document_id, revision (both as document.revision gives them, read in the same call), features: [what feature gives for each, plus component: its component's id, 0 for the root], missing: [the ids that name no feature]"
```

Native metadata comparison only; runtime compatibility is not verified.
