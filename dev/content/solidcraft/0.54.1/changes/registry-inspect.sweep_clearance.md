{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "inspect.sweep_clearance — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-inspect.sweep_clearance.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/inspect.sweep_clearance.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "inspect.sweep_clearance",
  "label": "Sweep Clearance",
  "panel": "",
  "params": "occurrence: id|name (the occurrence that moves); direction?: [x,y,z] (a pure translation: from, to and step are distances along it in mm, from where the occurrence is) or joint?: id|name (drive that joint instead: from, to and step are values of its first coordinate, as joint.drive takes them, degrees or mm; exactly one of direction and joint); from: number; to: number; step: number above 0 (the positions tried are from, from ± step, … and to; at most 1000); against?: [bodies or occurrences] (default: every other body); clearance?: mm (default 0: a pair is in contact when it overlaps; with a clearance, also when closer than it); contact_tolerance?: above 0 (refine each pair's first contact by bisection between the last clear position and the first in contact until the interval is no longer than this); ignore_after_contact?: [body, occurrence or [a, b] pair] (such pairs are not tried again after their first contact) → pairs: [{a (a body of the occurrence), b, min_clearance (least distance over the positions, 0 when they overlap or touch; null when none could be measured), at (the first position where it is reached), overlap_intervals: [[first, last]…] (runs of consecutive positions in contact, in sweep order), first_contact (the first position in contact, refined with contact_tolerance; null when never), unchecked_steps}] (the nearest first); steps (positions tried); pairs_tested; pairs_culled (left out: their boxes, swept over the whole travel, stay farther apart than the clearance); measurements; refinement_truncated (only when true: the measurements ran out before every first_contact reached contact_tolerance, so some are the middle of a wider interval); elapsed_ms. Each position is tried on a copy: the design is not changed; contact sets do not stop a joint",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
