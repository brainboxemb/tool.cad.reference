{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "inspect.holes — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-inspect.holes.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.holes.md)

## Registry fields

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.75.0**

```json
"body?: name (default every solid body); within?: {min:[x,y,z], max:[x,y,z]} (world mm, as inspect.measure: only the holes whose entry point lies in the box, its boundary included; groups and quantity count those only; outside_within says how many were left out); angle_tolerance_deg?: degrees (default 0.001: a hole whose axis leans more than this from its face's normal is off_normal) → holes: [{body, center (the entry point), axis (unit, into the material), diameter, depth (from the entry, counterbore and countersink included, a drill point's cone not), through, thread?: {designation, hand, class?, modeled} (from a tapped hole or a modeled thread), thread_depth? (mm of the hole's depth the thread covers: a `thread_depth` past the wall counts as the whole wall), counterbore?: {diameter, depth}, countersink?: {diameter, angle_deg}, stages?: [{kind: cylinder|cone, from, to (depths from the entry), diameter (at from), end_diameter? and angle_deg? (a cone's)}] (the whole profile, only when diameter, counterbore and countersink don't describe all of it), source_feature?: {id, name} (the feature the hole's wall traces to), normal_deviation_deg? (axis against the inward normal of the planar face it starts on), off_normal}]; groups: [{diameter, depth, through, thread?, thread_depth?, counterbore?, countersink?, stages?, quantity, holes: [indices into holes]}] (identical specifications and profiles, for a hole table); angle_tolerance_deg; unchecked: [{body, reason}] (mesh bodies). Read from the exact faces of the final bodies (after mirrors, patterns and moves), whatever made the holes; nothing is changed"
```

**0.76.0**

```json
"body?: name (default every solid body); within?: {min:[x,y,z], max:[x,y,z]} (world mm, as inspect.measure: only the holes whose entry point lies in the box, its boundary included; groups and quantity count those only; outside_within says how many were left out); angle_tolerance_deg?: degrees (default 0.001: a hole whose axis leans more than this from its face's normal is off_normal) → holes: [{body, center (the entry point), axis (unit, into the material), diameter, depth (from the entry, counterbore and countersink included, a drill point's cone not), through, thread?: {designation, hand, class?, modeled} (from a tapped hole or a modeled thread), thread_depth? (mm of the hole's depth the thread covers: a `thread_depth` past the wall counts as the whole wall), clearance?: {size, fit} (the bolt a clearance hole was made for), allowance? (mm, the print allowance its diameter has), counterbore?: {diameter, depth}, countersink?: {diameter, angle_deg}, stages?: [{kind: cylinder|cone, from, to (depths from the entry), diameter (at from), end_diameter? and angle_deg? (a cone's)}] (the whole profile, only when diameter, counterbore and countersink don't describe all of it), source_feature?: {id, name} (the feature the hole's wall traces to), normal_deviation_deg? (axis against the inward normal of the planar face it starts on), off_normal}]; groups: [{diameter, depth, through, thread?, thread_depth?, counterbore?, countersink?, stages?, quantity, holes: [indices into holes]}] (identical specifications and profiles, for a hole table); angle_tolerance_deg; unchecked: [{body, reason}] (mesh bodies). Read from the exact faces of the final bodies (after mirrors, patterns and moves), whatever made the holes; nothing is changed"
```

Native metadata comparison only; runtime compatibility is not verified.
