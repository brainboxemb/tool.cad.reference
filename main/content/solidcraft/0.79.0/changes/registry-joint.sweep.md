{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "joint.sweep — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-joint.sweep.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.sweep.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"joint: id|name; from, to: its value the sweep runs between (degrees for angles, mm for distances, or expressions); index? (which value, default 0); step? (between samples, in the joint's unit; default: fine enough that no part passes through another between two); refine?: mm (the first contact is bisected until no part moves more than this between the last clear value and the touching one; default 0.01); occurrences?: [ids or names] (checked against each other; default every occurrence), with against?: [ids or names] (check only against these) or \"*\" (against the rest of the design), or contact_sets?: true (the pairs of the design's contact sets); exclude_pairs?: [[a, b]] (skip pairs by occurrence id or name, including descendants, or placed body name; occurrences take precedence); budget_s?: seconds (at most 86400; past them the sweep stops with what it found; its work is then not capped. Without it the work caps, 4096 samples, 64 bisection steps and 500 million geometry work checks, stop it the same way); report_gaps?: bool (the nearest gap at every sample, default false); apply?: bool (leave the design where the sweep stopped; default false: the design is not changed) → stopped_at (the last value clear of contact, or where a loop or limit stopped it; null: it reached `to`), stopped_by: {a, b, at: [x,y,z] (where they touch, world), a_part, b_part: {component, path: [occurrence names], path_ids} (where each touching body sits)} | \"loop\" | \"limit\" | \"budget\" (stopped_at: the last value checked clear) | null, samples: [{value, min_gap_mm?, pair?, parts?}], min_gap? (report_gaps: {part: {mm, at_value, to}}, the nearest each part came to another), unit, gap_method (\"brep\": solid gaps; \"mesh\": at least one pair used contact triangles), gap_tolerance_mm (largest gap error allowance), pairs (checked), touching_at_start: [[a, b]] (pairs already touching at `from`, such as parts joined face to face or a door on its frame: these stop it only once they pass into each other deeper than they start), touching_parts (where their bodies sit), turning_in_place: [[a, b]] (pairs of touching_at_start with bodies that only turned about their own axis of revolution, such as a shaft in its bearing: those bodies were not measured, as such a turn cannot take them further into each other), intended?: [{a, b, reason}] (pairs of bodies declared intended, for the session with inspect.interference's exclude_pairs [a, b, reason] or saved in the design with assembly.intended_contact.add: not checked, so they never stop it), budget_s, budget_exceeded, budget_ran_out: \"time\" | \"samples\" | \"bisections\" (a contact reported less refined than `refine`) | \"intersections\" | \"work\" | null (with any stop, time, samples, intersections or work can also mean a pair touching at the start was not checked exactly and may go in before it), applied. The parts are tested at the samples and through the bisection; the motion is on a copy (closed loops follow, contact sets do not stop it)"
```

**0.79.0**

```json
"joint: id|name; from, to: its value the sweep runs between (degrees for angles, mm for distances, or expressions); index? (which value, default 0); step? (between samples, in the joint's unit; default: fine enough that no part passes through another between two); refine?: mm (the first contact is bisected until no part moves more than this between the last clear value and the touching one; default 0.01); occurrences?: [ids or names] (checked against each other; default every occurrence), with against?: [ids or names] (check only against these) or \"*\" (against the rest of the design), or contact_sets?: true (the pairs of the design's contact sets); exclude_pairs?: [[a, b]] (skip pairs by occurrence id or name, including descendants, or placed body name; occurrences take precedence); budget_s?: seconds (at most 86400; past them the sweep stops with what it found; its work is then not capped. Without it the work caps, 4096 samples, 64 bisection steps and 500 million geometry work checks, stop it the same way); report_gaps?: bool (the nearest gap at every sample, default false); apply?: bool (leave the design where the sweep stopped; default false: the design is not changed) → stopped_at (the last value clear of contact, or where a loop or limit stopped it; null: it reached `to`), stopped_by: {a, b, at: [x,y,z] (where they touch, world), a_part, b_part: {component, path: [occurrence names], path_ids} (where each touching body sits)} | \"loop\" | \"limit\" | \"budget\" (stopped_at: the last value checked clear) | null, samples: [{value, min_gap_mm?, pair?, parts?}], min_gap? (report_gaps: {part: {mm, at_value, to}}, the nearest each part came to another), unit, gap_method (\"brep\": solid gaps; \"mesh\": at least one pair used contact triangles), gap_tolerance_mm (largest gap error allowance), pairs (checked), touching_at_start: [[a, b]] (pairs already touching at `from`, such as parts joined face to face or a door on its frame: these stop it only once they pass into each other deeper than they start), touching_parts (where their bodies sit), turning_in_place: [[a, b]] (pairs of touching_at_start with bodies that only turned about their own axis of revolution, such as a shaft in its bearing, or a ball about its centre: those bodies were not measured, as such a turn cannot take them further into each other), intended?: [{a, b, reason}] (pairs of bodies declared intended, for the session with inspect.interference's exclude_pairs [a, b, reason] or saved in the design with assembly.intended_contact.add: not checked, so they never stop it), budget_s, budget_exceeded, budget_ran_out: \"time\" | \"samples\" | \"bisections\" (a contact reported less refined than `refine`) | \"intersections\" | \"work\" | null (with any stop, time, samples, intersections or work can also mean a pair touching at the start was not checked exactly and may go in before it), applied. The parts are tested at the samples and through the bisection; the motion is on a copy (closed loops follow, contact sets do not stop it)"
```

Native metadata comparison only; runtime compatibility is not verified.
