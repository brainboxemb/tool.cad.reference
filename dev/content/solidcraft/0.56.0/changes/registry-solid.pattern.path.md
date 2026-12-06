{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "solid.pattern.path — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-solid.pattern.path.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/solid.pattern.path.md)

[Current command](../commands/solid.pattern.path.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"features: [names] | bodies: [names]; body_name_start?: integer >= 0 (default 1); body_name_template?: string template (body or feature copies, join false; {i} starts at body_name_start (default 1); {j} required for multiple new bodies per feature copy; original unchanged); path_sketch: sketch; path: [curve ids in order]; path_body?: body name; path_edges?: [points on its edges] (the path is a chain of that body's edges, instead of a sketch's curves, starting at the chain's end nearest the first point, or a closed chain at its point nearest the first point); count; spacing (between instances) | distance (first to last); start?: expr (start point: how far along the path the original sits, the copies measured on from there; default 0, the path's start) | start_fraction?: expr (the start point as 0…1 of the path's length, kept as the path changes); orientation?: identical (copies keep the original's orientation, the default)|path (copies turn with the path, keeping the original's relation to it); flip?: bool (run from the path's other end)"
```

**0.56.0**

```json
"features: [names] | bodies: [names]; body_name_start?: integer >= 0 (default 1); body_name_template?: string template (body or feature copies, join false; {i} starts at body_name_start (default 1); {j} required for multiple new bodies per feature copy; original unchanged); path_sketch: sketch; path: [curve ids in order]; path_body?: body name; path_edges?: [points on its edges] (the path is a chain of that body's edges, instead of a sketch's curves, starting at the chain's end nearest the first point, or a closed chain at its point nearest the first point); count; spacing (between instances) | distance (first to last); start?: expr (start point: how far along the path the original sits, the copies measured on from there; default 0, the path's start) | start_fraction?: expr (the start point as 0…1 of the path's length, kept as the path changes); orientation?: identical (copies keep the original's orientation, the default)|path (copies turn with the path, keeping the original's relation to it); flip?: bool (run from the path's other end); skip?: [instance numbers] omits whole placements; skip_members?: [[instance, feature name or ID, zero-based member]] omits individual openings (features and bodies only; 1 is the original and always stays, 2 is the first copy). Saved placement steps and stable member identities can be sent back unchanged"
```

Native metadata comparison only; runtime compatibility is not verified.
