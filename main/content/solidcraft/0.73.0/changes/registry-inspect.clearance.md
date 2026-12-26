{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.clearance — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-inspect.clearance.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.clearance.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"bodies?: [names] (default: every solid body, in world placement, but those in `against`; mesh bodies are not measured); against?: [names] (only pairs with one body in `bodies` and the other here); ignore_thread_engagement?: bool (default false: a threaded part of the library seated in a tapped hole of its own thread, same size and pitch on the same axis, is listed in thread_engagements: [{a: the screw, b: the tapped body, designation, engagement_length_mm}] and also stays in overlaps and near; true: it is left out of overlaps and near); min_volume?: mm³ (default 0.01: smaller overlaps count as contact); clearance?: mm (default 0: report pairs closer than this); nearest?: n (each body of `bodies` gets its n nearest others); pairs?: [[body_a, body_b], …] (exactly these pairs, no `bodies` × `against` product: not with `bodies` or `against`; a body paired with itself is refused, a pair listed twice or in both orders is checked once); skip_within?: \"occurrence\" (pairs of bodies of one occurrence) | \"component\" (pairs of bodies inside one placed component, its subcomponents included) | null; envelopes?: bool (default false: component envelopes, solid.bounding_solid with `component`, are left out unless named; true: each is checked instead of the bodies inside it, and a body named inside one means it; an envelope is never paired with a body inside it); tolerance?: mm (default 1e-6: a gap below it is contact, 0) → overlaps: [{a, b, volume_mm3, area_mm2, bbox, center}]; near: [{a, b, distance_mm, from, to, overlap_mm3?: a contact's shared volume below min_volume, exact?: false when measured on the meshes}], nearest by body (the same for pairs that overlap: 0); nearest: {body: [{body, distance_mm}]} (omits pairs in unchecked); unchecked: [{a, b, reason, distance_mm?, exact?}] (pairs whose overlap could not be worked out, with non-boolean minimum distance when computable and exact: false when measured on the meshes; each mesh body, STL/3MF/OBJ import, is not measured and is listed as {a: name, b: null, reason: \"mesh body: not checked\"}, also when named in `bodies` or `against`; each pair with an open body (surface body or open shell) that touches or lies inside the other is listed with reason \"open body: not checked ...\" (and distance_mm when computable); the result's `bodies` counts the solid bodies only); unchecked_count (length of `unchecked`; non-zero means the check is incomplete); pairs_checked; pairs_reused (of those, measured by an earlier call: neither body changed or moved since); pairs_pruned (ruled out by their boxes); pairs_tested (the pairs measured or taken from an earlier call, as pairs_checked); ms and elapsed_ms (how long it took); note?: string (when `bodies` names one body and there is no `against`: no pair, nothing checked). Distances are measured on the exact faces and edges, the meshes only rule pairs out"
```

**0.73.0**

```json
"bodies?: [names] (default: every solid body, in world placement, but those in `against`; mesh bodies are not measured); against?: [names] (only pairs with one body in `bodies` and the other here); ignore_thread_engagement?: bool (default false: a threaded part of the library seated in a tapped hole of its own thread, same size and pitch on the same axis, is listed in thread_engagements: [{a: the screw, b: the tapped body, designation, engagement_length_mm}] and also stays in overlaps and near; true: it is left out of overlaps and near; a screw on the axis of a tapped hole of its size and pitch but of the other hand, such as one in a hole of a mirrored body (a body mirror makes a right-hand thread left-hand), stays in overlaps and near either way and is listed in thread_hand_mismatches: [{a: the screw, b: the tapped body, designation, screw_hand, hole_hand, overlap_length_mm}]); min_volume?: mm³ (default 0.01: smaller overlaps count as contact); clearance?: mm (default 0: report pairs closer than this); nearest?: n (each body of `bodies` gets its n nearest others); pairs?: [[body_a, body_b], …] (exactly these pairs, no `bodies` × `against` product: not with `bodies` or `against`; a body paired with itself is refused, a pair listed twice or in both orders is checked once); skip_within?: \"occurrence\" (pairs of bodies of one occurrence) | \"component\" (pairs of bodies inside one placed component, its subcomponents included) | null; envelopes?: bool (default false: component envelopes, solid.bounding_solid with `component`, are left out unless named; true: each is checked instead of the bodies inside it, and a body named inside one means it; an envelope is never paired with a body inside it); tolerance?: mm (default 1e-6: a gap below it is contact, 0) → overlaps: [{a, b, volume_mm3, area_mm2, bbox, center}] and near (below) leave out the pairs declared intended, for the session (inspect.interference exclude_pairs with a reason) or saved in the design (assembly.intended_contact.add): those are intended?: [{a, b, reason, volume_mm3? | distance_mm?, saved?: {a, b: {body? | occurrence? | gone_body?}} (the saved contact's sides: pass each one's value, a body's name or an occurrence's id, to assembly.intended_contact.remove; absent for a pair declared for this session only), session?: true (declared for this session, whose reason is shown; removing the saved contact leaves it intended until the session ends)}]; near: [{a, b, distance_mm, from, to, overlap_mm3?: a contact's shared volume below min_volume, exact?: false when measured on the meshes}], nearest by body (the same for pairs that overlap: 0); nearest: {body: [{body, distance_mm}]} (omits pairs in unchecked); unchecked: [{a, b, reason, distance_mm?, exact?}] (pairs whose overlap could not be worked out, with non-boolean minimum distance when computable and exact: false when measured on the meshes; each mesh body, STL/3MF/OBJ import, is not measured and is listed as {a: name, b: null, reason: \"mesh body: not checked\"}, also when named in `bodies` or `against`; each pair with an open body (surface body or open shell) that touches or lies inside the other is listed with reason \"open body: not checked ...\" (and distance_mm when computable); the result's `bodies` counts the solid bodies only); unchecked_count (length of `unchecked`; non-zero means the check is incomplete); pairs_checked; pairs_reused (of those, measured by an earlier call: neither body changed or moved since); pairs_pruned (ruled out by their boxes); pairs_tested (the pairs measured or taken from an earlier call, as pairs_checked); truncated (true when more than 200000 pairs have boxes that meet, each box grown by half the clearance: the pairs past 200000 are not measured); ms and elapsed_ms (how long it took); note?: string (when the call makes no pair, so nothing was checked: one body in `bodies` and no `against`, or fewer than two solid bodies, or `bodies`, `against`, `pairs`, `skip_within` or `envelopes` leave none). Distances are measured on the exact faces and edges, the meshes only rule pairs out"
```

Native metadata comparison only; runtime compatibility is not verified.
