{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.machinability — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-inspect.machinability.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.machinability.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"body?: name; bodies?: [names] (default: every visible solid body); machine?: 3axis | 3plus2 | 5axis (default 3axis; only chooses the default setups); setups?: [[dx,dy,dz]] directions the cutter comes from, 1…64 (default [[0,0,1]] for 3axis; the six cardinal directions ±X ±Y ±Z for 3plus2 and 5axis, which stage 1 uses to approximate a five-axis machine's reach); min_internal_radius_mm?: smallest inside radius, default 1.5 (only corners whose axis runs along a setup count; a sharp inside corner is radius 0); max_ld_ratio?: largest depth / (2 × radius), default 5; min_wall_mm?: thinnest wall, default 1.5 (only opposite parallel planar faces are judged); tool_diameters_mm?: [mm] the shop's cutters, each inside radius R takes the largest of at most 2 R → machine, setups_used, bodies_checked, issues: [{kind: sharp_internal_corner | small_internal_radius | high_ld_ratio | undercut | thin_wall | narrow_gap | no_matching_tool, severity: error | warning, body, face?, faces?, edge?, location: [x,y,z], measured_mm?, ratio?, limit?, setup_index?, message}], internal_radii: [{radius_mm, count, max_depth_mm, max_ld_ratio, min_tool_diameter_mm (2 × radius), matched_tool_mm?, faces: [{body, face}]}], tool_rationalization: {required_tools_mm, orphan_radii: [{radius_mm, count, forced_tool_mm, next_larger_tool_mm, suggested_radius_mm, faces}]} (the smallest cutter, asked for by at most two rounds and fewer than each other cutter), summary: {total_issues, errors, warnings, sharp_internal_corners, small_radii, high_ld, undercuts, thin_walls, narrow_gaps, no_matching_tools, machinable_in_setups (no undercut)}, shadows_checked, thin_walls_checked, narrow_gaps_checked. An inside corner or radius is reported only when no other setup is proven to reach it: clearing by an extra setup needs the shadow test (shadows_checked true; it is false when a face is a blend round, torus or spline, or the body has very many faces, and then every inside corner along a setup is reported). A face is an undercut when no setup reaches it (facing the cutter, and for planes and cylinders not shaded). Rounds kept as blend definitions (curved-edge rounds) are not seen"
```

**0.73.0**

```json
"body?: name; bodies?: [names] (default: every visible solid body); machine?: 3axis | 3plus2 | 5axis (default 3axis; only chooses the default setups); setups?: [[dx,dy,dz]] directions the cutter comes from, 1…64 (default [[0,0,1]] for 3axis; the six cardinal directions ±X ±Y ±Z for 3plus2 and 5axis, which stage 1 uses to approximate a five-axis machine's reach); min_internal_radius_mm?: smallest inside radius, default 1.5 (only corners whose axis runs along a setup count; a sharp inside corner is radius 0); max_ld_ratio?: largest depth / (2 × radius), default 5; min_wall_mm?: thinnest wall, default 1.5 (only opposite parallel planar faces are judged); tool_diameters_mm?: [mm] the shop's cutters, each inside radius R takes the largest of at most 2 R → machine, setups_used, bodies_checked, issues: [{kind: sharp_internal_corner | small_internal_radius | high_ld_ratio | undercut | thin_wall | narrow_gap | no_matching_tool, severity: error | warning, body, face?, faces?, edge?, location: [x,y,z], measured_mm?, ratio?, limit?, setup_index?, message}], internal_radii: [{radius_mm, count, max_depth_mm, max_ld_ratio, min_tool_diameter_mm (2 × radius), matched_tool_mm?, faces: [{body, face}]}], tool_rationalization: {required_tools_mm, orphan_radii: [{radius_mm, count, forced_tool_mm, next_larger_tool_mm, suggested_radius_mm, faces}]} (the smallest cutter, asked for by at most two rounds and fewer than each other cutter), summary: {total_issues, errors, warnings, sharp_internal_corners, small_radii, high_ld, undercuts, thin_walls, narrow_gaps, no_matching_tools, machinable_in_setups (no undercut among the judged faces), unjudged_faces}, shadows_checked, thin_walls_checked, narrow_gaps_checked. An inside corner or radius is reported only when no other setup is proven to reach it: clearing by an extra setup needs the shadow test (shadows_checked true; it is false when a face is a blend round, torus or spline, or the body has very many faces, and then every inside corner along a setup is reported). Only planes and cylinders are judged for undercuts: a face is an undercut when no setup reaches it (facing the cutter, and not shaded). Faces on any other surface (cone, sphere, torus, spline, revolution, blend, sweep) are never judged: they are listed in unjudged_faces: [{body, face, surface, location?}] (summary.unjudged_faces counts them) with a line in warnings, and machinable_in_setups says nothing about them. Rounds kept as blend definitions (curved-edge rounds) are not seen"
```

Native metadata comparison only; runtime compatibility is not verified.
