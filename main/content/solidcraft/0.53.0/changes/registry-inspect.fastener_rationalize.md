{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "inspect.fastener_rationalize — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-inspect.fastener_rationalize.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.fastener_rationalize.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "inspect.fastener_rationalize",
  "label": "Rationalize Fasteners",
  "panel": "",
  "params": "max_orphan_count?: whole number (default 2: a SKU with that many fasteners or fewer is rare); max_extension_mm?: mm (default 5: the most a common SKU's length may exceed a rare one's) → total_fasteners, unique_skus, skus: [{family, size, length, thread, count, occurrences: [ids]}], consolidation_candidates: [{from_sku, to_sku, affected_occurrences, delta_length_mm, reason, safe_verified}] (a rare SKU, folded into a SKU of the same family, size and thread with more than max_orphan_count fasteners and a length longer by up to max_extension_mm; safe_verified: every screw was found in a hole that takes the longer one, short of a blind floor (less two thread pitches in a tapped hole) or into free space; a blind floor in the way leaves the proposal out), potential_sku_reduction (candidates with safe_verified). Counts the placed library screws, bolts, set screws and pins (parts with a length)",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
